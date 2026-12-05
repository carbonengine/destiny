import tempfile
import unittest
from pathlib import Path

from destiny_docs.extract import extract_source


class DoxygenTests(unittest.TestCase):
    def test_xml_joins_only_unique_source_occurrences(self):
        from destiny_docs.doxygen import reconcile_xml
        result = extract_source("src/v.h", b"struct V { int x; };\n")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.xml").write_text('<doxygenindex><compound refid="structV" kind="struct"><name>V</name></compound></doxygenindex>')
            (root / "structV.xml").write_text('<doxygen><compounddef id="structV" kind="struct"><compoundname>V</compoundname><location file="src/v.h" line="1"/><sectiondef><memberdef id="v_x" kind="variable"><name>x</name><qualifiedname>V::x</qualifiedname><location file="src/v.h" line="1"/></memberdef></sectiondef></compounddef></doxygen>')
            report = reconcile_xml(root, result["records"])
            self.assertEqual(report["matched"], 2)
            self.assertEqual(report["unmatched"], [])
            x = next(r for r in result["records"] if r["name"] == "x")
            self.assertEqual(x["documentation_refs"], ["v_x"])

    def test_missing_indexed_compound_fails(self):
        from destiny_docs.doxygen import reconcile_xml
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.xml").write_text('<doxygenindex><compound refid="missing" kind="class"/></doxygenindex>')
            with self.assertRaises(ValueError):
                reconcile_xml(root, [])
