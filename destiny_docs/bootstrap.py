"""Install the checksum-pinned official Linux Doxygen binary into build cache."""
import hashlib
import os
from pathlib import Path
import platform
import tarfile
import urllib.request

from .inventory import ROOT

VERSION = "1.18.0"
ARCHIVE_SHA256 = "14fa81bdc34171edb5f1f02b1d60e74802f0439b77fa44e592565d517d72df90"
URL = f"https://github.com/doxygen/doxygen/releases/download/Release_1_18_0/doxygen-{VERSION}.linux.bin.tar.gz"


def bootstrap():
    if platform.system() != "Linux" or platform.machine() not in {"x86_64", "AMD64"}:
        raise SystemExit("Bootstrap supports Linux x86_64. Install official Doxygen 1.18.0 and pass --doxygen to build/check on other hosts.")
    tools = ROOT / "build/destiny-docs/tools"
    tools.mkdir(parents=True, exist_ok=True)
    archive = tools / f"doxygen-{VERSION}.linux.bin.tar.gz"
    if not archive.exists():
        request = urllib.request.Request(URL, headers={"User-Agent": "destiny-docs/1.0"})
        with urllib.request.urlopen(request, timeout=120) as response:
            content = response.read()
        if hashlib.sha256(content).hexdigest() != ARCHIVE_SHA256:
            raise ValueError("Doxygen download checksum mismatch")
        temporary = archive.with_suffix(".download")
        temporary.write_bytes(content)
        os.replace(temporary, archive)
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("cached Doxygen archive checksum mismatch")
    with tarfile.open(archive) as bundle:
        bundle.extractall(tools, filter="data")
    executable = tools / f"doxygen-{VERSION}/bin/doxygen"
    print(executable)


if __name__ == "__main__":
    bootstrap()
