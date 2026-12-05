import json
from pathlib import Path
import tempfile
import unittest

from destiny_docs.inventory import REVISION, ROOT, original_tree
from destiny_docs.migration.test_suites import write_test_inventory


class TestInventory(unittest.TestCase):
    def test_inventory_points_to_the_registered_case_and_the_frozen_declaration(self):
        with tempfile.TemporaryDirectory() as raw:
            pages = Path(raw) / "pages"
            downloads = Path(raw) / "downloads"
            pages.mkdir()
            downloads.mkdir()
            frozen = original_tree()
            write_test_inventory(ROOT, frozen, pages, downloads)
            data = json.loads((downloads / "test-suites.json").read_text())
            self.assertEqual(data["original_revision"], REVISION)
            expected = {line[2:] for path in (ROOT / "roadmaps/test_suite").glob("*.md")
                        for line in path.read_text().splitlines()}
            scenarios = [item for category in data["acceptance"] for item in category["cases"]]
            self.assertEqual({item["id"] for item in scenarios}, expected)
            self.assertEqual(len(scenarios), len(expected))
            for record in scenarios:
                src = record["source"]
                line = (ROOT / src["path"]).read_text().splitlines()[src["line"] - 1]
                self.assertIn("def " + record["id"] + "(", line)
            # These public IDs independently match the frozen GoogleTest and unittest collectors.
            for kind, known in (("cpp", "Constructor.DefaultConstructor"),
                                ("python", "destiny.test.test_ball.")):
                self.assertTrue(any(row["id"].startswith(known) for row in data["original"][kind]))
            for tree, records in (("current", scenarios), ("original", data["original"]["cpp"]),
                                  ("original", data["original"]["python"])):
                for src in {row["source"]["path"]: row["source"] for row in records}.values():
                    listing, anchor = src["listing"].split("#")
                    html = (downloads / listing).read_text()
                    self.assertIn(f'id="{anchor}"', html)
                    self.assertIn("test-sources/" + tree + "/", listing)
