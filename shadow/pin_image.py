"""Pin the three Destiny role workloads in a rendered canary overlay."""

import re
import sys
from pathlib import Path


def pin(path, digest):
    if not re.fullmatch(r"ghcr\.io/[a-z0-9._/-]+@sha256:[a-f0-9]{64}", digest):
        raise ValueError("expected an immutable GHCR image reference")
    manifest = path.read_text(encoding="utf-8")
    placeholder = r"^([ \t]*image: )destiny-services(?::local)?[ \t]*$"
    revision, count = re.subn(placeholder, lambda match: match[1] + digest, manifest, flags=re.M)
    if count != 3:
        raise ValueError(f"expected three Destiny role workload images, found {count}")
    path.write_text(revision, encoding="utf-8")


if __name__ == "__main__":
    pin(Path(sys.argv[1]), sys.argv[2])
