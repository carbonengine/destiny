"""Prepare a private client profile and run one public test inside the CI network."""

import json
import os
import runpy
import sys
from pathlib import Path


if __name__ == "__main__":
    os.umask(0o077)
    repo = Path(__file__).resolve().parents[2]
    profile = Path("/tmp/acceptance-profile.json")
    credentials = json.loads(Path("/var/run/destiny-test/credentials.json").read_bytes())
    identities = {
        row["principal"]: {key: row[key] for key in ("authorization", "application_instance_uuid") if key in row}
        for row in credentials
    }
    if "application_instance_uuid" in identities["gameplay"]:
        identities["bound_gameplay"] = identities["gameplay"]
    profile.write_text(json.dumps({"serving": {
        "binding": "http-protojson",
        "matchmaker": {"http-protojson": "http://destiny-matchmaker:8080", "grpc": "destiny-matchmaker:50051"},
        "identities": identities,
        "timeout_seconds": 20,
    }}))
    script = repo / "tests/e2e/run.py"
    sys.path.insert(0, str(script.parent))
    sys.argv = [str(script), "--profile", str(profile), *sys.argv[1:]]
    runpy.run_path(str(script), run_name="__main__")
