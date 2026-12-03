"""Loopback fault proxies forward real public requests and retain upstream responses."""

import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import socket
import socketserver
import ssl
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

from runtime import Unavailable
from .transport import GRPC, HTTP, PACKAGE, SERVICES, WATCH, protobuf


class Proxy:
    def __init__(self, work, upstream, binding, method, fault, timeout, *, cafile=None, frames=1, **_):
        self.upstream, self.binding, self.method, self.fault = upstream, binding, method, fault
        self.timeout, self.cafile, self.frames = timeout, cafile, frames
        self.received, self.forwarded = threading.Event(), threading.Event()
        self.captured, self.release = threading.Event(), threading.Event()
        self.disconnected = threading.Event()
        self.reply = self.error = None
        self.counts = {"connections": 0, "http_requests": 0, "forwarded_requests": 0}
        self.path = f"/{PACKAGE}{SERVICES[method]}/{method}"
        self.server = self.channel = None
        if fault == "drop_all_before_forward":
            proxy = self

            class Dropped(socketserver.BaseRequestHandler):
                def handle(self):
                    proxy.counts["connections"] += 1
                    self.request.shutdown(socket.SHUT_RDWR)

            self.listen(socketserver.ThreadingTCPServer(("127.0.0.1", 0), Dropped), "http")
        elif binding == HTTP:
            self.serve_http(work)
        elif binding == GRPC:
            self.serve_grpc()
        else:
            raise ValueError(f"unknown binding {binding}")

    def listen(self, server, scheme):
        self.server = server
        self.thread = threading.Thread(
            target=server.serve_forever, kwargs={"poll_interval": 0.025}, daemon=True
        )
        self.thread.start()
        self.uri = f"{scheme}://127.0.0.1:{server.server_address[1]}"

    def wait(self, event):
        if not event.wait(self.timeout):
            raise TimeoutError("fault proxy did not reach its requested phase before the deadline")

    def hold(self):
        self.wait(self.release)

    def save(self, data):
        self.reply = data
        self.captured.set()

    def serve_http(self, work):
        proxy = self
        context = None
        if self.fault in {"wrong_dns_identity", "untrusted_certificate"}:
            directory = Path(work)
            directory.mkdir(parents=True, exist_ok=True)
            cert, key = directory / "cert.pem", directory / "key.pem"
            san = "DNS:wrong.invalid" if self.fault == "wrong_dns_identity" else "IP:127.0.0.1"
            try:
                subprocess.run(
                    [
                        "openssl",
                        "req",
                        "-x509",
                        "-newkey",
                        "rsa:2048",
                        "-nodes",
                        "-days",
                        "1",
                        "-subj",
                        "/CN=destiny-e2e",
                        "-addext",
                        "subjectAltName=" + san,
                        "-keyout",
                        str(key),
                        "-out",
                        str(cert),
                    ],
                    check=True,
                    capture_output=True,
                )
            except FileNotFoundError as e:
                raise Unavailable("openssl is required for TLS identity fixtures") from e
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(cert, key)
            if self.fault == "wrong_dns_identity":
                self.client_ca = str(cert)

        class Server(ThreadingHTTPServer):
            def get_request(self):
                conn, address = super().get_request()
                proxy.counts["connections"] += 1
                if context:
                    try:
                        conn = context.wrap_socket(conn, server_side=True)
                    except OSError:
                        conn.close()
                        raise
                return conn, address

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *_):
                pass

            def do_POST(self):
                proxy.counts["http_requests"] += 1
                if self.path != "/rpc" + proxy.path:
                    self.send_error(404)
                    return
                size = int(self.headers["Content-Length"])
                payload = self.rfile.read(size)
                proxy.received.set()
                if proxy.fault == "hold_request":
                    proxy.hold()
                origin = urlsplit(proxy.upstream)
                if origin.scheme == "https":
                    peer = http.client.HTTPSConnection(
                        origin.hostname,
                        origin.port,
                        timeout=proxy.timeout,
                        context=ssl.create_default_context(cafile=proxy.cafile),
                    )
                else:
                    peer = http.client.HTTPConnection(origin.hostname, origin.port, timeout=proxy.timeout)
                try:
                    headers = {
                        k: v
                        for k, v in self.headers.items()
                        if k.lower() in {"content-type", "authorization", "application_instance_uuid"}
                    }
                    peer.request("POST", origin.path.rstrip("/") + self.path, body=payload, headers=headers)
                    proxy.counts["forwarded_requests"] += 1
                    proxy.forwarded.set()
                    if proxy.fault in {"disconnect_after_forward", "deadline_after_forward"}:
                        self.drop()
                    upstream = peer.getresponse()
                    if proxy.method not in WATCH or upstream.status >= 300:
                        raw = upstream.read()
                        try:
                            proxy.save(json.loads(raw))
                        except ValueError:
                            proxy.save(raw.decode(errors="replace"))
                        if proxy.fault == "drop_reply":
                            self.drop()
                            return
                        if proxy.fault in {"disconnect_after_forward", "deadline_after_forward"}:
                            return
                        if proxy.fault == "hold_reply":
                            proxy.hold()
                        self.send_response(upstream.status)
                        self.send_header(
                            "Content-Type", upstream.getheader("content-type", "application/json")
                        )
                        self.send_header("Content-Length", str(len(raw)))
                        self.end_headers()
                        self.wfile.write(raw)
                        return
                    self.forward_stream(upstream)
                except (BrokenPipeError, ConnectionResetError):
                    return
                except Exception as e:
                    proxy.error = e
                    proxy.captured.set()
                    self.close_connection = True
                finally:
                    peer.close()

            def drop(self):
                self.close_connection = True
                try:
                    self.connection.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass

            def chunk(self, line):
                try:
                    self.wfile.write(f"{len(line):x}\r\n".encode() + line + b"\r\n")
                    self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError):
                    proxy.disconnected.set()
                    raise

            def forward_stream(self, upstream):
                self.send_response(upstream.status)
                self.send_header("Content-Type", upstream.getheader("content-type", "application/x-ndjson"))
                self.send_header("Transfer-Encoding", "chunked")
                self.end_headers()
                held, completed, n = None, 0, 0
                while line := upstream.readline():
                    if not line.endswith(b"\n"):
                        self.drop()
                        return
                    n += 1
                    header = json.loads(line).get("message", {}).get("header", {})
                    completed += bool(header.get("finalChunk"))
                    if proxy.fault == "hold_first_chunk" and n == 1:
                        proxy.hold()
                    if proxy.fault == "swap_first_two_chunks" and n == 1:
                        held = line
                        continue
                    if proxy.fault == "coalesce_first_two_records":
                        if n == 1:
                            held = line
                            continue
                        if n == 2:
                            line, held = held + line, None
                    self.chunk(line)
                    if held is not None:
                        self.chunk(held)
                        held = None
                    if proxy.fault == "hold_stream_after_first" and n == 1:
                        proxy.hold()
                    if (proxy.fault == "truncate_after_first_chunk" and n == 1) or (
                        proxy.fault == "disconnect_after_frames" and completed == proxy.frames
                    ):
                        self.drop()
                        return
                self.wfile.write(b"0\r\n\r\n")

        self.listen(Server(("127.0.0.1", 0), Handler), "https" if context else "http")

    def serve_grpc(self):
        try:
            import grpc
            from google.protobuf import json_format
        except ImportError as e:
            raise Unavailable("binary fault proxy requires grpcio and protobuf") from e
        origin = urlsplit(self.upstream if "://" in self.upstream else "//" + self.upstream)
        if origin.scheme in {"grpcs", "https"}:
            certs = Path(self.cafile).read_bytes() if self.cafile else None
            self.channel = grpc.secure_channel(origin.netloc, grpc.ssl_channel_credentials(certs))
        else:
            self.channel = grpc.insecure_channel(origin.netloc)
        response_type = type(protobuf(self.method + "Response", {}))

        def unary(payload, ctx):
            self.counts["connections"] += 1
            self.received.set()
            if self.fault == "hold_request":
                self.hold()
            metadata = tuple(
                (k, v)
                for k, v in ctx.invocation_metadata()
                if k in {"authorization", "application_instance_uuid"}
            )
            try:
                self.counts["forwarded_requests"] += 1
                future = self.channel.unary_unary(self.path).future(
                    payload, metadata=metadata, timeout=self.timeout
                )
                self.forwarded.set()
                if self.fault in {"disconnect_after_forward", "deadline_after_forward"}:
                    ctx.abort(grpc.StatusCode.UNAVAILABLE, "connection interrupted by fault proxy")
                raw = future.result()
                self.save(json_format.MessageToDict(response_type.FromString(raw)))
                if self.fault == "hold_reply":
                    self.hold()
                if self.fault == "drop_reply":
                    ctx.abort(grpc.StatusCode.UNAVAILABLE, "connection interrupted by fault proxy")
                return raw
            except grpc.RpcError as e:
                self.error = e
                self.captured.set()
                ctx.abort(e.code(), e.details())

        def watch(payload, ctx):
            metadata = tuple(
                (k, v)
                for k, v in ctx.invocation_metadata()
                if k in {"authorization", "application_instance_uuid"}
            )
            self.counts["connections"] += 1
            self.counts["forwarded_requests"] += 1
            self.received.set()
            upstream = self.channel.unary_stream(self.path)(payload, metadata=metadata, timeout=self.timeout)
            self.forwarded.set()

            def cancel():
                upstream.cancel()
                self.disconnected.set()

            ctx.add_callback(cancel)
            try:
                yield from upstream
            except grpc.RpcError as e:
                if ctx.is_active():
                    ctx.abort(e.code(), e.details())
            finally:
                upstream.cancel()

        if self.method in WATCH and self.fault != "observe_close":
            self.channel.close()
            raise Unavailable(
                "binary watch proxy supports observing cancellation; use HTTP for record faults"
            )
        self.grpc_pool = ThreadPoolExecutor(4)
        self.server = grpc.server(self.grpc_pool)
        operation = (
            grpc.unary_stream_rpc_method_handler(watch)
            if self.method in WATCH
            else grpc.unary_unary_rpc_method_handler(unary)
        )
        handler = grpc.method_handlers_generic_handler(
            PACKAGE + SERVICES[self.method], {self.method: operation}
        )
        self.server.add_generic_rpc_handlers((handler,))
        port = self.server.add_insecure_port("127.0.0.1:0")
        assert port
        self.server.start()
        self.uri = f"http://127.0.0.1:{port}"

    def close(self):
        self.release.set()
        if self.channel is not None:
            self.server.stop(0).wait(timeout=3)
            self.channel.close()
            self.grpc_pool.shutdown(wait=True)
        elif self.server is not None:
            self.server.shutdown()
            self.server.server_close()
            self.thread.join(timeout=3)
