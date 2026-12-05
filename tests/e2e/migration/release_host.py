"""Observe an isolated GitHub Actions release, OCI registry and Kubernetes canary."""

import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
import zipfile
from pathlib import Path
from urllib.parse import quote, urlsplit


class Missing(Exception):
    pass


class Remote(Exception):
    def __init__(self, detail):
        self.detail = detail


STEP_NAMES = {
    "Validate promotion inputs": "inputs",
    "Replay both runtimes against the pinned monolith observations": "fixture_compare",
    "Reject a known divergence committed through Summer": "negative_control",
    "Exercise all Destiny roles on an ephemeral Agones cluster": "cluster_session",
    "Gate canary on the approved live capture": "live_compare",
    "Verify and publish the compared image": "publish",
    "Roll out canary by verified digest": "apply",
}


class Environment:
    def __init__(self, settings, scratch):
        self.cfg = settings
        self.scratch = scratch
        self.repo = settings["github_repository"]
        if not settings.get("disposable") or not re.fullmatch(r"[\w.-]+/[\w.-]+", self.repo):
            raise ValueError("specify the disposable GitHub repository under test")
        self.image = settings.get("image_repository", "ghcr.io/" + self.repo.lower() + "/destiny-services")

    def invoke(self, argv, *, data=None, out=None, timeout=180):
        try:
            proc = subprocess.run(argv, input=data, stdout=subprocess.PIPE if out is None else out,
                                  stderr=subprocess.PIPE, timeout=timeout)
        except FileNotFoundError as e:
            raise Missing(f"install {argv[0]} for the selected release backend") from e
        if proc.returncode:
            raise RuntimeError(f"{argv[0]} exited with status {proc.returncode}: "
                               + proc.stderr.decode(errors="replace")[-800:])
        return proc.stdout

    def gh(self, *args, **kwargs):
        return self.invoke(["gh", *map(str, args)], **kwargs)

    def rest(self, suffix):
        return json.loads(self.gh("api", "repos/" + self.repo + "/" + suffix))

    def controller(self, request):
        if "runner_control_url" not in self.cfg:
            raise Missing(f"{request['op']} requires the disposable release runner's control endpoint")
        headers = {"Content-Type": "application/json"}
        if variable := self.cfg.get("runner_token_env"):
            headers["Authorization"] = "Bearer " + os.environ[variable]
        req = urllib.request.Request(self.cfg["runner_control_url"], data=json.dumps(request).encode(), headers=headers)
        with urllib.request.urlopen(req, timeout=self.cfg.get("control_timeout_seconds", 120)) as reply:
            response = json.load(reply)
        if "error" in response:
            raise Remote(response["error"])
        return response["result"]

    def artifact(self, run, bundle, name):
        if not str(run).isdigit() or "/" in name or name in {".", ".."}:
            raise ValueError("invalid run or artifact member")
        listed = self.rest(f"actions/runs/{run}/artifacts?name={quote(bundle)}&per_page=100")
        items = [e for e in listed["artifacts"] if e["name"] == bundle and not e["expired"]]
        if not items:
            return None
        if len(items) != 1:
            raise ValueError("ambiguous artifacts for this run")
        artifact_id = items[0]["id"]
        path = self.scratch / f"artifact-{artifact_id}.zip"
        if not path.exists():
            tmp = path.with_suffix(".part")
            with tmp.open("wb") as stream:
                self.gh("api", f"repos/{self.repo}/actions/artifacts/{artifact_id}/zip", out=stream, timeout=1200)
            os.replace(tmp, path)
        with zipfile.ZipFile(path) as archive:
            members = [member for member in archive.infolist() if Path(member.filename).name == name]
            if not members:
                return None
            if len(members) != 1 or members[0].file_size > 23 * 1024**2:
                raise ValueError("ambiguous or oversized artifact member")
            return base64.b64encode(archive.read(members[0])).decode()

    def view(self, run):
        if not str(run).isdigit():
            raise ValueError("invalid workflow run ID")
        return json.loads(self.gh("run", "view", run, "--repo", self.repo, "--json",
                                  "jobs,conclusion,status,headSha,databaseId"))

    def kubectl(self, *args):
        prefix = ["kubectl", "--context", self.cfg["kube_context"], "--namespace", self.cfg["namespace"]]
        return json.loads(self.invoke([*prefix, *args, "-o", "json"]))

    def images(self, placement):
        rows = self.kubectl("get", "pods", "-l", "app.kubernetes.io/name=destiny")["items"]
        roles = {role: set() for role in ("matchmaker", "replication", "simulation")}
        host = urlsplit("//" + placement["simulationTarget"].removeprefix("http://")).hostname if placement else None
        for pod in rows:
            meta, status = pod["metadata"], pod["status"]
            role = meta["labels"].get("app.kubernetes.io/component")
            if role not in roles or meta.get("deletionTimestamp"):
                continue
            if role == "simulation" and host and status.get("podIP") != host:
                continue
            for entry in status.get("containerStatuses", []):
                if entry["name"] == role and entry.get("ready"):
                    image = entry.get("imageID", "")
                    # A CRI that exposes only its local configuration ID needs a registry mapping.
                    if "@" not in image:
                        raise Missing("runtime returned a local image ID; supply running_images via the CRI-aware controller")
                    roles[role].add(image.rsplit("@", 1)[1])
        return {key: sorted(values) for key, values in roles.items()}

    def perform(self, req):
        op = req["op"]
        run = str(req.get("attempt", ""))
        if op in self.cfg.get("controller_operations", []):
            return self.controller(req)
        if op == "inventory":
            return self.cfg["fixtures"]
        if op == "capture":
            return self.artifact(req["source"], "destiny-live-capture-v1", "live.ndjson")
        if op == "revision_file":
            path = quote(req["name"], safe="/")
            return self.rest("contents/" + path + "?ref=" + quote(req["revision"], safe=""))["content"].replace("\n", "")
        if op == "dispatch":
            if req["pause_before"] or req["actor"] != "maintainer":
                return self.controller(req)
            details = self.gh("workflow", "run", self.cfg.get("workflow", "destiny-shadow.yml"),
                              "--repo", self.repo, "--ref", req["revision"], "--json",
                              data=json.dumps(req["inputs"]).encode())
            match = re.search(rb"/actions/runs/([0-9]+)", details)
            if not match:
                raise RuntimeError("workflow dispatch returned no attempt URL; use a CLI supporting run details")
            return match.group(1).decode()
        if op == "await_run":
            end = time.monotonic() + self.cfg.get("run_timeout_seconds", 7200)
            while time.monotonic() < end:
                result = self.view(run)
                if result["status"] == "completed":
                    names = {**STEP_NAMES, **self.cfg.get("step_names", {})}
                    stages = {names[step["name"]]: step["conclusion"] for job in result["jobs"]
                              for step in job.get("steps", []) if step["name"] in names}
                    stages["promote"] = next((job["conclusion"] for job in result["jobs"]
                                              if job["name"] == "canary"), "skipped")
                    return {"attempt": str(result["databaseId"]), "steps": stages,
                            "conclusion": result["conclusion"]}
                time.sleep(3)
            raise TimeoutError("release workflow did not complete")
        if op == "cancel":
            self.gh("run", "cancel", run, "--repo", self.repo)
            return None
        if op == "artifact":
            name = req["name"]
            bundle = ("destiny-compared-candidate-v1" if name in {"promotion-v1.json", "candidate.tar.gz"}
                      else "destiny-shadow-fixture-v1")
            return self.artifact(run, bundle, name)
        if op == "running_images":
            return self.images(req.get("placement"))
        if op == "published_reference":
            return self.image + ":" + self.view(run)["headSha"]
        if op == "registry_manifest":
            reference = req["reference"]
            if not reference.startswith((self.image + ":", self.image + "@")):
                raise ValueError("registry reference outside fixture repository")
            return base64.b64encode(self.invoke(["skopeo", "inspect", "--raw", "docker://" + reference])).decode()
        if op == "deployments":
            # Environment deployment status records link back to the exact Actions run.
            env = quote(self.cfg.get("environment", "destiny-canary"), safe="")
            deployments = self.rest("deployments?environment=" + env + "&per_page=100")
            events = []
            for obj in deployments:
                for event in self.rest(f"deployments/{obj['id']}/statuses?per_page=100"):
                    url = event.get("log_url", "")
                    if re.search(r"/actions/runs/" + re.escape(run) + r"(?:/|$)", url):
                        events.append({"state": "active" if event["state"] == "success" else event["state"],
                                       "id": event["id"], "url": url})
            return events
        if op == "operator_evidence":
            return self.gh("run", "view", run, "--repo", self.repo, "--log").decode().splitlines()
        return self.controller(req)


if __name__ == "__main__":
    cfg = json.loads(Path(sys.argv[1]).read_text())
    bridge = Environment(cfg, Path(sys.argv[2]))
    for row in sys.stdin:
        try:
            result = {"result": bridge.perform(json.loads(row))}
        except Remote as exc:
            result = {"error": exc.detail}
        except Exception as exc:
            result = {"error": {"code": "INSTRUMENT_UNAVAILABLE" if isinstance(exc, Missing) else type(exc).__name__,
                                "message": str(exc)}}
        print(json.dumps(result), flush=True)
