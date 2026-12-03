"""Stage the current migration guide and verify its navigation, search coverage and downloads."""
import json
from pathlib import Path
import tempfile
from urllib.parse import unquote, urlsplit

from .inventory import REVISION, ROOT, digest, json_bytes, original_tree
from .render import Links


REQUIRED_PAGES = {"index.md", "architecture.md", "differences.md", "tests.md"}
REQUIRED_DOWNLOADS = {"source-changes.json", "test-suites.json"}


def hashes(directory):
    return {path.relative_to(directory).as_posix(): digest(path.read_bytes())
            for path in sorted(directory.rglob("*")) if path.is_file()}


def stage_review(pages, downloads):
    from .migration import write_review

    pages.mkdir(parents=True)
    downloads.mkdir(parents=True)
    write_review(ROOT, pages, downloads, original_tree=original_tree())
    page_hashes = hashes(pages)
    assets = hashes(downloads)
    missing = (REQUIRED_PAGES - page_hashes.keys()) | (REQUIRED_DOWNLOADS - assets.keys())
    if missing:
        raise ValueError("missing migration documentation artifacts: " + ", ".join(sorted(missing)))
    for name in REQUIRED_DOWNLOADS:
        if not json.loads((downloads / name).read_bytes()):
            raise ValueError("empty migration evidence: " + name)
    (downloads / "review-inputs.json").write_bytes(json_bytes({
        "original_revision": REVISION, "pages": page_hashes, "downloads": assets,
    }))
    return [Path(name).with_suffix("").as_posix()
            for name in page_hashes if Path(name).suffix in {".md", ".rst"}]


def local_links(page):
    parsed = Links()
    parsed.feed(page.read_text(encoding="utf-8"))
    result = set()
    for href in parsed.anchors:
        url = urlsplit(href)
        if not url.scheme and not url.netloc and url.path:
            result.add((page.parent / unquote(url.path)).resolve())
    return result


def validate_review(output):
    output = Path(output).resolve()
    delivered = output / "downloads/migration"
    with tempfile.TemporaryDirectory(prefix="destiny-verify-review-") as directory:
        root = Path(directory)
        authored = root / "pages"
        docs = stage_review(authored, root / "assets")
        expected, actual = hashes(root / "assets"), hashes(delivered)
        originals = output / "_sources/migration"
        for source in authored.rglob("*"):
            if source.is_file() and source.suffix in {".md", ".rst"}:
                name = source.relative_to(authored)
                copy = originals / (name.as_posix() + ".txt")
                if not copy.is_file() or source.read_bytes() != copy.read_bytes():
                    raise ValueError(f"published migration source differs from the current checkout: {name}")
    changed = [name for name in sorted(expected.keys() | actual.keys())
               if expected.get(name) != actual.get(name)]
    if changed:
        raise ValueError("migration evidence differs from the current checkout: " + ", ".join(changed[:10]))
    pages = {output / "migration" / (name + ".html") for name in docs}
    landing = output / "migration/index.html"
    home = local_links(output / "index.html")
    if landing not in home:
        raise ValueError("documentation home does not link to the migration guide")
    if output / "reference/index.html" not in home:
        raise ValueError("documentation home does not link to the original source catalog")
    visited, linked, pending = set(), set(), [landing]
    while pending:
        page = pending.pop()
        if page in visited:
            continue
        if not page.is_file():
            raise ValueError("missing rendered migration page: " + str(page.relative_to(output)))
        visited.add(page)
        links = local_links(page)
        linked.update(links)
        pending.extend((links & pages) - visited)
    if pages != visited:
        raise ValueError("migration guide contains unreachable review pages")
    if not {delivered / name for name in REQUIRED_DOWNLOADS} <= linked:
        raise ValueError("migration guide does not link to its downloadable evidence")
    raw = (output / "searchindex.js").read_text(encoding="utf-8").strip().removesuffix(";")
    if not raw.startswith("Search.setIndex(") or not raw.endswith(")"):
        raise ValueError("invalid Sphinx search index")
    index = json.loads(raw[len("Search.setIndex("):-1])
    searchable = set(index["docnames"])
    original_pages = {page.relative_to(output).with_suffix("").as_posix()
                      for page in (output / "reference").rglob("*.html")}
    needed = {"migration/" + name for name in docs} | original_pages | {"reference/index"}
    if not needed <= searchable:
        raise ValueError("original reference or migration pages are missing from the search index")
    return {"searchable_pages": len(pages), "verified_downloads": len(expected),
            "original_revision": REVISION}
