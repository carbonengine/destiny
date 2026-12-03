"""Disposable local Linux controls. The writer and the ticker communicate only with real files."""

import base64
import json
import os
import shlex
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


class MissingInstrument(Exception):
    pass


class Lab:
    def __init__(self, root):
        self.root = root
        self.mountpoint = root / "captures"
        self.controls = root / "volume-control"
        self.backing = root / "volume-backing"
        self.fs = self.candidate = None

    def mount(self):
        if self.fs:
            return
        for folder in (self.mountpoint, self.controls, self.backing):
            folder.mkdir(exist_ok=True)
        exe = os.environ.get("DESTINY_E2E_VOLUME_BIN")
        if exe is None:
            exe = self.root / "capture-volume"
            try:
                flags = subprocess.check_output(["pkg-config", "--cflags", "--libs", "fuse3"], text=True)
                subprocess.run(["cc", "-O2", str(Path(__file__).with_name("capture_volume.c")),
                                *shlex.split(flags), "-o", str(exe)], check=True)
            except (OSError, subprocess.SubprocessError) as error:
                raise MissingInstrument("install a C compiler, pkg-config and libfuse3 development headers") from error
        self.fs = subprocess.Popen([exe, self.backing, self.controls, self.mountpoint])
        deadline = time.monotonic() + 5
        while not os.path.ismount(self.mountpoint):
            if self.fs.poll() is not None or time.monotonic() > deadline:
                raise MissingInstrument("the test host could not mount its private FUSE3 filesystem")
            time.sleep(0.02)

    def probe(self):
        url = os.environ.get("DESTINY_E2E_CANDIDATE_HEALTH_URL")
        if not url:
            raise MissingInstrument("set DESTINY_E2E_CANDIDATE_HEALTH_URL to the isolated candidate's ready endpoint")
        try:
            with urllib.request.urlopen(url, timeout=1) as response:
                return {"reachable": 200 <= response.status < 300}
        except OSError:
            return {"reachable": False}

    def start_candidate(self):
        argv = os.environ.get("DESTINY_E2E_CANDIDATE_ARGV")
        if not argv:
            raise MissingInstrument("set DESTINY_E2E_CANDIDATE_ARGV to an isolated candidate service argv")
        self.candidate = subprocess.Popen(json.loads(argv), stdout=sys.stderr, start_new_session=True)
        deadline = time.monotonic() + 15
        while not self.probe()["reachable"]:
            if self.candidate.poll() is not None or time.monotonic() > deadline:
                raise RuntimeError("test-owned candidate did not start")
            time.sleep(0.1)

    def stop_candidate(self):
        if self.candidate and self.candidate.poll() is None:
            os.killpg(self.candidate.pid, signal.SIGTERM)
            try:
                self.candidate.wait(timeout=2)
            except subprocess.TimeoutExpired:
                os.killpg(self.candidate.pid, signal.SIGKILL)
                self.candidate.wait()

    def perform(self, cmd):
        op = cmd["op"]
        key = cmd.get("output", "one")
        if not key.isalnum():
            raise ValueError("invalid output directory")
        rule = self.controls / (key + ".arm")
        if op == "mount":
            self.mount()
        elif op == "arm":
            phase, action = cmd["operation"], cmd["action"]
            if phase not in {"create", "write", "fsync"} or action not in {"block", "EIO", "ENOSPC"}:
                raise ValueError("unknown volume control")
            rule.write_text(f"{phase} {action}\n")
        elif op == "release":
            rule.unlink(missing_ok=True)
        elif op == "events":
            path = self.controls / (key + ".events")
            rows = path.read_text().splitlines() if path.exists() else []
            return [{"operation": phase, "action": action} for phase, action in map(str.split, rows)]
        elif op == "stop_capture_host":
            pid = int((self.root / "live-host.pid").read_text())
            command = Path(f"/proc/{pid}/cmdline").read_bytes()
            if b"live_host.py" not in command or os.fsencode(self.root) not in command:
                raise ValueError("PID does not identify this test's live host")
            os.kill(pid, signal.SIGKILL)
        elif op == "artifact":
            path = self.backing / key / "live.ndjson"
            return base64.b64encode(path.read_bytes()).decode() if path.is_file() else None
        elif op == "candidate_probe":
            if self.candidate is None:
                self.start_candidate()
            return self.probe()
        elif op == "candidate_disconnect":
            self.stop_candidate()
        elif op == "candidate_reconnect":
            self.start_candidate()
        else:
            raise ValueError(f"unknown lab operation {op}")
        return None

    def close(self):
        self.stop_candidate()
        for rule in self.controls.glob("*.arm"):
            rule.unlink(missing_ok=True)
        if self.fs:
            if os.path.ismount(self.mountpoint):
                subprocess.run(["fusermount3", "-u", str(self.mountpoint)], check=True)
            if self.fs.poll() is None:
                self.fs.terminate()
                self.fs.wait(timeout=3)


if __name__ == "__main__":
    lab = Lab(Path(sys.argv[1]).resolve())
    try:
        for record in sys.stdin:
            try:
                result = {"result": lab.perform(json.loads(record))}
            except Exception as error:
                result = {"error": {"code": "INSTRUMENT_UNAVAILABLE" if isinstance(error, MissingInstrument)
                                    else type(error).__name__, "message": str(error)}}
            print(json.dumps(result), flush=True)
    finally:
        lab.close()
