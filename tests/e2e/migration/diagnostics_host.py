"""Read real telemetry exports and exercise a dedicated shadow role from outside the game."""

import json
import os
import sys
import threading
import time
import urllib.request
import uuid
from pathlib import Path
from urllib.parse import quote


class Missing(Exception):
    pass


class Lab:
    def __init__(self, cfg):
        self.cfg = cfg
        self.stop = None
        self.worker = None
        self.worker_error = None
        self.lease = None

    def source(self, name):
        if name not in self.cfg:
            raise Missing(f"configure the target's {name} instrumentation")
        return self.cfg[name]

    def resource(self, name, **subs):
        location = self.source(name)
        for key, value in subs.items():
            location = location.replace("{" + key + "}", quote(str(value), safe=""))
        if location.startswith(("http://", "https://")):
            with urllib.request.urlopen(location, timeout=5) as response:
                return response.read()
        return Path(location).read_bytes()

    def events(self):
        raw = self.resource("events_ndjson")
        return list(map(json.loads, raw.splitlines()))

    def controller(self, request):
        url = self.source("control_url")
        headers = {"Content-Type": "application/json"}
        if variable := self.cfg.get("control_token_env"):
            headers["Authorization"] = "Bearer " + os.environ[variable]
        req = urllib.request.Request(url, data=json.dumps(request).encode(), headers=headers)
        with urllib.request.urlopen(req, timeout=30) as reply:
            return json.load(reply)

    def shadow_work(self, stop, seconds, url):
        try:
            reset = {"op": "reset", "solar_system_id": "72400013", "tick_interval_ms": 1000}
            tick = {"op": "tick", "commands": []}
            end = time.monotonic() + seconds
            payload = reset
            while not stop.is_set() and time.monotonic() < end:
                req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                             headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=5) as reply:
                    if "tick" not in json.load(reply):
                        raise RuntimeError("shadow endpoint did not return a committed tick")
                payload = tick
        except Exception as error:
            self.worker_error = str(error)

    def cleanup(self):
        if self.stop:
            self.stop.set()
            self.worker.join(timeout=6)
            self.stop = None

    def perform(self, request):
        op = request["op"]
        if op in self.cfg.get("controller_operations", []):
            return self.controller(request)
        if op == "cursor":
            return {"result": max((row["sequence"] for row in self.events()), default=0)}
        if op == "export":
            since = request["since"]
            deadline = time.monotonic() + self.cfg.get("export_wait_seconds", 5)
            while True:
                all_rows = self.events()
                selected = [r for r in all_rows if r["sequence"] > since and r["stream"] == request["stream"]]
                marker = request.get("request_id")
                if (selected and (not marker or any(r.get("request_id") == marker for r in selected))
                        or time.monotonic() >= deadline):
                    return {"result": {"through": max((r["sequence"] for r in all_rows), default=0), "rows": selected}}
                time.sleep(0.1)
        if op == "usage":
            return {"result": json.loads(self.resource("usage_json", scope=request["scope"]))}
        if op == "signals":
            authority = request["authority"]
            return {"result": json.loads(self.resource("signals_json", match=authority["matchId"], epoch=authority["epoch"]))}
        if op == "set_control" and request["target"] == "shadow_cpu_work" and "shadow_test_url" in self.cfg:
            seconds = request["duration_seconds"]
            if not 0 < seconds <= 10:
                raise ValueError("the isolated CPU workload lasts at most ten seconds")
            self.cleanup()
            self.stop = threading.Event()
            self.lease = uuid.uuid4().hex
            self.worker_error = None
            self.worker = threading.Thread(target=self.shadow_work,
                                           args=(self.stop, seconds, self.cfg["shadow_test_url"]), daemon=True)
            self.worker.start()
            return {"result": self.lease}
        if op == "resources" and request["lease"] == self.lease:
            if self.worker_error:
                raise RuntimeError(self.worker_error)
            cgroup = Path(self.source("shadow_cgroup"))
            quota, period = (cgroup / "cpu.max").read_text().split()
            counters = dict(row.split() for row in (cgroup / "cpu.stat").read_text().splitlines())
            reserved = json.loads(self.resource("live_reservation_json"))
            return {"result": {"cpu_quota": 0 if quota == "max" else int(quota) / int(period),
                               "live_reserved_cpu": reserved["cpu_cores"],
                               "shadow_cpu_ns": int(counters["usage_usec"]) * 1000,
                               "throttled_periods": int(counters.get("nr_throttled", 0))}}
        if op == "restore" and request["lease"] == self.lease:
            self.cleanup()
            if self.worker_error:
                raise RuntimeError(self.worker_error)
            return {"result": None}
        return self.controller(request)


if __name__ == "__main__":
    lab = Lab(json.loads(Path(sys.argv[1]).read_text()))
    try:
        for row in sys.stdin:
            try:
                output = lab.perform(json.loads(row))
            except Exception as error:
                output = {"error": {"code": "INSTRUMENT_UNAVAILABLE" if isinstance(error, Missing)
                                    else type(error).__name__, "message": str(error)}}
            print(json.dumps(output), flush=True)
    finally:
        lab.cleanup()
