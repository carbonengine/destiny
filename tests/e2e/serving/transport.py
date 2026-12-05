"""Consume the public wire contract without loading any server or Carbon client code."""

import functools
import http.client
import json
import os
from pathlib import Path
import ssl
import subprocess
import tempfile
from urllib.parse import urlsplit

from runtime import Unavailable


SERVICES = {
    "PlaceTogether": "MatchmakingService",
    "ResolvePlacement": "MatchmakingService",
    "RetireMatch": "MatchmakingService",
    "RelocateMatch": "MatchmakingService",
    "ApplyCommand": "SimulationService",
    "WatchBallpark": "SimulationService",
    "WatchView": "ReplicationService",
}
PACKAGE = "carbon.destiny.v1."
HTTP = "http-protojson"
GRPC = "grpc"
WATCH = {"WatchBallpark", "WatchView"}


class RpcError(Exception):
    def __init__(self, code, message="", status=None, raw=None):
        self.code, self.message, self.status = code, message, status
        self.raw = raw
        super().__init__(f"{code}: {message}")


def expect(code, operation, *args, **kwargs):
    codes = {code} if isinstance(code, str) else set(code)
    try:
        operation(*args, **kwargs)
    except RpcError as error:
        assert error.code in codes, f"expected {sorted(codes)}, received {error}"
        return error
    raise AssertionError(f"expected {sorted(codes)}, request succeeded")


def envelope(line, status):
    doc = json.loads(line)
    if "error" in doc:
        assert set(doc) == {"error"}, "stream combined a failure with a message"
        error = doc["error"]
        raise RpcError(error["code"], error.get("message", ""), status, line)
    assert set(doc) == {"message"}, f"unexpected stream envelope keys {list(doc)}"
    return doc["message"]


def ndjson(parts):
    pending = bytearray()
    for part in parts:
        pending.extend(part)
        start = 0
        while (end := pending.find(b"\n", start)) != -1:
            if pending[start:end].strip():
                yield bytes(pending[start:end])
            start = end + 1
        del pending[:start]
    if pending.strip():
        raise ValueError("stream ended inside an NDJSON record")


class WireStream:
    def __init__(self, iterator, close):
        self.iterator, self._close, self.closed = iter(iterator), close, False

    def chunk(self):
        if self.closed:
            raise StopIteration
        return next(self.iterator)

    def close(self):
        if not self.closed:
            self.closed = True
            self._close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


def http_call(uri, method, body, metadata, timeout, *, read_size=65536, cafile=None, sent=None, on_read=None):
    origin = urlsplit(uri)
    if origin.scheme not in {"https", "http"} or not origin.hostname:
        raise ValueError(f"invalid HTTP origin {uri!r}")
    if origin.scheme == "https":
        conn = http.client.HTTPSConnection(
            origin.hostname, origin.port, timeout=timeout, context=ssl.create_default_context(cafile=cafile)
        )
    else:
        conn = http.client.HTTPConnection(origin.hostname, origin.port, timeout=timeout)
    path = f"{origin.path.rstrip('/')}/rpc/{PACKAGE}{SERVICES[method]}/{method}"
    payload = body if isinstance(body, bytes) else json.dumps(body, allow_nan=False).encode()
    try:
        conn.request("POST", path, payload, {"Content-Type": "application/json", **metadata})
        if sent is not None:
            sent.set()
        response = conn.getresponse()
        if not 200 <= response.status < 300:
            raw = response.read()
            try:
                error = json.loads(raw)["error"]
            except (ValueError, KeyError, TypeError):
                raise RpcError(f"HTTP_{response.status}", raw.decode(errors="replace"), response.status)
            raise RpcError(error["code"], error.get("message", ""), response.status, raw)
        if method not in WATCH:
            return json.loads(response.read())
        assert response.getheader("content-type", "").split(";")[0] == "application/x-ndjson"

        def finish():
            response.close()
            conn.close()

        def pieces():
            while part := response.read1(read_size):
                if on_read is not None:
                    on_read(part)
                yield part

        lines = ndjson(pieces())
        return WireStream((envelope(line, response.status) for line in lines), finish)
    except BaseException:
        conn.close()
        raise
    finally:
        if method not in WATCH:
            conn.close()


@functools.lru_cache(maxsize=4)
def descriptors(root=None):
    try:
        from google.protobuf import descriptor_pb2, descriptor_pool
    except ImportError as error:
        raise Unavailable("Install protobuf for binary RPC and serialized-size checks") from error
    proto = Path(root).resolve() if root else Path(__file__).resolve().parents[3] / "proto"
    if proto.is_file():
        contract, proto = [proto.name], proto.parent
    else:
        contract = [
            "carbon/destiny/v1/" + s + ".proto"
            for s in ("ballpark", "matchmaking", "replication", "simulation")
        ]
    with tempfile.TemporaryDirectory() as work:
        output = Path(work) / "v1.pb"
        args = [
            "protoc",
            "-I",
            str(proto),
            "--include_imports",
            f"--descriptor_set_out={output}",
            *(str(proto / filename) for filename in contract),
        ]
        try:
            from grpc_tools import protoc
        except ImportError:
            try:
                complete = subprocess.run(args, cwd=proto, capture_output=True, text=True)
            except FileNotFoundError as error:
                raise Unavailable("Install protoc or grpcio-tools to compile the public schema") from error
            if complete.returncode:
                raise RuntimeError(f"public schema compilation failed: {complete.stderr.strip()}")
        else:
            if protoc.main(args):
                raise RuntimeError("grpcio-tools could not compile the public schema")
        files = descriptor_pb2.FileDescriptorSet.FromString(output.read_bytes())
    pool = descriptor_pool.DescriptorPool()
    for entry in files.file:
        pool.Add(entry)
    return pool


def protobuf(name, data, root=None):
    pool = descriptors(root)
    from google.protobuf import json_format, message_factory

    cls = message_factory.GetMessageClass(pool.FindMessageTypeByName(PACKAGE + name))
    return json_format.ParseDict(data, cls())


def grpc_channel(uri, cafile):
    try:
        import grpc
    except ImportError as error:
        raise Unavailable("Install grpcio for binary RPC coverage") from error
    target = urlsplit(uri if "://" in uri else "//" + uri)
    if target.scheme in {"https", "grpcs"} or cafile is not None:
        certs = Path(cafile).read_bytes() if cafile else None
        return grpc.secure_channel(target.netloc, grpc.ssl_channel_credentials(certs))
    return grpc.insecure_channel(target.netloc)


def grpc_call(uri, method, body, metadata, timeout, *, cafile=None, root=None):
    channel = grpc_channel(uri, cafile)
    import grpc
    from google.protobuf import json_format

    path = f"/{PACKAGE}{SERVICES[method]}/{method}"
    try:
        data = protobuf(method + "Request", body, root).SerializeToString()
        response_type = type(protobuf(method + "Response", {}, root))
        decode = lambda raw: json_format.MessageToDict(response_type.FromString(raw))
        if method in WATCH:
            stream = channel.unary_stream(path, response_deserializer=decode)(
                data, metadata=tuple(metadata.items()), timeout=timeout
            )

            def receive():
                try:
                    yield from stream
                except grpc.RpcError as error:
                    raise RpcError(error.code().name, error.details()) from None

            def finish():
                stream.cancel()
                channel.close()

            return WireStream(receive(), finish)
        return channel.unary_unary(path, response_deserializer=decode)(
            data, metadata=tuple(metadata.items()), timeout=timeout
        )
    except grpc.RpcError as error:
        channel.close()
        raise RpcError(error.code().name, error.details()) from None
    except BaseException:
        channel.close()
        raise
    finally:
        if method not in WATCH:
            channel.close()


def secret(value):
    if isinstance(value, str) and value.startswith("env:"):
        key = value[4:]
        if key not in os.environ:
            raise Unavailable(f"missing credential environment variable {key}")
        return os.environ[key]
    return value
