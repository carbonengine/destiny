"""Hash-bound discovery of original C/C++ inputs, independent of CMake lists."""
import atexit
from functools import cache
import hashlib
import io
import json
import os
import subprocess
import tarfile
import tempfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
REVISION = "114e89fa584f0e1a81eb0a679aabf41af8870072"
SOURCE_INVENTORY = DOCS / "source-inventory.json"
SOURCE_DIRECTORIES = ("include", "src", "tests")
EXTENSIONS = {".h", ".hh", ".hpp", ".hxx", ".c", ".cc", ".cpp", ".cxx", ".inl", ".ipp", ".tpp", ".ixx", ".cppm"}
EXCLUDED = {"vendor", "third_party", "build", "target", "node_modules", "__pycache__", "e2e"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode()


def expected_sources():
    inventory = json.loads(SOURCE_INVENTORY.read_text(encoding="utf-8"))
    if inventory["source_revision"] != REVISION:
        raise ValueError("source authority changed; explicitly review and update the documentation pin")
    return inventory["files"]


@cache
def original_tree():
    """Read the frozen monolith from Git while leaving the current checkout available for review."""
    result = subprocess.run(
        ["git", "-C", str(ROOT), "archive", "--format=tar", REVISION],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if result.returncode:
        raise ValueError(f"original source revision {REVISION} is unavailable. Fetch its Git history before building the documentation")
    scratch = tempfile.TemporaryDirectory(prefix="destiny-original-sources-")
    try:
        with tarfile.open(fileobj=io.BytesIO(result.stdout)) as archive:
            archive.extractall(scratch.name, filter="data")
        tree = Path(scratch.name)
        inventory_sources(tree)
    except BaseException:
        scratch.cleanup()
        raise
    atexit.register(scratch.cleanup)
    return tree


def inventory_sources(root=None, expected=None):
    root = original_tree() if root is None else Path(root)
    expected = expected_sources() if expected is None else expected
    files = []
    if not root.is_dir():
        raise ValueError("missing source root: " + str(root))
    for subdir in SOURCE_DIRECTORIES:
        start = root / subdir
        if start.is_symlink():
            raise ValueError("source directory is a symlink: " + str(start))
        for directory, dirs, names in os.walk(start, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in EXCLUDED and not d.startswith("."))
            for name in sorted(names):
                p = Path(directory) / name
                if p.suffix.lower() not in EXTENSIONS:
                    continue
                if p.is_symlink():
                    raise ValueError("source symlink is not an immutable inventory input: " + str(p))
                data = p.read_bytes()
                files.append({"path": p.relative_to(root).as_posix(), "sha256": digest(data), "bytes": len(data), "lines": len(data.splitlines())})
    actual = {f["path"]: f["sha256"] for f in files}
    if missing := expected.keys() - actual.keys():
        raise ValueError("missing sources: " + ", ".join(sorted(missing)))
    if extra := actual.keys() - expected.keys():
        raise ValueError("unexpected sources outside pinned manifest: " + ", ".join(sorted(extra)))
    if changed := [p for p in actual if actual[p] != expected[p]]:
        raise ValueError("source hash mismatch: " + ", ".join(sorted(changed)))
    return sorted(files, key=lambda f: f["path"])
