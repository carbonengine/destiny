"""Deliberately corrupt one native frame before Summer commits it."""

import json
import os
import subprocess
import sys


def main():
    protocol = os.fdopen(os.dup(sys.stdout.fileno()), "wb")
    os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
    engine = os.environ.get(
        "DESTINY_SHADOW_REAL_NATIVE", "/opt/destiny-native/bin/destiny-native",
    )
    with protocol, subprocess.Popen(
        [engine], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as native:
        for request in sys.stdin.buffer:
            native.stdin.write(request)
            native.stdin.flush()
            frame = json.loads(native.stdout.readline())
            if frame["tick"] == "2":
                point = frame["records"][0]["state"]["positionM"]
                point["x"] = point.get("x", 0) + 10
            protocol.write(json.dumps(frame, separators=(",", ":"), allow_nan=False).encode() + b"\n")
            protocol.flush()
        native.stdin.close()
        return native.wait()


if __name__ == "__main__":
    raise SystemExit(main())
