"""Transport regressions for the acceptance harness, independent of roadmap verdicts."""

import json
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import Mock

from runtime import RemoteError
from .client import HTTP, Serving
from .transport import http_call, ndjson


class FixtureFallback(unittest.TestCase):
    def test_partial_fixture_forwards_and_captures_the_actual_upstream_reply(self):
        requests = []

        class Upstream(BaseHTTPRequestHandler):
            def do_POST(self):
                requests.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                reply = json.dumps({"observed": requests[-1]["affinityKey"]}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(reply)))
                self.end_headers()
                self.wfile.write(reply)

            def log_message(self, *_):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Upstream)
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.025}, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as work:
                ctx = Mock()
                ctx.tmp = Path(work)
                ctx.config = {"channels": {"serving_fixture": {}}, "serving": {"timeout_seconds": 3}}
                ctx.call.side_effect = RemoteError("UNSUPPORTED_CAPABILITY", "no proxy on this deployment")
                with Serving(ctx) as serving:
                    proxy = serving.fixture(
                        "one_shot_proxy",
                        method="ResolvePlacement",
                        binding=HTTP,
                        fault="drop_reply",
                        upstream=f"http://127.0.0.1:{server.server_port}",
                    )
                    body = {"solarSystemId": "123", "affinityKey": "équipe"}
                    with self.assertRaises(ConnectionError):
                        http_call(proxy["uri"], "ResolvePlacement", body, {}, 3)
                    self.assertEqual(
                        serving.fixture("captured_reply", proxy=proxy["id"]), {"observed": "équipe"}
                    )
                    self.assertEqual(requests, [body])
        finally:
            server.shutdown()
            server.server_close()
            thread.join(3)

    def test_external_fault_failure_is_reported_to_the_case(self):
        ctx = Mock()
        ctx.config = {"channels": {"serving_fixture": {}}}
        ctx.call.side_effect = RemoteError("UNAVAILABLE", "control plane is down")
        with Serving(ctx) as serving:
            with self.assertRaisesRegex(RemoteError, "control plane is down"):
                serving.fixture("one_shot_proxy", method="ApplyCommand")

    def test_trailing_partial_record_cannot_be_installed(self):
        stream = ndjson([b'{"mess', b'age":1}\n{"mes', b'sage":2}\n{"m'])
        self.assertEqual(next(stream), b'{"message":1}')
        self.assertEqual(next(stream), b'{"message":2}')
        with self.assertRaisesRegex(ValueError, "inside"):
            next(stream)
