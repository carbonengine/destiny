"""Publish the frozen monolith, reviewed checkout and reproducible migration evidence."""
import difflib
import hashlib
import html
import os
from pathlib import Path
import subprocess
from urllib.parse import quote

from ..inventory import REVISION, json_bytes, original_tree as pinned_tree
from .test_suites import write_test_inventory


# Paths that participate in the runtime, wire, deployment or testing contract.
# Git supplies the file inventory, including authored work awaiting its first commit.
SCOPES = ("include", "src", "python", "proto", "services", "deploy", "shadow", "tests",
          "roadmaps/test_suite", ".github/workflows", ".githooks", ".teamcity", "cmake",
          "CMakeLists.txt", "CMakePresets.json", "carbon-destinyConfig.cmake", "vcpkg.json",
          "vcpkg-configuration.json", "tools/Build-Destiny.ps1", "tools/Install-RustWorkflows.ps1")
GROUPS = {
    "Native engine": ("src/", "include/"),
    "Monolith runtime and client": ("python/",),
    "Wire contract": ("proto/",),
    "Service implementation": ("services/",),
    "Deployment and allocation": ("deploy/",),
    "Capture and replay": ("shadow/",),
    "Test suites and roadmap": ("tests/", "roadmaps/"),
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", os.fspath(repo), *args])


def contents(tree, path):
    file = tree / path
    if file.is_symlink():
        return os.fsencode(os.readlink(file)), "120000"
    if file.is_file():
        return file.read_bytes(), "100755" if file.stat().st_mode & 0o111 else "100644"
    return None, None


def description(data, mode):
    if data is not None:
        return {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "mode": mode}
    return None


def asset(downloads, path, data):
    dest = downloads / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)


def link(path, label):
    href = "../downloads/migration/" + quote(path, safe="/")
    return f'<a href="{href}">{html.escape(label)}</a>'


def text_diff(path, before, after):
    data = (before or b"", after or b"")
    if any(b"\0" in item for item in data):
        return None
    try:
        old, new = (item.decode("utf-8").splitlines(keepends=True) for item in data)
    except UnicodeDecodeError:
        return None
    diff = difflib.unified_diff(old, new, f"a/{path}" if before is not None else "/dev/null",
                                f"b/{path}" if after is not None else "/dev/null")
    # Preserve missing final newline in a patch that can also be inspected with git apply.
    return "".join(line if line.endswith("\n") else line + "\n\\ No newline at end of file\n"
                   for line in diff).encode()


def source_changes(repo, original, downloads):
    old_paths = git(repo, "ls-tree", "-rz", "--name-only", REVISION, "--", *SCOPES)
    new_paths = git(repo, "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", *SCOPES)
    paths = sorted({os.fsdecode(p) for p in (old_paths + new_paths).split(b"\0") if p})
    changes = []
    for path in paths:
        old, old_mode = contents(original, path)
        new, new_mode = contents(repo, path)
        if old == new and old_mode == new_mode:
            continue
        status = "added" if old is None else "deleted" if new is None else "modified"
        record = {"path": path, "status": status, "original": description(old, old_mode),
                  "current": description(new, new_mode)}
        patch = text_diff(path, old, new)
        if patch:
            record["patch"] = f"patches/{path}.patch"
            asset(downloads, record["patch"], patch)
        changes.append(record)
    inventory = {"schema_version": 1, "original_revision": REVISION,
                 "checkout_revision": git(repo, "rev-parse", "HEAD").decode().strip(),
                 "scope": list(SCOPES), "current_source": "reviewed working tree bytes and executable modes",
                 "changes": changes}
    asset(downloads, "source-changes.json", json_bytes(inventory))
    return changes


def render_template(name, repo, original, downloads):
    """Expand source references into links to exact, offline-readable reviewed bytes."""
    import re

    def source(match):
        side, path = match.groups()
        data, mode = contents(original if side == "original" else repo, path)
        if data is None or mode == "120000":
            raise ValueError(f"missing {side} review source {path}")
        location = f"source/{side}/{path}.txt"
        asset(downloads, location, data)
        return link(location, path)

    page = (Path(__file__).parent / (name + ".md")).read_text(encoding="utf-8")
    return re.sub(r"\{\{(original|current) ([\w./-]+)\}\}", source, page).replace("{{revision}}", REVISION)


def write_review(repo: Path, pages: Path, downloads: Path, *, original_tree: Path | None = None):
    repo, pages, downloads = map(Path, (repo, pages, downloads))
    original = pinned_tree() if original_tree is None else Path(original_tree)
    pages.mkdir(parents=True, exist_ok=True)
    downloads.mkdir(parents=True, exist_ok=True)
    changes = source_changes(repo, original, downloads)
    for name in ("index", "architecture", "differences"):
        content = render_template(name, repo, original, downloads)
        if name == "differences":
            content += "\n\n" + link("source-changes.json", "Download the complete source change inventory (JSON)") + "\n"
            groups = {**{section: [] for section in GROUPS}, "Build and CI": []}
            for change in changes:
                group = next((title for title, prefixes in GROUPS.items() if change["path"].startswith(prefixes)), "Build and CI")
                groups[group].append(change)
            for title, entries in groups.items():
                if not entries:
                    continue
                content += f"\n## {title}\n\n| Reviewed path | Change | Evidence |\n| --- | --- | --- |\n"
                for item in entries:
                    evidence = link(item["patch"], "Unified diff") if "patch" in item else "File modes and SHA-256 in inventory"
                    content += f'| `{item["path"]}` | {item["status"]} | {evidence} |\n'
        (pages / (name + ".md")).write_text(content, encoding="utf-8")
    write_test_inventory(repo, original, pages, downloads)
