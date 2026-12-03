"""NDJSON control port for a separately launched, installed Carbon game client.

Run inside destiny-native --python. This peer returns SDK responses and local
game observations. The independent test runner owns every scenario assertion.
"""

import http.client
import json
import os
import sys
import threading
import uuid

import destiny
import scheduler
from destiny_carbon import Client, GrpcTransport, HttpTransport, RpcError, configure_identity, run_standalone


class Capability(Exception):
    pass


class Pending:
    def __init__(self, fn):
        self.ready = scheduler.QueueChannel()
        self.error = self.value = None
        self.done = False

        def execute():
            try:
                self.value = fn()
            except BaseException as e:
                self.error = e
            finally:
                self.done = True
                self.ready.send(True)

        self.task = scheduler.tasklet(execute)()

    def take(self):
        if not self.done:
            self.ready.receive()
        if self.error is not None:
            raise self.error
        return self.value


class Game:
    def __init__(self, q):
        if q["version"] != os.getenv("DESTINY_E2E_CARBON_VERSION", "current"):
            raise Capability(f"this process hosts a different client release than {q['version']}")
        meta = q["metadata"]
        configure_identity(meta.get("application_instance_uuid", ""), meta["authorization"])
        self.clients, self.streams, self.pending = {}, {}, {}
        self.park = destiny.Ballpark()
        self.park.isMaster = True
        self.park.solarsystemID = int(q["system"])
        settings = destiny.settings.GetDefault()
        destiny.settings.Apply(settings)
        orientation = (1, 1) if settings.useDynamicalOrientation else ()
        self.ship = self.park.AddBall(
            1, 1e6, 1, 1000, True, False, False, True, False, 0, 0, 0, 0, 0, 0, 1, 1, *orientation
        )

    def client(self, q):
        key = q["binding"], q["uri"]
        if key not in self.clients:
            transport = {"grpc": GrpcTransport, "http-protojson": HttpTransport}[key[0]]
            self.clients[key] = Client(transport(key[1]))
        return self.clients[key]

    def close_watch(self, handle):
        it, first = self.streams.pop(handle)
        if first and first.task.alive:
            first.task.kill()
        it.close()

    def close(self):
        for handle in list(self.streams):
            self.close_watch(handle)
        for job in self.pending.values():
            if job.task.alive:
                job.task.kill()
        self.park.Pause()
        self.park.ClearAll()

    def dispatch(self, op, q):
        if op in ("invoke", "start_call"):

            def invoke():
                return self.client(q).call(q["method"], q["request"], timeout=q["timeout_seconds"])

            if op == "invoke":
                return invoke()
            handle = uuid.uuid4().hex
            self.pending[handle] = Pending(invoke)
            return handle
        if op == "take_result":
            return self.pending.pop(q["pending"]).take()
        if op == "open_watch":
            handle = uuid.uuid4().hex
            it = self.client(q).watch(q["method"], q["request"], timeout=q["timeout_seconds"])
            # Start the real connection before returning its handle to the controller.
            self.streams[handle] = (it, Pending(lambda: next(it)))
            return handle
        if op == "read_watch":
            handle = q["watch"]
            it, first = self.streams[handle]
            self.streams[handle] = (it, None)
            return first.take() if first else next(it)
        if op == "close_watch":
            self.close_watch(q["watch"])
            return None
        if op == "local_input":
            direction = q["direction"]
            self.park.GotoDirection(self.ship.id, *(direction.get(k, 0) for k in "xyz"))
            self.park.Evolve()
            return None
        if op == "local_state":
            return {"tick": self.park.currentTime, "position_m": [self.ship.x, self.ship.y, self.ship.z]}
        if op == "invoke_with_retry":
            operation = getattr(self.client(q), "call_with_retry", None)
            if operation is None:
                raise Capability("installed client does not expose a retry policy with a shared deadline")
            return operation(q["method"], q["request"], timeout=q["deadline_seconds"])
        raise Capability(f"unsupported game client operation {op!r}")


def main():
    output = os.fdopen(os.dup(sys.stdout.fileno()), "wb")
    os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
    inbox = scheduler.QueueChannel()
    games = {}

    def receive():
        for line in sys.stdin.buffer:
            inbox.send(line)
        inbox.send(None)

    threading.Thread(target=receive, daemon=True).start()

    def serve():
        while (line := inbox.receive()) is not None:
            try:
                q = json.loads(line)
                op = q["op"]
                if op == "connect":
                    if games:
                        raise Capability(
                            "the SDK has one process identity; open another peer process for another client"
                        )
                    handle = uuid.uuid4().hex
                    games[handle] = Game(q)
                    value = handle
                elif op == "disconnect":
                    games.pop(q["client"]).close()
                    value = None
                else:
                    value = games[q["client"]].dispatch(op, q)
                reply = {"result": value}
            except Exception as e:
                if isinstance(e, RpcError):
                    code = e.code
                elif isinstance(e, Capability):
                    code = "UNSUPPORTED_CAPABILITY"
                elif isinstance(e, TimeoutError):
                    code = "DEADLINE_EXCEEDED"
                elif isinstance(e, (ConnectionError, http.client.IncompleteRead)):
                    code = "UNAVAILABLE"
                elif isinstance(e, StopIteration):
                    code = "END_OF_STREAM"
                else:
                    code = type(e).__name__
                reply = {"error": {"code": code, "message": str(e)}}
            output.write(json.dumps(reply, allow_nan=False).encode() + b"\n")
            output.flush()
        for game in games.values():
            game.close()

    run_standalone(serve)
    output.close()


if __name__ == "__main__":
    main()
