import contextlib
import io
import json
import sys
import tempfile
import threading
import unittest
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from shadow.__main__ import main
from shadow.capture import Writer, compare, read, scenario
from shadow.contract import ContractError, decode, encode, response
from shadow.observer import LiveCapture
from shadow.transport import Http, Process

BALL = {"ballId": "9007199254740993", "generation": "1"}
AUTHORITY = {"solarSystemId": "42", "matchId": "shadow", "epoch": "1"}
RESET = {"op": "reset", "solar_system_id": "42", "tick_interval_ms": 1000}
SPAWN = {
    "authority": AUTHORITY, "commandId": "AAAAAAAAAAAAAAAAAAAAAQ==",
    "spawn": {"objectId": BALL["ballId"], "affinityKey": "test", "positionM": {}},
}
GO = {
    "authority": AUTHORITY, "commandId": "AAAAAAAAAAAAAAAAAAAAAg==",
    "control": {"subject": BALL, "gotoDirection": {"x": 1}},
}
STEPS = [RESET, {"op": "tick", "commands": [SPAWN, GO]},
         {"op": "tick", "commands": []}, {"op": "tick", "commands": []}]

# Test double for protocol mechanics. CI uses the separate native oracle.
BASELINE = """
import json, sys
ball = {"ballId":"9007199254740993","generation":"1"}
for index, line in enumerate(sys.stdin):
    request = json.loads(line)
    item = {"state":{"ball":ball,"positionM":{"x":2*index},"velocityMps":{"x":2},
                     "mode":"BALL_MODE_GOTO"}}
    print(json.dumps({"tick":str(index), "outcomes":[{"ball":ball} for _ in request.get("commands", [])],
                      "records":[item] if index else [], "live_ball_count":str(int(index > 0))}), flush=True)
"""


class CandidateHandler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if body["op"] == "reset":
            self.server.tick = 0
            self.server.position = 0
            self.server.resets += 1
        else:
            self.server.tick += 1
            self.server.position += 2
        tick = self.server.tick
        state = {"ball": BALL, "mode": "BALL_MODE_GOTO", "radiusM": 0.0,
                 "positionM": {"x": self.server.position, "y": 0.0}, "velocityMps": {"x": 2.0}}
        result = {
            "tick": str(tick), "live_ball_count": "1" if tick else "0",
            "records": [{"state": state, "isCloaked": False}] if tick else [],
            "outcomes": [{"ball": BALL}] * len(body.get("commands", [])),
        }
        status = 200
        if fault := self.server.fault:
            status = fault(tick, result)
        raw = json.dumps(result).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


@contextlib.contextmanager
def worker(fault=None):
    with ThreadingHTTPServer(("127.0.0.1", 0), CandidateHandler) as server:
        server.resets = 0
        server.fault = fault
        thread = threading.Thread(target=lambda: server.serve_forever(poll_interval=0.01))
        thread.start()
        try:
            yield server, f"http://127.0.0.1:{server.server_port}/shadow/v1/step"
        finally:
            server.shutdown()
            thread.join()


class TestShadow(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        directory = Path(self.directory.name)
        self.capture = directory / "capture.ndjson"
        self.report = directory / "report.json"
        self.scenario = directory / "scenario.ndjson"
        header = {"format": "destiny-shadow", "version": 1, "kind": "scenario", "name": "mechanics"}
        self.scenario.write_bytes(b"".join(encode(step) for step in (header, *STEPS)))
        self.reference = [sys.executable, "-c", BASELINE]

    def record_args(self, action="record"):
        return [
            action, str(self.scenario), str(self.capture), "--reference-command",
            json.dumps(self.reference), "--reference-revision", "test",
        ]

    def run_cli(self, args):
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.TextIOWrapper(io.BytesIO())), contextlib.redirect_stderr(stderr):
            status = main(args)
        return status, stderr.getvalue()

    def record(self):
        result = self.run_cli(self.record_args())
        self.assertEqual(result, (0, ""))

    def test_record_replay_with_independent_http_implementation(self):
        self.record()
        with worker() as (server, endpoint):
            result = self.run_cli([
                "replay", str(self.capture), "--require-source", "fixture", "--candidate-http",
                endpoint, "--repeat", "3", "--reference-command", json.dumps(self.reference),
                "--report", str(self.report), "--candidate-identity", "test image",
            ])
            self.assertEqual(result, (0, ""))
            self.assertEqual(server.resets, 3)
        report = json.loads(self.report.read_text())
        self.assertEqual(report["coverage"]["movement_ticks"], 2)
        self.assertEqual(report["coverage"]["same_tick_batches"], 1)
        self.assertEqual(report["candidate_identity"], "test image")

    def test_failed_mirror_never_publishes_capture(self):
        def incorrect_movement(tick, result):
            if tick == 2:
                result["records"][0]["state"]["positionM"]["x"] += 0.05
            return 200

        with worker(incorrect_movement) as (_, endpoint):
            status, diagnostic = self.run_cli(self.record_args("mirror") + ["--candidate-http", endpoint])
        self.assertEqual(status, 1)
        self.assertIn("candidate tick 2.ball[9007199254740993:1].positionM.x", diagnostic)
        self.assertFalse(self.capture.exists())

    def test_order_and_precision_are_enforced(self):
        self.record()
        _, frames, _, _ = read(self.capture)
        step, expected, records = frames[1]
        self.assertEqual(step["commands"][0]["commandId"], SPAWN["commandId"])
        changed = deepcopy(expected)
        changed["records"][0]["state"]["ball"]["ballId"] = "9007199254740992"
        with self.assertRaisesRegex(ContractError, "missing"):
            compare(changed, expected, records, 1, "candidate")
        changed = deepcopy(expected)
        changed["records"][0]["state"]["ball"]["ballId"] = 9007199254740993
        with self.assertRaisesRegex(ContractError, "canonical 64-bit"):
            compare(changed, expected, records, 1, "candidate")
        expected["outcomes"][1] = {"code": "NOT_FOUND", "message": "reason"}
        changed = deepcopy(expected)
        changed["outcomes"].reverse()
        with self.assertRaisesRegex(ContractError, r"outcomes\[0\]"):
            compare(changed, expected, records, 1, "candidate")
        changed = deepcopy(expected)
        changed["outcomes"][1]["message"] = "diagnostic wording may differ"
        changed["records"][0]["state"]["positionM"]["x"] += 0.0000002
        compare(changed, expected, records, 1, "candidate")

    def test_count_and_tick_cannot_be_forged(self):
        self.record()
        _, frames, _, _ = read(self.capture)
        _, expected, records = frames[1]
        changed = deepcopy(expected)
        changed["live_ball_count"] = "2"
        with self.assertRaisesRegex(ContractError, "live_ball_count"):
            compare(changed, expected, records, 1, "candidate")
        changed["tick"] = "2"
        with self.assertRaisesRegex(ContractError, "received tick 2"):
            compare(changed, expected, records, 1, "candidate")

    def test_partial_modified_and_trailing_captures_are_rejected(self):
        self.record()
        raw = self.capture.read_bytes()
        for malformed, error in (
            (b"\n".join(raw.splitlines()[:-1]) + b"\n", "missing final seal"),
            (raw.replace(b'"reference_revision":"test"', b'"reference_revision":"other"'), "checksum"),
            (raw + b"{}\n", "data after final seal"),
            (raw.replace(b'"sequence":2', b'"sequence":3'), "frame.sequence"),
            (raw.replace(b'"version":1', b'"version":2'), "header.version"),
        ):
            with self.subTest(error=error):
                self.capture.write_bytes(malformed)
                with self.assertRaisesRegex(ContractError, error):
                    read(self.capture)

    def test_reset_only_cannot_seal(self):
        with Writer(self.capture, "empty", "test", "fixture") as writer:
            writer.append(RESET, {"tick": "0", "outcomes": [], "records": [], "live_ball_count": "0"})
            with self.assertRaisesRegex(ContractError, "capture coverage"):
                writer.seal()
        self.assertFalse(self.capture.exists())

    def test_binary_and_object_validation(self):
        contents = self.scenario.read_bytes()
        self.scenario.write_bytes(contents.replace(b'AAAAAAAAAAAAAAAAAAAAAQ==', b'AAAAAAAAAAAAAAAAAAAAAR=='))
        with self.assertRaisesRegex(ContractError, "canonical base64"):
            scenario(self.scenario)
        with self.assertRaisesRegex(ContractError, "duplicate JSON key"):
            decode(b'{"op":"reset","op":"tick"}')
        with self.assertRaisesRegex(ContractError, "non-finite"):
            decode(b'{"x":NaN}')

    def test_crash_timeout_and_unsolicited_response_fail(self):
        for script, reason in (
            ("raise SystemExit(2)", "missing or unterminated"),
            ("import time; time.sleep(2)", "timed out"),
            ("import sys; sys.stdin.readline(); print('{}'); print('{}', flush=True)",
             "unexpected response after the final step"),
            ("import sys; sys.stdin.readline(); print('{}', flush=True); raise SystemExit(3)",
             "exited with status 3"),
        ):
            with self.subTest(reason=reason):
                with self.assertRaisesRegex(ContractError, reason):
                    with Process([sys.executable, "-c", script], 0.25, "test adapter") as adapter:
                        adapter.step(RESET)

    def test_http_status_is_failure(self):
        with worker(lambda *_: 503) as (_, endpoint):
            with self.assertRaisesRegex(ContractError, "HTTP status 503"):
                Http(endpoint, 1, "test HTTP").step(RESET)

    def test_live_capture_rejects_abort_and_requires_explicit_seal(self):
        self.record()
        _, frames, _, _ = read(self.capture)
        output = self.capture.with_name("live.ndjson")
        observer = LiveCapture(output, "observed", "test")
        for step, result, _ in frames:
            observer.committed(step, result)
        self.assertFalse(output.exists())
        observer.abort()
        with self.assertRaisesRegex(ContractError, "before its explicit seal"):
            observer.seal()
        observer.thread.join(1)
        self.assertFalse(output.exists())
        observer = LiveCapture(output, "observed", "test")
        for step, result, _ in frames:
            observer.committed(step, result)
        observer.seal()
        self.assertEqual(read(output)[0]["source"], "live")

    def test_live_gate_checks_source_and_approved_digest_before_contacting_worker(self):
        self.record()
        with worker() as (server, endpoint):
            for arguments, reason in (
                (["--require-source", "live"], "capture source"),
                (["--capture-sha256", "0" * 64], "approved digest differs"),
            ):
                status, diagnostic = self.run_cli([
                    "replay", str(self.capture), "--candidate-http", endpoint,
                    "--report", str(self.report), *arguments,
                ])
                self.assertEqual(status, 1)
                self.assertIn(reason, diagnostic)
                self.assertFalse(self.report.exists())
            self.assertEqual(server.resets, 0)

    def test_pinned_oracle_rejects_a_regression_shared_by_both_runtimes(self):
        self.record()
        drifted_reference = [sys.executable, "-c", BASELINE.replace("2*index", "3*index")]

        def shared_drift(tick, result):
            if tick:
                result["records"][0]["state"]["positionM"]["x"] += tick
            return 200

        with worker(shared_drift) as (server, endpoint):
            new_capture = self.capture.with_name("new-capture.ndjson")
            mirror = [
                "mirror", str(self.scenario), str(new_capture), "--candidate-http", endpoint,
                "--reference-command", json.dumps(drifted_reference), "--reference-revision", "new",
            ]
            self.assertEqual(self.run_cli(mirror), (0, ""))
            replay = [
                "replay", str(self.capture), "--candidate-http", endpoint, "--scenario",
                str(self.scenario), "--reference-command", json.dumps(drifted_reference),
            ]
            status, diagnostic = self.run_cli(replay)
            self.assertEqual(status, 1)
            self.assertIn("reference replay tick 1", diagnostic)
            self.assertEqual(server.resets, 1)

    def test_fixture_requests_must_match_the_pinned_observation(self):
        self.record()
        raw = self.scenario.read_bytes()
        self.scenario.write_bytes(raw.replace(b'"gotoDirection":{"x":1}', b'"gotoDirection":{"y":1}'))
        with worker() as (server, endpoint):
            status, diagnostic = self.run_cli([
                "replay", str(self.capture), "--candidate-http", endpoint, "--scenario", str(self.scenario),
            ])
            self.assertEqual(status, 1)
            self.assertIn("request differs at step 1", diagnostic)
            self.assertEqual(server.resets, 0)

    def test_private_ball_omission_cannot_change_count(self):
        with self.assertRaisesRegex(ContractError, "reset park must be empty"):
            response({"tick": "0", "live_ball_count": "1", "outcomes": [], "records": []},
                     0, 0, "test")
