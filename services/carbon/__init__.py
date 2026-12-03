"""Blue client for carbon.destiny.v1. Calls accept and return standard ProtoJSON."""

import http.client
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

from . import _destiny_carbon as _native

configure_identity = _native.configure
_grpc_workers = ThreadPoolExecutor(max_workers=8, thread_name_prefix="destiny-grpc")

_SERVICES = {
    "PlaceTogether": "MatchmakingService",
    "ResolvePlacement": "MatchmakingService",
    "RelocateMatch": "MatchmakingService",
    "RetireMatch": "MatchmakingService",
    "ApplyCommand": "SimulationService",
    "WatchBallpark": "SimulationService",
    "WatchView": "ReplicationService",
}
_STREAMS = {"WatchBallpark", "WatchView"}
_CODES = (
    "OK", "CANCELLED", "UNKNOWN", "INVALID_ARGUMENT", "DEADLINE_EXCEEDED",
    "NOT_FOUND", "ALREADY_EXISTS", "PERMISSION_DENIED", "RESOURCE_EXHAUSTED",
    "FAILED_PRECONDITION", "ABORTED", "OUT_OF_RANGE", "UNIMPLEMENTED",
    "INTERNAL", "UNAVAILABLE", "DATA_LOSS", "UNAUTHENTICATED",
)


class RpcError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def run_standalone(function, *args):
    """Run a Carbon command-line script while Blue drives cooperative socket I/O."""
    import blue
    import scheduler

    if scheduler.getcurrent() is not scheduler.getmain():
        return function(*args)
    result = []
    errors = []

    def work():
        try:
            result.append(function(*args))
        except BaseException as error:
            errors.append(error)

    task = scheduler.tasklet(work)()
    while task.alive:
        blue.os.Pump()
    if errors:
        raise errors[0]
    return result[0]


def _native_call(function, *args):
    # Blue's main OS thread hosts many cooperative gameplay tasklets. Keep a
    # slow external gRPC response off that thread while the tasklet yields.
    if threading.current_thread() is threading.main_thread():
        try:
            import scheduler
        except ImportError:
            pass
        else:
            if scheduler.getcurrent() is not scheduler.getmain():
                ready = scheduler.QueueChannel()
                future = _grpc_workers.submit(function, *args)
                future.add_done_callback(lambda _: ready.send(True))
                ready.receive()
                return future.result()
    return function(*args)


def _invoke(function, *args):
    try:
        return _native_call(function, *args)
    except _native.RpcError as error:
        number, detail = error.args
        raise RpcError(_CODES[number] if 0 <= number < len(_CODES) else "UNKNOWN", detail) from error


class GrpcTransport:
    """Native carbon-grpc credentials applied to generated C++ clients."""

    def __init__(self, target):
        # Placement advertises an absolute URI. A bare host:port is also useful
        # for a private in-cluster bootstrap address.
        tls = False
        if "://" in target:
            url = urlsplit(target)
            if url.scheme not in ("http", "https") or not url.netloc or url.username or url.password or url.path not in ("", "/") or url.query or url.fragment:
                raise ValueError("expected a gRPC service URI or host:port")
            target, tls = url.netloc, url.scheme == "https"
        self._channel = _native.channel(target, tls)

    def call(self, service, method, request, timeout):
        return json.loads(_invoke(_native.unary, self._channel, method, json.dumps(request), timeout))

    def watch(self, service, method, request, timeout):
        stream = _invoke(_native.stream, self._channel, method, json.dumps(request), timeout)
        while True:
            message = _invoke(_native.next_message, stream)
            if message is None:
                return
            yield json.loads(message)


class HttpTransport:
    """Summer's HTTP ProtoJSON binding with NDJSON server streams."""

    def __init__(self, origin):
        url = urlsplit(origin)
        if url.scheme not in ("http", "https") or not url.hostname or url.username or url.password or url.path not in ("", "/") or url.query or url.fragment:
            raise ValueError("expected an HTTP(S) service origin")
        self._connection = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
        self._host, self._port = url.hostname, url.port

    def _open(self, service, method, request, timeout):
        instance, token, _ = _native.identity()
        headers = {"Content-Type": "application/json"}
        if instance:
            headers["application_instance_uuid"] = instance
        if token:
            headers["authorization"] = token
        connection = self._connection(self._host, self._port, timeout=timeout)
        try:
            path = f"/rpc/carbon.destiny.v1.{service}/{method}"
            connection.request("POST", path, json.dumps(request).encode(), headers)
            response = connection.getresponse()
            if response.status >= 300:
                raw = response.read()
                try:
                    error = json.loads(raw)["error"]
                except (KeyError, ValueError):
                    raise RpcError("UNKNOWN", f"HTTP {response.status}") from None
                raise RpcError(error["code"], error["message"])
            return connection, response
        except BaseException:
            connection.close()
            raise

    def call(self, service, method, request, timeout):
        connection, response = self._open(service, method, request, timeout)
        try:
            return json.load(response)
        finally:
            connection.close()

    def watch(self, service, method, request, timeout):
        connection, response = self._open(service, method, request, timeout)
        try:
            for line in response:
                record = json.loads(line)
                if "error" in record:
                    error = record["error"]
                    raise RpcError(error["code"], error["message"])
                yield record["message"]
        finally:
            connection.close()


class Client:
    """Bind one advertised service endpoint to a transport. Close streams after use."""

    def __init__(self, transport):
        self.transport = transport

    def call(self, method, request, *, timeout=30):
        if method not in _SERVICES or method in _STREAMS:
            raise ValueError("unknown unary method")
        return self.transport.call(_SERVICES[method], method, request, timeout)

    def watch(self, method, request, *, timeout=60):
        if method not in _STREAMS:
            raise ValueError("unknown streaming method")
        return self.transport.watch(_SERVICES[method], method, request, timeout)
