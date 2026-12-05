import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from destiny_docs.inventory import json_bytes
from destiny_docs.review import REQUIRED_DOWNLOADS, REQUIRED_PAGES, validate_review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.output = Path(temporary.name)
        guide = self.output / "migration"
        guide.mkdir()
        sources = self.output / "_sources/migration"
        sources.mkdir(parents=True)
        self.assets = self.output / "downloads/migration"
        self.assets.mkdir(parents=True)
        self.docs = sorted(Path(name).stem for name in REQUIRED_PAGES)
        reference = self.output / "reference"
        reference.mkdir()
        (reference / "index.html").write_text("<p>Original catalog</p>")
        (reference / "source.html").write_text("<p>Original declarations</p>")
        self.search = ["reference/index", "reference/source", *("migration/" + name for name in self.docs)]
        self.write_search(self.search)
        for name in REQUIRED_DOWNLOADS:
            (self.assets / name).write_bytes(json_bytes({"evidence": 1}))
        (self.output / "index.html").write_text(
            '<a href="migration/index.html">Review</a> <a href="reference/index.html">Original catalog</a>')
        for name in self.docs:
            (guide / (name + ".html")).write_text("<p>Reviewed page</p>")
            (sources / (name + ".md.txt")).write_text("# Reviewed page\n")
        navigation = [f'<a href="{name}.html">{name}</a>' for name in self.docs]
        navigation += [f'<a href="../downloads/migration/{name}">{name}</a>' for name in REQUIRED_DOWNLOADS]
        (guide / "index.html").write_text("\n".join(navigation))

        def stage(pages, assets):
            pages.mkdir()
            assets.mkdir()
            for name in self.docs:
                (pages / (name + ".md")).write_text("# Reviewed page\n")
            for name in REQUIRED_DOWNLOADS:
                (assets / name).write_bytes(json_bytes({"evidence": 1}))
            return self.docs

        stub = patch("destiny_docs.review.stage_review", side_effect=stage)
        stub.start()
        self.addCleanup(stub.stop)

    def write_search(self, names):
        (self.output / "searchindex.js").write_text("Search.setIndex(" + json.dumps({"docnames": names}) + ")")

    def test_search_navigation_and_evidence_match(self):
        self.assertEqual(validate_review(self.output)["searchable_pages"], len(self.docs))

    def test_independently_recomputed_download_rejects_resealed_stale_evidence(self):
        (self.assets / "source-changes.json").write_text('{"evidence":2}')
        with self.assertRaisesRegex(ValueError, "evidence differs"):
            validate_review(self.output)

    def test_published_source_must_match_current_review(self):
        (self.output / "_sources/migration/tests.md.txt").write_text("# Old test inventory\n")
        with self.assertRaisesRegex(ValueError, "published migration source differs"):
            validate_review(self.output)

    def test_review_must_be_searchable_and_reachable_from_the_home_page(self):
        self.write_search(self.search[:-1])
        with self.assertRaisesRegex(ValueError, "search index"):
            validate_review(self.output)
        self.write_search([name for name in self.search if name != "reference/source"])
        with self.assertRaisesRegex(ValueError, "search index"):
            validate_review(self.output)
        self.write_search(self.search)
        (self.output / "index.html").write_text('<link rel="next" href="migration/index.html"><p>Home</p>')
        with self.assertRaisesRegex(ValueError, "home does not link"):
            validate_review(self.output)

    def test_missing_page_and_unlinked_inventory_are_rejected(self):
        page = self.output / "migration/architecture.html"
        page.unlink()
        with self.assertRaisesRegex(ValueError, "missing rendered migration page"):
            validate_review(self.output)
        page.write_text("<p>Architecture</p>")
        index = self.output / "migration/index.html"
        index.write_text(index.read_text().replace('href="../downloads/migration/test-suites.json"', 'href="#"'))
        with self.assertRaisesRegex(ValueError, "downloadable evidence"):
            validate_review(self.output)
