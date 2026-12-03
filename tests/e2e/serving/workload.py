import math
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager

from runtime import RemoteError, Unavailable
from .client import Feed, RpcError, endpoint
from .transport import WireStream


def objective(s, key, *, integer=False):
    settings = s.profile.get("objectives", {})
    if key not in settings:
        raise Unavailable(f"serving.objectives.{key} must name the deployment's declared budget")
    value = settings[key]
    assert isinstance(value, (int, float)) and math.isfinite(value) and value > 0, (key, value)
    if integer:
        assert type(value) is int
    return value


def timed(operation, *args, **kwargs):
    start = time.monotonic()
    value = operation(*args, **kwargs)
    return value, 1000 * (time.monotonic() - start)


def concurrent(operations, workers):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        tasks = [pool.submit(op) for op in operations]
        return [f.result() for f in tasks]


@contextmanager
def carbon(s, version="current"):
    """Control an external installed game client through its public automation surface."""
    channels = s.ctx.config.get("channels", {})
    channel = (
        "carbon_client_previous"
        if version != "current" and "carbon_client_previous" in channels
        else "carbon_client"
    )

    def call(op, **args):
        try:
            return s.ctx.call(channel, op, **args)
        except RemoteError as error:
            if error.code == "UNSUPPORTED_CAPABILITY":
                raise Unavailable(error.message) from None
            raise RpcError(error.code, error.message) from None

    client = call(
        "connect", version=version, identity="gameplay", metadata=s.identity("gameplay"), system=s.system
    )

    class Client:
        def op(self, op, **args):
            return call(op, client=client, **args)

        def request(self, p, method, body, binding, *, timeout=None, uri=None, asynchronous=False):
            role = {
                "ApplyCommand": "simulation",
                "WatchView": "replication",
                "WatchBallpark": "simulation",
            }.get(method)
            if uri is None:
                uri = endpoint(p, role, binding) if role else s.profile["matchmaker"][binding]
            return self.op(
                "start_call" if asynchronous else "invoke",
                uri=uri,
                binding=binding,
                method=method,
                request=body,
                timeout_seconds=timeout or s.timeout,
            )

        def watch(self, p, ego, binding, *, uri=None):
            handle = self.op(
                "open_watch",
                uri=uri or endpoint(p, "replication", binding),
                binding=binding,
                method="WatchView",
                request={"authority": p["authority"], "ego": ego},
                timeout_seconds=s.timeout,
            )

            def receive():
                while True:
                    yield self.op("read_watch", watch=handle)

            return Feed(
                WireStream(receive(), lambda: self.op("close_watch", watch=handle)), p["authority"], ego, None
            )

    try:
        yield Client()
    finally:
        call("disconnect", client=client)
