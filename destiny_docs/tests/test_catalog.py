import copy
import hashlib
import tempfile
import unittest
from pathlib import Path

from destiny_docs.extract import extract_source


class CatalogTests(unittest.TestCase):
    def test_inventory_rejects_stale_missing_and_extra_sources(self):
        from destiny_docs.inventory import inventory_sources
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            p = root / "src/a.h"
            p.write_bytes(b"int value;\n")
            expected = {"src/a.h": hashlib.sha256(p.read_bytes()).hexdigest()}
            self.assertEqual(len(inventory_sources(root, expected)), 1)
            p.write_bytes(b"int other;\n")
            with self.assertRaisesRegex(ValueError, "hash"):
                inventory_sources(root, expected)
            p.unlink()
            with self.assertRaisesRegex(ValueError, "missing"):
                inventory_sources(root, expected)
            p.write_bytes(b"int value;\n")
            (root / "src/new.h").write_bytes(b"int new_value;\n")
            with self.assertRaisesRegex(ValueError, "unexpected"):
                inventory_sources(root, expected)

    def test_census_rejects_one_omitted_declarator(self):
        from destiny_docs.validation import validate_extraction
        result = extract_source("src/v.h", b"struct V { double x,y,z; };\n")
        validate_extraction(result)
        result["records"] = [r for r in result["records"] if r["name"] != "y"]
        with self.assertRaisesRegex(ValueError, "census"):
            validate_extraction(result)

    def test_hierarchy_preserves_overloads_and_each_occurrence(self):
        from destiny_docs.catalog import assemble
        result = extract_source("src/v.h", b"namespace N { struct V { void f(int n); void f(double n); }; }\n")
        catalog = assemble([{"path": "src/v.h", "sha256": "a" * 64, "bytes": 0, "lines": 1}], {"src/v.h": result})
        ids = []
        def visit(node):
            if "record_id" in node:
                ids.append(node["record_id"])
            for child in node.get("children", []):
                visit(child)
        visit(catalog["tree"])
        self.assertCountEqual(ids, [r["id"] for r in result["records"]])
        methods = [r for r in catalog["records"] if r["name"] == "f"]
        self.assertEqual(len(methods), 2)
        self.assertEqual({r["qualified_name"] for r in methods}, {"N::V::f"})

    def test_bad_parent_and_duplicate_id_are_rejected(self):
        from destiny_docs.catalog import assemble
        from destiny_docs.validation import validate_structure
        result = extract_source("src/v.h", b"int x;\n")
        cat = assemble([{"path": "src/v.h", "sha256": "a" * 64, "bytes": 7, "lines": 1}], {"src/v.h": result})
        self.assertEqual(len(cat["records"]), 1)
        bad = copy.deepcopy(cat)
        bad["records"][0]["parent_id"] = "does-not-exist"
        with self.assertRaises(ValueError):
            validate_structure(bad)

    def test_erased_indices_are_rejected(self):
        from destiny_docs.catalog import assemble
        from destiny_docs.validation import validate_structure
        result = extract_source("src/v.h", b"int x;\n")
        cat = assemble([{"path": "src/v.h", "sha256": "a" * 64, "bytes": 7, "lines": 1}], {"src/v.h": result})
        for index in ("by_kind", "by_qualified_name"):
            bad = copy.deepcopy(cat)
            bad["indices"][index] = {}
            with self.assertRaisesRegex(ValueError, "index"):
                validate_structure(bad)
        bad = copy.deepcopy(cat)
        bad["records"].append(copy.deepcopy(bad["records"][0]))
        with self.assertRaises(ValueError):
            validate_structure(bad)


if __name__ == "__main__":
    unittest.main()
