"""Fixture operations implementable from public sockets and a real deployed game client."""

import uuid
from concurrent.futures import ThreadPoolExecutor
from runtime import RemoteError, Unavailable

from .client import GRPC, RpcError, refkey
from .proxy import Proxy


class PublicFixtures:
    def __init__(self, serving):
        self.s = serving
        self.proxies = {}
        self.clients = set()
        self.kube = None
        if "kubernetes" in serving.profile:
            from .kubernetes import Kubernetes

            self.kube = Kubernetes(serving, serving.profile["kubernetes"])

    def carbon(self, op, **args):
        try:
            return self.s.ctx.call("carbon_client", op, **args)
        except RemoteError as error:
            if error.code == "UNSUPPORTED_CAPABILITY":
                raise Unavailable(error.message) from None
            raise RpcError(error.code, error.message) from None

    def call(self, op, args):
        if op == "one_shot_proxy":
            key = uuid.uuid4().hex
            p = Proxy(
                self.s.ctx.tmp / key, timeout=self.s.timeout, cafile=self.s.profile.get("ca_file"), **args
            )
            self.proxies[key] = p
            reply = {"id": key, "uri": p.uri}
            if hasattr(p, "client_ca"):
                reply["ca_file"] = p.client_ca
            return reply
        if op in {"captured_reply", "release_proxy", "await_request", "proxy_counts", "await_disconnect"}:
            p = self.proxies.get(args["proxy"])
            if p is None:
                raise Unavailable(f"the external proxy provider must handle {op!r} for its own handle")
            if op == "captured_reply":
                p.wait(p.captured)
                if p.error:
                    raise p.error
                return p.reply
            if op == "release_proxy":
                p.release.set()
            elif op == "await_request":
                p.wait(p.received)
            elif op == "await_disconnect":
                p.wait(p.disconnected)
            else:
                return dict(p.counts)
            return None
        if op == "open_game_client":
            key = self.carbon(
                "connect",
                version="current",
                identity="gameplay",
                metadata=self.s.identity("gameplay"),
                system=self.s.system,
            )
            self.clients.add(key)
            return key
        if op in {"client_local_input", "client_local_state", "client_submit", "client_result"}:
            if op == "client_submit":
                return self.carbon("start_call", binding=GRPC, timeout_seconds=self.s.timeout, **args)
            return self.carbon(
                {
                    "client_result": "take_result",
                    "client_local_input": "local_input",
                    "client_local_state": "local_state",
                }[op],
                **args,
            )
        if op == "expire_history":
            window = self.s.profile.get("objectives", {}).get("history_window_ticks")
            if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
                raise Unavailable("configure the deployment's history_window_ticks or its retention fixture")
            authority = args["authority"]
            place = self.s.placements[authority["matchId"]]
            assert place["authority"] == authority
            end = int(args["through_tick"]) + window + 1
            with self.s.watch(place) as live:
                if live.frame().tick < end:
                    live.through(end)
            return None
        if op in {"populate", "depopulate"}:
            authority = args["authority"]
            place = self.s.placements[authority["matchId"]]
            assert place["authority"] == authority
            first, count = int(args["first_id"]), int(args["count"])
            workers = int(self.s.profile.get("population_workers", 32))
            if op == "populate":

                def change(i):
                    r = self.s.spawn(place, i, args["affinity_key"], **args["spawn"])
                    assert refkey(r["ball"])[0] == i
            else:

                def change(i):
                    ref = active.get(i)
                    if ref is not None:
                        self.s.control(place, ref, remove={})

                active = {
                    key[0]: record["state"]["ball"]
                    for key, record in self.s.snapshot(place).records.items()
                    if first <= key[0] < first + count
                }
            with ThreadPoolExecutor(workers) as pool:
                # Bound outstanding work independently of the size of the population.
                for start in range(first, first + count, workers):
                    list(pool.map(change, range(start, min(first + count, start + workers))))
            return None
        if self.kube is not None:
            return self.kube.call(op, args)
        raise Unavailable(f"serving fixture needs the deployment capability {op!r}")

    def close(self):
        for proxy in self.proxies.values():
            proxy.close()
        for client in self.clients:
            self.carbon("disconnect", client=client)
        if self.kube is not None:
            self.kube.close()
