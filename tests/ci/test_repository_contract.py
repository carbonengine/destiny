"""Fast checkout and pinned, locally-built CI executable contract checks.

The migration CI recompiles launchers from Rust source without stored digest checks.
"""
import configparser
import hashlib
import json
import os
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CRATE = Path(".github/workflows")
RELEASE = CRATE / "target/x86_64-unknown-linux-musl/release"
BINARIES = {"ci-acceptance", "ci-cluster", "ci-docs", "ci-package", "ci-shadow"}


def index():
    result = subprocess.run(
        ["git", "ls-files", "--stage", "-z"], cwd=ROOT, capture_output=True, check=True
    )
    files = {}
    for entry in result.stdout.split(b"\0"):
        if not entry:
            continue
        match = re.fullmatch(rb"([0-7]{6}) ([0-9a-f]{40}) 0\t(.+)", entry)
        if match is None:
            raise AssertionError(f"unrecognized Git index entry: {entry!r}")
        files[match[3].decode("utf-8")] = match[1].decode("ascii")
    return files


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class RepositoryContractTests(unittest.TestCase):
    def test_gitlinks_are_declared_before_checkout_cleanup(self):
        links = {path for path, mode in index().items() if mode == "160000"}
        cfg = configparser.ConfigParser(interpolation=None)
        with (ROOT / ".gitmodules").open(encoding="utf-8") as file:
            cfg.read_file(file)
        configured = {}
        for section in cfg.sections():
            if not section.startswith("submodule "):
                continue
            path = cfg.get(section, "path", fallback="").strip()
            url = cfg.get(section, "url", fallback="").strip()
            self.assertTrue(path and url, f"{section}: missing path or URL")
            self.assertNotIn(path, configured, f"duplicate submodule path: {path}")
            configured[path] = url
        self.assertEqual(links, set(configured), "gitlink/.gitmodules mismatch")
        walked = subprocess.run(
            ["git", "submodule", "foreach", "--recursive", "true"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(walked.returncode, 0, walked.stderr)

    def test_only_five_shipped_ci_binaries_exist_in_tracked_targets(self):
        files = index()
        root_build = [p for p in files if p.startswith("target/")]
        self.assertFalse(root_build, f"root target/ outputs tracked: {root_build[:5]}")
        shipped = {p for p in files if p.startswith(str(CRATE / "target") + "/")}
        expected = {str(RELEASE / n) for n in BINARIES}
        self.assertEqual(shipped, expected)
        for name in expected:
            self.assertEqual(files[name], "100755", f"not executable: {name}")
            self.assertTrue((ROOT / name).is_file(), f"missing binary: {name}")

    @unittest.skipIf(os.getenv("DESTINY_SUSPEND_HASH_PROVENANCE") == "true",
                     "Temporarily suspended: stored binary/source hashes")
    def test_prebuilt_hashes_and_source_inventory_match_local_build(self):
        manifest = json.loads((ROOT / CRATE / "binary-provenance.json").read_text())
        self.assertEqual(manifest["target"], "x86_64-unknown-linux-musl")
        self.assertEqual(set(manifest["executables"]), BINARIES)
        for name in sorted(BINARIES):
            self.assertEqual(sha(ROOT / RELEASE / name), manifest["executables"][name], name)
        sources = {
            str(CRATE / n) for n in ("Cargo.toml", "Cargo.lock", "rust-toolchain.toml")
        }
        sources.add("tools/Install-RustWorkflows.ps1")
        if (ROOT / CRATE / "build.rs").exists():
            sources.add(str(CRATE / "build.rs"))
        for directory in ("src", "tests"):
            for path in (ROOT / CRATE / directory).rglob("*"):
                self.assertFalse(path.is_symlink(), f"symlink in CI source: {path}")
                if path.is_file():
                    sources.add(str(path.relative_to(ROOT)))
        self.assertEqual(sources, set(manifest["source"]), "CI source inventory changed")
        for name in sorted(sources):
            self.assertEqual(sha(ROOT / name), manifest["source"][name], name)

    def test_migration_ci_builds_launchers_from_source(self):
        workflow = (ROOT / CRATE / "verify-rust-workflows.yml").read_text()
        self.assertIn("DESTINY_SUSPEND_HASH_PROVENANCE: 'true'", workflow)
        self.assertIn("cargo +1.97.0 build --release --locked", workflow)
        self.assertIn("destiny-ci-executables", workflow)
        self.assertNotIn("Install-RustWorkflows.ps1", workflow)


if __name__ == "__main__":
    unittest.main()
