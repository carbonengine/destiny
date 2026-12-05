"""Issue and rotate real Carbon credentials in an explicitly disposable Kubernetes namespace."""

import base64
import json
import secrets
import subprocess
import sys
import time
from pathlib import Path


class Unsupported(Exception):
    pass


class Issuer:
    revision_label = "destiny.carbon/e2e-credential-revision"

    def __init__(self, path):
        settings = json.loads(Path(path).read_text())
        if settings.get("disposable") is not True or not settings.get("namespace"):
            raise ValueError("configure the disposable target namespace")
        self.kubectl = [*settings.get("kubectl", ["kubectl"]), "--namespace", settings["namespace"]]
        self.secret = settings.get("secret", "destiny-secrets")
        self.fleet = settings.get("fleet", "destiny-simulation")
        self.deployments = settings.get(
            "deployments", ["destiny-matchmaker", "destiny-replication"]
        )
        self.timeout = int(settings.get("timeout_seconds", 120))
        self.issued = {}
        self.initial_label = None
        self.last_revision = None

    def run(self, *args, data=None):
        proc = subprocess.run(
            [*self.kubectl, *args], input=data, capture_output=True, timeout=self.timeout
        )
        if proc.returncode:
            # kubectl can echo submitted Secret patches in diagnostics.
            raise RuntimeError(f"kubectl {args[0]} {args[1]} exited {proc.returncode}")
        return proc.stdout

    def change_secret(self, edit):
        template = (
            'go-template={{.metadata.resourceVersion}}{{"\\n"}}{{index .data "credentials.json"}}'
        )
        for _ in range(5):
            version, encoded = self.run("get", "secret", self.secret, "-o", template).splitlines()
            entries = json.loads(base64.b64decode(encoded, validate=True))
            updated = edit(entries)
            if updated == entries:
                return
            raw = base64.b64encode(json.dumps(updated).encode()).decode()
            patch = [
                {"op": "test", "path": "/metadata/resourceVersion", "value": version.decode()},
                {"op": "replace", "path": "/data/credentials.json", "value": raw},
            ]
            try:
                self.run(
                    "patch",
                    "secret",
                    self.secret,
                    "--type=json",
                    "--patch-file=/dev/stdin",
                    data=json.dumps(patch).encode(),
                )
                return
            except RuntimeError:
                time.sleep(0.2)
        raise RuntimeError("could not update the credential inventory at its observed version")

    def workers(self):
        raw = self.run("get", "gameservers", "-l", "agones.dev/fleet=" + self.fleet, "-o", "json")
        return json.loads(raw)["items"]

    def reload(self, revision):
        label = self.revision_label
        if self.last_revision is None:
            fleet = json.loads(self.run("get", "fleet", self.fleet, "-o", "json"))
            self.initial_label = (
                fleet["spec"]["template"].get("metadata", {}).get("labels", {}).get(label)
            )
        patch = {"spec": {"template": {"metadata": {"labels": {label: revision}}}}}
        self.run(
            "patch",
            "fleet",
            self.fleet,
            "--type=merge",
            "--patch-file=/dev/stdin",
            data=json.dumps(patch).encode(),
        )
        self.last_revision = revision
        for deployment in self.deployments:
            self.run("rollout", "restart", "deployment/" + deployment)
        for deployment in self.deployments:
            self.run("rollout", "status", "deployment/" + deployment, f"--timeout={self.timeout}s")
        deadline = time.monotonic() + self.timeout
        while time.monotonic() < deadline:
            ready = [
                w
                for w in self.workers()
                if w["status"].get("state") == "Ready" and "deletionTimestamp" not in w["metadata"]
            ]
            if ready and all(w["metadata"].get("labels", {}).get(label) == revision for w in ready):
                return
            time.sleep(0.5)
        raise RuntimeError("no allocatable worker loaded the updated credential inventory")

    def issue(self, system, capabilities):
        allowed = {"command", "watch_all"}
        if not capabilities or not set(capabilities) <= allowed:
            raise Unsupported("issuer supports command and watch_all capabilities")
        handle = secrets.token_hex(16)
        principal = "destiny-e2e-session-" + handle
        entry = {
            "principal": principal,
            "authorization": secrets.token_urlsafe(32),
            "application_instance_uuid": handle,
            "capabilities": sorted(set(capabilities)),
        }
        self.issued[handle] = (system, entry)
        self.change_secret(lambda rows: [*rows, entry])
        self.reload(secrets.token_hex(8))
        return self.reply(handle, entry)

    @staticmethod
    def reply(handle, entry):
        return {
            "id": handle,
            "metadata": {k: entry[k] for k in ("authorization", "application_instance_uuid")},
        }

    def change(self, system, handle, revoke=False):
        if handle not in self.issued or self.issued[handle][0] != system:
            raise ValueError("credential belongs to a different case or system")
        old = self.issued[handle][1]
        replacement = {**old, "authorization": secrets.token_urlsafe(32)}

        def edit(rows):
            matches = [r for r in rows if r["principal"] == old["principal"]]
            if matches != [old]:
                raise RuntimeError("issued principal changed outside its case")
            return [r for r in rows if r["principal"] != old["principal"]] + (
                [] if revoke else [replacement]
            )

        self.change_secret(edit)
        if revoke:
            del self.issued[handle]
        else:
            self.issued[handle] = (system, replacement)
        self.reload(self.initial_label if revoke and not self.issued else secrets.token_hex(8))
        return None if revoke else self.reply(handle, replacement)

    def perform(self, request):
        op = request["op"]
        if op == "issue_credential":
            return self.issue(request["system"], request["capabilities"])
        if op in {"rotate_credential", "revoke_credential"}:
            return self.change(
                request["system"], request["credential"], revoke=op == "revoke_credential"
            )
        raise Unsupported(f"unsupported fixture operation {op}")

    def close(self):
        for handle, (system, _) in list(self.issued.items()):
            self.change(system, handle, revoke=True)


def main():
    issuer = Issuer(sys.argv[1])
    try:
        for line in sys.stdin.buffer:
            try:
                reply = {"result": issuer.perform(json.loads(line))}
            except Unsupported as exc:
                reply = {"error": {"code": "UNSUPPORTED_CAPABILITY", "message": str(exc)}}
            except Exception as exc:
                reply = {"error": {"code": "CREDENTIAL_CONTROL_FAILED", "message": str(exc)}}
            print(json.dumps(reply), flush=True)
    finally:
        issuer.close()


if __name__ == "__main__":
    main()
