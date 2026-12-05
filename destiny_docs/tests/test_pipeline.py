import tempfile
import unittest
import copy
import json
from pathlib import Path
from unittest.mock import patch


class PipelineTests(unittest.TestCase):
    def test_saved_validation_rejects_missing_catalog_evidence(self):
        from destiny_docs.extract import extract_source
        from destiny_docs.inventory import digest, json_bytes
        from destiny_docs.pipeline import generate, validate_saved
        source = b'// original comment\nint value;\nint f(int x);\nint f(int x) { return x; }\n'
        files = [{"path": "src/v.h", "sha256": digest(source), "bytes": len(source), "lines": 4}]
        def fixture():
            return files, {"src/v.h": source}, {"src/v.h": extract_source("src/v.h", source)}
        with tempfile.TemporaryDirectory() as tmp, patch("destiny_docs.pipeline.inputs", side_effect=fixture):
            root = Path(tmp)
            generate(root / "build", root / "artifacts", html=False)
            target = root / "artifacts/catalog.json"
            original = json.loads(target.read_text())
            validate_saved(root / "artifacts")
            for field in ("indices", "relationships", "file_details", "documentation_refs"):
                with self.subTest(field=field):
                    changed = copy.deepcopy(original)
                    if field == "documentation_refs":
                        for r in changed["records"]:
                            r.pop(field, None)
                    elif field == "indices":
                        changed[field] = {"by_kind": {}, "by_qualified_name": {}}
                    else:
                        changed[field] = [] if field == "relationships" else {}
                    target.write_bytes(json_bytes(changed))
                    with self.assertRaises(ValueError):
                        validate_saved(root / "artifacts")
            target.write_bytes(json_bytes(original))
            for filename in ("coverage.json", "doxygen-evidence.json"):
                with self.subTest(filename=filename):
                    p = root / "artifacts" / filename
                    saved = p.read_bytes()
                    p.write_text('{}\n')
                    with self.assertRaises(ValueError):
                        validate_saved(root / "artifacts")
                    p.write_bytes(saved)

    @patch("destiny_docs.pipeline.validate_review")
    def test_bundle_checks_actual_downloads_and_source_bytes(self, _review):
        from destiny_docs.inventory import DOCS
        from destiny_docs.pipeline import ARTIFACTS, seal_bundle, validate_bundle
        from destiny_docs.render import write_source_views
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out, artifacts = root / "html", root / "artifacts"
            (out / "downloads").mkdir(parents=True)
            artifacts.mkdir()
            (out / "index.html").write_text('<a href="downloads/catalog.json">catalog</a>')
            for name in ARTIFACTS:
                (artifacts / name).write_text('{}\n')
                (out / "downloads" / name).write_text('{}\n')
            (out / "downloads/catalog.schema.json").write_bytes((DOCS / "catalog.schema.json").read_bytes())
            sources = {"src/v.h": b'int value;\n'}
            write_source_views(sources, out)
            seal_bundle(out)
            validate_bundle(out, artifacts, sources)
            for name in ("downloads/catalog.json", "_source/raw/src/v.h", "_source/src/v.h.html"):
                with self.subTest(name=name):
                    path = out / name
                    original = path.read_bytes()
                    path.write_text('corrupted\n')
                    seal_bundle(out)  # Canonical content checks must still fail.
                    with self.assertRaises(ValueError):
                        validate_bundle(out, artifacts, sources)
                    path.write_bytes(original)
            seal_bundle(out)
            (out / "index.html").write_text('changed rendered content')
            with self.assertRaises(ValueError):
                validate_bundle(out, artifacts, sources)

    def test_check_detects_stale_and_extra_artifacts(self):
        from destiny_docs.pipeline import compare_artifacts
        with tempfile.TemporaryDirectory() as tmp:
            old, new = Path(tmp) / "old", Path(tmp) / "new"
            old.mkdir(); new.mkdir()
            for directory in (old, new):
                (directory / "catalog.json").write_text("{}\n")
            compare_artifacts(old, new)
            (old / "catalog.json").write_text('{"stale":true}\n')
            with self.assertRaisesRegex(ValueError, "stale"):
                compare_artifacts(old, new)


if __name__ == "__main__":
    unittest.main()
