"""Independent fixtures and transport observations for public shadow commands."""

import base64
import contextlib
import hashlib
import json
import subprocess
import sys
import threading
import uuid
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ORACLE_HASHES = {
    "ordered": "92e945d972e90635e101282682480ba6f1116b7304451205eb8b872e875ec36a",
    "collision": "657a180b379953a5cd7d5c7ca6d82c4360bbcd5c3dd0828496a9a7972fcf80cf",
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def line(value):
    return (json.dumps(value, separators=(",", ":"), ensure_ascii=False, allow_nan=False) + "\n").encode()


def pinned(name="ordered"):
    path = ROOT / "shadow" / "oracle" / "v1" / f"{name}.ndjson"
    assert digest(path.read_bytes()) == ORACLE_HASHES[name], f"unpinned {name} oracle"
    return path


def frames(path):
    header, *steps, seal = map(json.loads, path.read_bytes().splitlines())
    return header, steps


def write_capture(path, header, steps):
    body = b"".join(map(line, [header, *steps]))
    path.write_bytes(body + line({"type": "seal", "steps": len(steps), "sha256": digest(body)}))
    return path


def check_seal(raw, source):
    lines = raw.splitlines(keepends=True)
    assert all(part.endswith(b"\n") for part in lines)
    header, *steps, seal = map(json.loads, lines)
    assert (header["format"], header["version"], header["kind"], header["source"]) == (
        "destiny-shadow", 1, "capture", source)
    assert seal == {"type": "seal", "steps": len(steps), "sha256": digest(b"".join(lines[:-1]))}
    for i, step in enumerate(steps):
        assert step["type"] == "step" and step["sequence"] == i
        assert step["response"]["tick"] == str(i)
        assert step["request"]["op"] == ("reset" if i == 0 else "tick")
    return steps


def command(serial, **payload):
    return {
        "authority": {"solarSystemId": "42", "matchId": "shadow", "epoch": "1"},
        "commandId": base64.b64encode(serial.to_bytes(16, "big")).decode(),
        **payload,
    }


BALL = {"ballId": "9007199254740993", "generation": "1"}
RESET = {"op": "reset", "solar_system_id": "42", "tick_interval_ms": 1000}


def straight(ticks=4):
    """Analytic constant-speed fixture. Positions are specified at the end of each second."""
    header = {"format": "destiny-shadow", "version": 1, "kind": "capture", "name": "straight",
              "source": "fixture", "reference_revision": "constant-speed-example-v1"}
    spawn = command(1, spawn={"objectId": BALL["ballId"], "affinityKey": "migration",
                              "positionM": {"x": 1}, "velocityMps": {"x": 2}})
    steer = command(2, control={"subject": BALL, "gotoDirection": {"x": 1}})
    steps = []
    for i in range(ticks + 1):
        cmds = [spawn, steer] if i == 1 else []
        record = {"state": {"ball": BALL.copy(), "positionM": {"x": 1 + 2 * i},
                            "velocityMps": {"x": 2}, "mode": "BALL_MODE_GOTO"}}
        steps.append({"type": "step", "sequence": i, "request": {"op": "tick", "commands": cmds}
                      if i else deepcopy(RESET),
                      "response": {"tick": str(i), "outcomes": [{"ball": BALL.copy()} for _ in cmds],
                                   "live_ball_count": str(int(i > 0)), "records": [record] if i else []}})
    return header, steps


def cli(ctx, *args, timeout=None):
    argv = ctx.config.get("shadow_cli", [sys.executable, "-m", "shadow"])
    assert isinstance(argv, list) and argv and all(isinstance(arg, str) for arg in argv)
    return subprocess.run([*argv, *map(str, args)], cwd=ROOT, capture_output=True,
                          timeout=timeout or ctx.config.get("shadow_cli_timeout_s", 120))


def require_success(proc):
    assert proc.returncode == 0, proc.stderr.decode(errors="replace")[-2000:]
    return json.loads(proc.stdout)


def peer(ctx, steps, behavior="normal"):
    prefix = uuid.uuid4().hex
    script, journal = ctx.tmp / (prefix + ".json"), ctx.tmp / (prefix + ".log")
    script.write_bytes(line([[s["request"], s["response"]] for s in steps]))
    return [sys.executable, str(HERE / "peer.py"), str(script), str(journal), behavior], journal


def journal_rows(journal):
    return list(map(json.loads, journal.read_bytes().splitlines())) if journal.exists() else []


def compare(ctx, capture, steps, *, fail_at=None, behavior="normal", args=(), terms=()):
    """Observe actual input delivery and the new report artifact for exactly one replay."""
    argv, journal = peer(ctx, steps, behavior)
    report = ctx.tmp / (uuid.uuid4().hex + "-report.json")
    proc = cli(ctx, "replay", capture, "--candidate-command", json.dumps(argv), "--repeat", "1",
               "--report", report, *args)
    sent = journal_rows(journal)
    requests = [s["request"] for s in steps]
    if fail_at is None:
        result = require_success(proc)
        assert sent == requests
        assert result == json.loads(report.read_bytes())
        assert result["runs"] == 1 and result["capture_sha256"] == digest(capture.read_bytes())
    else:
        assert proc.returncode != 0, "CLI returned success for a defective candidate or artifact"
        assert not report.exists(), "failed attempt published a success artifact"
        if fail_at == -1:
            assert not sent, "candidate received commands before the capture had been validated"
        else:
            assert sent == requests[:len(sent)] and fail_at < len(sent) <= len(requests), (
                f"candidate received {len(sent)} requests, defective step was {fail_at}")
        diagnostic = proc.stderr.decode(errors="replace")
        for term in terms:
            assert str(term).lower() in diagnostic.lower(), (term, diagnostic[:1200])
    return proc


@contextlib.contextmanager
def endpoint(steps, respond=None):
    """HTTP peer records every raw delivery; optional function changes reply/status/length."""
    exchanges = []
    errors = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            try:
                raw = self.rfile.read(int(self.headers["Content-Length"]))
                request = json.loads(raw)
                i = len(exchanges) % len(steps)
                run = len(exchanges) // len(steps) + 1
                exchanges.append(request)
                assert self.path == "/shadow/v1/step" and request == steps[i]["request"]
                assert self.headers.get_content_type() == "application/json"
                result = deepcopy(steps[i]["response"])
                status, extra_bytes = respond(run, i, result) if respond else (200, 0)
                data = line(result)
                if extra_bytes < 0:
                    transmitted, declared = data[:extra_bytes], len(data)
                else:
                    # The complete entity ends with JSON whitespace. Dropping that suffix leaves
                    # decodable JSON but still cuts the HTTP message short of its Content-Length.
                    complete = data + b" " * extra_bytes
                    transmitted, declared = data, len(complete)
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(declared))
                self.end_headers()
                self.wfile.write(transmitted)
            except BaseException as e:
                errors.append(e)
                raise

        def log_message(self, *_):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = threading.Thread(target=lambda: server.serve_forever(poll_interval=0.01), daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/shadow/v1/step", exchanges
        finally:
            server.shutdown()
            thread.join()
            assert not errors, repr(errors)


def verified_fixture(ctx, header, steps):
    path = write_capture(ctx.tmp / (uuid.uuid4().hex + ".ndjson"), header, steps)
    compare(ctx, path, steps)
    return path
