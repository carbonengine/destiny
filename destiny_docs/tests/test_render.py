import tempfile
import unittest
from pathlib import Path

from destiny_docs.catalog import assemble
from destiny_docs.extract import extract_source
from destiny_docs.inventory import digest


class RenderTests(unittest.TestCase):
    def test_all_records_have_anchors_and_comments_are_literal(self):
        from destiny_docs.render import render_markdown, validate_markdown
        source = b'// .. include:: /etc/passwd\nstruct V { int x,y; };\n'
        ex = extract_source("src/v.h", source)
        cat = assemble([{"path": "src/v.h", "sha256": digest(source), "bytes": len(source), "lines": 2}], {"src/v.h": ex})
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            render_markdown(cat, out)
            self.assertEqual(validate_markdown(cat, out), len(cat["records"]))
            text = (out / "files/src/v.h.md").read_text()
            self.assertIn("```text\n// .. include:: /etc/passwd", text)
            self.assertIn(f'href="https://github.com/QuasarRay/destiny/blob/{cat["source_revision"]}/src/v.h#L2"', text)
            ident = cat["records"][-1]["id"]
            self.assertIn(f'<a id="{ident}"></a>', text)
            (out / "files/src/v.h.md").write_text(text.replace(f'<a id="{ident}"></a>', ""))
            with self.assertRaises(ValueError):
                validate_markdown(cat, out)

    def test_staged_sphinx_links_preserve_portable_markdown(self):
        from destiny_docs.render import render_markdown, stage_markdown
        source = b'int value;\n'
        cat = assemble([{"path": "src/v.h", "sha256": digest(source), "bytes": len(source), "lines": 1}], {"src/v.h": extract_source("src/v.h", source)})
        with tempfile.TemporaryDirectory() as tmp:
            out, stage = Path(tmp) / "reference", Path(tmp) / "stage"
            render_markdown(cat, out)
            stage_markdown(cat, out, stage)
            original = (out / "files/src/v.h.md").read_text()
            staged = (stage / "files/src/v.h.md").read_text()
            self.assertIn(f'href="https://github.com/QuasarRay/destiny/blob/{cat["source_revision"]}/src/v.h#L1"', original)
            self.assertIn("_source/src/v.h.html#L1", staged)
            self.assertNotIn("github.com", staged)
            self.assertIn(f'({cat["records"][0]["id"]})=', staged)

    def test_detached_source_links_and_broken_link_detection(self):
        from destiny_docs.render import write_source_views, validate_html
        source = b"int x;\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "detached"
            out.mkdir()
            (out / "index.html").write_text('<a href="_source/src/v.h.html#L1">source</a>')
            write_source_views({"src/v.h": source}, out)
            self.assertGreater(validate_html(out), 0)
            (out / "_source/src/v.h.html").unlink()
            with self.assertRaises(ValueError):
                validate_html(out)
