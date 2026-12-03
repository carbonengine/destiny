"""Disposable deployment instrumentation through namespaced Kubernetes resources."""

import json
import subprocess
import time
import uuid
from urllib.parse import urlsplit

from runtime import Unavailable
from .client import HTTP, endpoint


class Kubernetes:
    def __init__(self, serving, cfg):
        self.s = serving
        self.namespace = cfg["namespace"]
        argv = cfg.get("argv", ["kubectl"])
        if not self.namespace or not isinstance(argv, list) or not argv:
            raise ValueError("serving.kubernetes needs a namespace and command argv")
        self.prefix = [*argv, "--namespace", self.namespace]
        self.fleet = cfg.get("fleet", "destiny-simulation")
        self.replication = cfg.get("replication_deployment", "destiny-replication")
        self.allow_fleet_settings = cfg.get("allow_fleet_settings", False)
        self.autoscaler = cfg.get("autoscaler", self.fleet)
        self.settle_timeout = float(cfg.get("ready_timeout_seconds", 90))
        self.leases = {}

    def workers(self):
        return json.loads(
            self.run("get", "gameservers", "-l", "agones.dev/fleet=" + self.fleet, "-o", "json")
        )["items"]

    def wait_ready(self, n, seconds):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            ready = sum(gs["status"].get("state") == "Ready" for gs in self.workers())
            if ready >= n:
                return
            time.sleep(0.5)
        raise Unavailable(f"isolated fleet did not replenish {n} Ready workers before case setup")

    def run(self, *args, body=None):
        try:
            result = subprocess.run(
                [*self.prefix, *args],
                input=body,
                text=True,
                capture_output=True,
                timeout=self.s.timeout,
                check=True,
            )
        except FileNotFoundError as e:
            raise Unavailable("the configured Kubernetes command is unavailable") from e
        return result.stdout

    def get(self, kind, name, *args):
        return json.loads(self.run("get", kind, name, *args, "-o", "json"))

    def worker(self, authority):
        p = self.s.placements.get(authority["matchId"])
        if not p or p["authority"] != authority or authority["solarSystemId"] != self.s.system:
            raise ValueError("worker fault requires the current authority of this case's owned match")
        host = urlsplit(endpoint(p, "simulation", HTTP)).hostname
        items = json.loads(self.run("get", "pods", "--field-selector", "status.podIP=" + host, "-o", "json"))[
            "items"
        ]
        assert len(items) == 1, (host, len(items))
        name = items[0]["metadata"]["name"]
        gs = self.get("gameserver", name)
        labels = gs["metadata"]["labels"]
        assert labels["agones.dev/fleet"] == self.fleet
        assert gs["status"]["state"] == "Allocated"
        owners = items[0]["metadata"].get("ownerReferences", [])
        assert any(
            owner.get("kind") == "GameServer" and owner.get("uid") == gs["metadata"]["uid"]
            for owner in owners
        )
        return name

    def buffer(self, value):
        patch = [{"op": "replace", "path": "/spec/policy/buffer", "value": value}]
        self.run("patch", "fleetautoscaler", self.autoscaler, "--type=json", "-p", json.dumps(patch))

    def capacity(self, n):
        if not self.allow_fleet_settings:
            raise Unavailable(
                "matching capacity needs an exclusive Fleet with kubernetes.allow_fleet_settings"
            )
        policy = self.get("fleetautoscaler", self.autoscaler)["spec"]["policy"]
        if policy.get("type") != "Buffer":
            raise Unavailable("fixed capacity fixture requires an Agones Buffer FleetAutoscaler")
        initial = self.workers()
        reserve = None
        allocated = sum(gs["status"].get("state") == "Allocated" for gs in initial)
        if allocated + n == 0:
            reserve = self.s.place("reserve-" + uuid.uuid4().hex)
            allocated = 1
        fixed = allocated + n
        self.leases["capacity"] = {
            "buffer": policy["buffer"],
            "reserve": reserve,
            "ready": sum(gs["status"].get("state") == "Ready" for gs in initial),
        }
        self.buffer({**policy["buffer"], "bufferSize": 1, "minReplicas": fixed, "maxReplicas": fixed})
        self.run("scale", "fleet/" + self.fleet, "--replicas=" + str(fixed))
        deadline = time.monotonic() + self.settle_timeout
        while time.monotonic() < deadline:
            states = [gs["status"].get("state") for gs in self.workers()]
            if len(states) == fixed and states.count("Ready") == n and states.count("Allocated") == allocated:
                return "capacity"
            time.sleep(0.5)
        raise TimeoutError(f"the test Fleet did not settle with exactly {n} Ready workers")

    def call(self, op, args):
        if op == "configure" and set(args["settings"]) == {"available_workers"}:
            return self.capacity(int(args["settings"]["available_workers"]))
        if op == "arm_owner_fault" and args.get("phase") == "now" and args.get("fault") == "terminate":
            worker = self.worker(args["authority"])
            self.run("delete", "gameserver", worker, "--wait=false")
            return worker
        if op == "sample_memory":
            # Read operating-system measurements inside only the named simulation containers.
            rss = 0
            for authority in args["authorities"]:
                worker = self.worker(authority)
                printed = self.run(
                    "exec",
                    worker,
                    "-c",
                    "simulation",
                    "--",
                    "sh",
                    "-c",
                    "awk '/^VmRSS:/ { k += $2 } END { print k }' /proc/[0-9]*/status",
                )
                rss += int(printed.strip()) * 1024
            return {"resident_bytes": rss}
        if op == "configure" and args["settings"] == {"replication_reachable": False}:
            previous = self.get("deployment", self.replication)["spec"]["replicas"]
            token = "replication"
            self.leases[token] = previous
            self.run("scale", "deployment/" + self.replication, "--replicas=0")
            deadline = time.monotonic() + self.s.timeout
            while time.monotonic() < deadline:
                status = self.get("deployment", self.replication)["status"]
                if not status.get("replicas", 0):
                    return token
                time.sleep(0.15)
            raise TimeoutError("replication pods did not finish shutting down")
        if op == "restore" and args["lease"] in self.leases:
            token = args["lease"]
            if token == "capacity":
                previous = self.leases[token]
                self.buffer(previous["buffer"])
                if previous["reserve"] is not None:
                    self.s.retire(previous["reserve"])
                self.leases.pop(token)
                if previous["ready"]:
                    self.wait_ready(1, self.settle_timeout)
                return None
            self.run("scale", "deployment/" + self.replication, "--replicas=" + str(self.leases[token]))
            self.run(
                "rollout",
                "status",
                "deployment/" + self.replication,
                "--timeout=" + str(int(self.s.timeout)) + "s",
            )
            self.leases.pop(token)
            return None
        raise Unavailable(f"serving fixture needs the deployment capability {op!r}")

    def close(self):
        for token in list(self.leases):
            self.call("restore", {"lease": token})
