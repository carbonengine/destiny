import base64
import secrets
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass

from runtime import RemoteError, Unavailable
from .transport import GRPC, HTTP, SERVICES, RpcError, expect as expect, grpc_call, http_call, secret


SNAP, DELTA = "FRAME_KIND_SNAPSHOT", "FRAME_KIND_DELTA"
OMIT = object()


def new_id():
    return base64.b64encode(secrets.token_bytes(16)).decode("ascii")


def refkey(ref):
    return int(ref["ballId"]), int(ref["generation"])


def vector(value):
    return tuple(float(value.get(axis, 0)) for axis in "xyz")


def record_state(record):
    return record.get("state", record)


def receipt_order(receipt):
    return int(receipt["committedTick"]), receipt.get("commandIndex", 0)


def parallel(*operations, errors=False):
    gate = threading.Barrier(len(operations))

    def run(op):
        gate.wait(timeout=30)
        try:
            return op()
        except RpcError as error:
            if not errors:
                raise
            return error

    with ThreadPoolExecutor(len(operations)) as pool:
        futures = [pool.submit(run, op) for op in operations]
        return [f.result() for f in futures]


def endpoint(placement, role, binding):
    for entry in placement.get(role + "Endpoints", []):
        if entry["binding"] == binding:
            return entry["uri"]
    if binding == GRPC:
        return placement[role + "Target"]
    raise AssertionError(f"placement does not advertise {role} {binding}")


@dataclass
class Frame:
    header: dict
    upserts: list
    removals: list
    chunks: list

    @property
    def tick(self):
        return int(self.header.get("tick", 0))

    @property
    def records(self):
        return {refkey(record_state(x)["ball"]): x for x in self.upserts}

    def install(self, previous=None):
        if self.header["kind"] == SNAP:
            state = {}
        else:
            assert previous is not None, "delta without a complete base"
            state = dict(previous)
        for ref in self.removals:
            del state[refkey(ref)]
        state.update(self.records)
        return state


class Feed:
    def __init__(self, stream, authority, ego, after):
        self.stream, self.authority, self.ego = stream, authority, ego
        self.last = int(after) if after is not None else None

    def chunk(self):
        return self.stream.chunk()

    def frame(self):
        parts, upserts, removals = [], [], []
        seen = set()
        while True:
            part = self.chunk()
            header = part["header"]
            tick = int(header.get("tick", 0))
            assert header["authority"] == self.authority and int(header["tickIntervalMs"]) > 0
            assert type(header["tickIntervalMs"]) is int and type(header.get("chunkIndex", 0)) is int
            assert type(header.get("finalChunk", False)) is bool
            assert header["kind"] == (SNAP if self.last is None else DELTA)
            if self.last is not None:
                assert tick == self.last + 1, (self.last, header)
            if parts:
                first = parts[0]["header"]
                assert (
                    tick == int(first.get("tick", 0)) and header["tickIntervalMs"] == first["tickIntervalMs"]
                )
            assert header.get("chunkIndex", 0) == len(parts)
            assert part.get("ego") == self.ego
            for record in part.get("upserts", []):
                observation = record_state(record)
                assert all(k in observation for k in ("ball", "positionM", "velocityMps"))
                key = refkey(observation["ball"])
                assert key[0] != 0 and key[1] > 0 and key not in seen
                seen.add(key)
                upserts.append(record)
            for ref in part.get("removals", []):
                key = refkey(ref)
                assert header["kind"] == DELTA and key not in seen
                seen.add(key)
                removals.append(ref)
            parts.append(part)
            if header.get("finalChunk"):
                self.last = tick
                return Frame(parts[0]["header"], upserts, removals, parts)

    def through(self, tick):
        result = self.frame()
        while result.tick < int(tick):
            result = self.frame()
        assert result.tick == int(tick), (tick, result.tick)
        return result

    def close(self):
        self.stream.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


class Serving:
    """Own only the disposable matches created by this case."""

    def __init__(self, ctx):
        self.ctx = ctx
        self.profile = ctx.config.get("serving", {})
        self.binding = self.profile.get("binding", HTTP)
        self.timeout = float(self.profile.get("timeout_seconds", 30))
        self.system = str(1_000_000_000 + secrets.randbelow(1_000_000_000))
        self.placements = {}
        self.uncertain_keys = set()
        self.balls = {}
        self.lock = threading.Lock()
        self.local_fixture = None

    def identity(self, name):
        if isinstance(name, dict):
            return name
        entries = self.profile.get("identities", {})
        if name not in entries:
            raise Unavailable(f"serving.identities.{name} is required")
        return {k: secret(v) for k, v in entries[name].items()}

    def call(self, placement, method, body, binding=None, identity=None, uri=None, **options):
        binding = binding or self.binding
        if identity is None:
            identity = {
                "RetireMatch": "scheduler",
                "RelocateMatch": "scheduler",
                "WatchView": "gateway",
                "WatchBallpark": "replicator",
            }.get(method, "gameplay")
        role = SERVICES[method].removesuffix("Service").lower()
        if uri is None:
            if role == "matchmaking":
                uri = self.profile.get("matchmaker", {}).get(binding)
                if not uri:
                    raise Unavailable(f"serving.matchmaker.{binding} is required")
            else:
                uri = endpoint(placement, role, binding)
        metadata = self.identity(identity)
        timeout = options.pop("timeout", self.timeout)
        tls = self.profile.get("ca_file")
        if binding == GRPC:
            result = grpc_call(
                uri,
                method,
                body,
                metadata,
                timeout,
                cafile=tls,
                root=options.pop("root", self.profile.get("proto_root")),
                **options,
            )
        elif binding == HTTP:
            result = http_call(uri, method, body, metadata, timeout, cafile=tls, **options)
        else:
            raise ValueError(f"unsupported binding {binding!r}")
        return self.observe_result(method, body, result)

    def observe_result(self, method, body, result):
        if method in {"PlaceTogether", "RelocateMatch", "ResolvePlacement"}:
            p = result["placement"]
            a = p["authority"]
            assert a["matchId"] and int(a["epoch"]) > 0 and int(a["solarSystemId"]) > 0
            system = (
                body["expectedAuthority"]["solarSystemId"]
                if method == "RelocateMatch"
                else body["solarSystemId"]
            )
            assert int(a["solarSystemId"]) == int(system)
            with self.lock:
                current = self.placements.get(a["matchId"])
                # A read-only probe can resolve another caller's match. Adopt only our
                # created matches and ambiguous placements in this case's random system.
                owned = (
                    method != "ResolvePlacement"
                    or current is not None
                    or (a["solarSystemId"] == self.system and body["affinityKey"] in self.uncertain_keys)
                )
                if owned and (current is None or int(current["authority"]["epoch"]) <= int(a["epoch"])):
                    self.placements[a["matchId"]] = p
                if method in {"ResolvePlacement", "PlaceTogether"} and str(system) == self.system:
                    keys = body["affinityKeys"] if method == "PlaceTogether" else [body["affinityKey"]]
                    self.uncertain_keys.difference_update(keys)
        elif method == "ApplyCommand":
            assert result["commandId"] == body["commandId"] and refkey(result["ball"])[1] > 0
            assert result["committedBy"]["matchId"] == body["authority"]["matchId"]
            key = body["authority"]["matchId"], refkey(result["ball"])
            with self.lock:
                if "spawn" in body:
                    self.balls[key] = result["ball"]
                elif "remove" in body.get("control", {}):
                    self.balls.pop(key, None)
        elif method == "RetireMatch":
            with self.lock:
                self.placements.pop(body["authority"]["matchId"], None)
        return result

    def place(self, *keys, system=None, **kwargs):
        system = self.system if system is None else str(system)
        try:
            return self.call(
                None, "PlaceTogether", {"solarSystemId": system, "affinityKeys": list(keys)}, **kwargs
            )["placement"]
        except (OSError, RpcError) as error:
            ambiguous = isinstance(error, OSError) or error.code in {
                "UNAVAILABLE",
                "DEADLINE_EXCEEDED",
                "CANCELLED",
            }
            if ambiguous and system == self.system:
                with self.lock:
                    self.uncertain_keys.update(k for k in keys if isinstance(k, str) and k)
            raise

    def resolve(self, key, system=None, **kwargs):
        return self.call(
            None,
            "ResolvePlacement",
            {"solarSystemId": self.system if system is None else str(system), "affinityKey": key},
            **kwargs,
        )["placement"]

    def move(self, p, **kwargs):
        return self.call(None, "RelocateMatch", {"expectedAuthority": p["authority"]}, **kwargs)["placement"]

    def retire(self, p, **kwargs):
        return self.call(None, "RetireMatch", {"authority": p["authority"]}, **kwargs)

    def request(self, p, action, payload, cid=None):
        return {
            "authority": p["authority"],
            "commandId": cid if cid is not None else new_id(),
            action: payload,
        }

    def spawn_request(self, p, ball_id=1, key="public", cid=None, **fields):
        payload = {
            "affinityKey": key,
            "positionM": {},
            "radiusM": 1,
            "massKg": 1_000_000,
            "isFree": True,
            "isInteractive": True,
            "maxSpeedMps": 1000,
        }
        if ball_id is not OMIT:
            payload["objectId"] = str(ball_id)
        for k, v in fields.items():
            if v is OMIT:
                payload.pop(k, None)
            else:
                payload[k] = v
        return self.request(p, "spawn", payload, cid)

    def apply(self, p, request, **kwargs):
        return self.call(p, "ApplyCommand", request, **kwargs)

    def spawn(self, p, ball_id=1, key="public", cid=None, binding=None, identity=None, **fields):
        return self.apply(
            p, self.spawn_request(p, ball_id, key, cid, **fields), binding=binding, identity=identity
        )

    def control(self, p, ball, cid=None, binding=None, identity=None, **action):
        req = self.request(p, "control", {"subject": ball, **action}, cid)
        return self.apply(p, req, binding=binding, identity=identity)

    def watch(self, p, ego=None, after=None, binding=None, identity=None, **kwargs):
        method = "WatchBallpark" if ego is None else "WatchView"
        body = {"authority": p["authority"]}
        if ego is not None:
            body["ego"] = ego
        if after is not None:
            body["afterTick"] = str(after)
        stream = self.call(p, method, body, binding=binding, identity=identity, **kwargs)
        return Feed(stream, p["authority"], ego, after)

    def snapshot(self, p, ego=None, **kwargs):
        with self.watch(p, ego, **kwargs) as watch:
            return watch.frame()

    def at(self, p, tick, ego=None, **kwargs):
        assert int(tick) > 0
        with self.watch(p, ego, after=int(tick) - 1, **kwargs) as stream:
            return stream.frame()

    def external_fixture(self, op, **args):
        if "serving_fixture" in self.ctx.config.get("channels", {}):
            try:
                return self.ctx.call("serving_fixture", op, system=self.system, **args)
            except RemoteError as error:
                if error.code != "UNSUPPORTED_CAPABILITY":
                    raise
        return OMIT

    def fixture(self, op, **args):
        answer = self.external_fixture(op, **args)
        if answer is not OMIT:
            return answer
        if self.local_fixture is None:
            from .fixture import PublicFixtures

            self.local_fixture = PublicFixtures(self)
        return self.local_fixture.call(op, args)

    @contextmanager
    def settings(self, **settings):
        lease = self.fixture("configure", settings=settings)
        try:
            yield lease
        finally:
            self.fixture("restore", lease=lease)

    def observe_admission(self, p, command_id, identity=None):
        # An unbound affinity cannot reserve an ID. A conflict therefore proves that
        # this principal's original input has reached the owner, even before its receipt.
        unbound = "unbound-" + secrets.token_hex(16)
        probe = self.spawn_request(p, 0, unbound, cid=command_id)
        deadline = time.monotonic() + self.timeout
        while time.monotonic() < deadline:
            try:
                self.apply(p, probe, binding=HTTP, identity=identity)
            except RpcError as error:
                if error.code == "ALREADY_EXISTS":
                    return
                if error.code != "FAILED_PRECONDITION":
                    raise
            else:
                raise AssertionError("an unbound affinity admitted a command")
            time.sleep(0.002)
        raise TimeoutError("original command admission was never visible to its caller")

    def batch(self, p, requests, identities=None):
        """Submit just after a committed tick, or use a deployment's deterministic gate."""
        gate = self.external_fixture("hold_tick", authority=p["authority"])
        external = gate is not OMIT
        if not external:
            with self.watch(p) as clock:
                clock.frame()
                clock.frame()
        futures = []
        with ThreadPoolExecutor(len(requests)) as pool:
            try:
                for request, identity in zip(requests, identities or [None] * len(requests), strict=True):
                    if external:
                        futures.append(pool.submit(self.apply, p, request, identity=identity))
                        self.fixture("await_admission", gate=gate, command_id=request["commandId"])
                    else:
                        sent = threading.Event()
                        future = pool.submit(
                            self.apply, p, request, binding=HTTP, sent=sent, identity=identity
                        )
                        futures.append(future)
                        if not sent.wait(self.timeout):
                            future.result()
                            raise TimeoutError("client did not submit the whole command before the deadline")
                        self.observe_admission(p, request["commandId"], identity)
            finally:
                if external:
                    self.fixture("release_tick", gate=gate)
            results = []
            for f in futures:
                try:
                    results.append(f.result(self.timeout))
                except RpcError as error:
                    results.append(error)
        ticks = {receipt_order(r)[0] for r in results if not isinstance(r, RpcError)}
        assert len(ticks) <= 1, ticks
        return results

    def replacement(self, old, key="public"):
        deadline = time.monotonic() + self.timeout
        while time.monotonic() < deadline:
            try:
                new = self.resolve(key, system=old["authority"]["solarSystemId"])
            except RpcError as e:
                if e.code != "UNAVAILABLE":
                    raise
            else:
                if int(new["authority"]["epoch"]) > int(old["authority"]["epoch"]):
                    assert new["authority"]["matchId"] == old["authority"]["matchId"]
                    self.placements[old["authority"]["matchId"]] = new
                    return new
            time.sleep(0.1)
        raise AssertionError("replacement authority was not published before the deadline")

    def __enter__(self):
        cfg = self.profile.get("kubernetes", {})
        if cfg.get("ready_workers_before_case"):
            from .kubernetes import Kubernetes

            Kubernetes(self, cfg).wait_ready(
                int(cfg["ready_workers_before_case"]), float(cfg.get("ready_timeout_seconds", 90))
            )
        return self

    def __exit__(self, typ, value, trace):
        failures = []
        if value is not None and hasattr(value, "add_note"):
            value.add_note(f"serving case solar system {self.system}")
        if self.local_fixture is not None:
            try:
                self.local_fixture.close()
            except Exception as error:
                failures.append(error)

        for key in list(self.uncertain_keys):
            try:
                self.resolve(key)
            except Exception as error:
                if not isinstance(error, RpcError) or error.code != "NOT_FOUND":
                    failures.append(error)

        def remove(entry):
            (mid, _), ball = entry
            if mid in self.placements:
                try:
                    self.control(self.placements[mid], ball, remove={})
                except Exception as error:
                    if not isinstance(error, RpcError) or error.code != "NOT_FOUND":
                        return error

        if self.balls:
            with ThreadPoolExecutor(min(16, len(self.balls))) as cleanup:
                failures.extend(e for e in cleanup.map(remove, list(self.balls.items())) if e is not None)
        for p in list(self.placements.values()):
            try:
                self.retire(p)
            except Exception as error:
                failures.append(error)
        if failures:
            if value is not None:
                if hasattr(value, "add_note"):
                    value.add_note(f"fixture cleanup also failed: {failures[0]}")
            else:
                if hasattr(failures[0], "add_note"):
                    failures[0].add_note(f"cleanup of serving case solar system {self.system}")
                raise failures[0]


def suite(functions):
    def bind(function):
        def case(ctx):
            with Serving(ctx) as serving:
                function(serving)

        return case

    return {f.__name__: bind(f) for f in functions if callable(f) and f.__name__.startswith("test_")}


def variants(table, function):
    def bind(value):
        def case(ctx):
            with Serving(ctx) as serving:
                function(serving, *value)

        return case

    return {name: bind(args) for name, args in table.items()}
