"""Deterministic reference rendering from the canonical source catalog."""
from collections import Counter, defaultdict
import html
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import unquote, urlsplit


def escape(value):
    return re.sub(r"([\\`*_{}\[\]<>()#!|])", r"\\\1", str(value).replace("\n", " "))


def fence(value, language="cpp"):
    ticks = "`" * max(3, 1 + max((len(m[0]) for m in re.finditer(r"`+", value)), default=0))
    return f"{ticks}{language}\n{value.rstrip()}\n{ticks}\n"


def page(record):
    return "files/" + record["source"]["path"] + ".md"


def link(record, current="index.md"):
    target = posixpath.relpath(page(record), posixpath.dirname(current) or ".")
    return f"[{escape(record['qualified_name'])}]({target}#{record['id']})"


def markdown_source_link(path, revision):
    return f"https://github.com/QuasarRay/destiny/blob/{revision}/{path}"


def render_markdown(catalog, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    by_file, by_kind = defaultdict(list), defaultdict(list)
    by_id = {r["id"]: r for r in catalog["records"]}
    for r in catalog["records"]:
        by_file[r["source"]["path"]].append(r)
        by_kind[r["kind"]].append(r)
    index = ["# Original Destiny source catalog", "", f"Revision: `{catalog['source_revision']}`.", "",
             f"**{len(catalog['files'])} source files · {len(catalog['records'])} source occurrences.**", "",
             "Every entry is extracted from source. Conditional branches are retained without evaluation. Macro expansion and compiler-generated entities are outside this catalog.", "",
             "[Declaration kinds](kinds.md) · [Types and namespaces](types.md)", "",
             "| Source file | Occurrences |", "| --- | ---: |"]
    for f in catalog["files"]:
        current = "files/" + f["path"] + ".md"
        index.append(f"| [{escape(f['path'])}]({current}) | {len(by_file[f['path']])} |")
        lines = [f"# {escape(f['path'])}", "", f"Source SHA-256: `{f['sha256']}`", "", "[Catalog](" + posixpath.relpath("index.md", posixpath.dirname(current)) + ")", ""]
        # File-scoped original comments are also retained when no declaration
        # has an unambiguous adjacent comment attachment.
        for r in by_file[f["path"]]:
            source_link = markdown_source_link(f["path"], catalog["source_revision"])
            lines += [f'<a id="{r["id"]}"></a>', "", f"## {escape(r['name'])}", "",
                      f"**{escape(r['kind'])}** · `{r['id']}`", "",
                      f'<a href="{html.escape(source_link)}#L{r["source"]["line"]}">Original source, line {r["source"]["line"]}</a>', ""]
            if r["parent_id"]:
                lines += ["Enclosing declaration: " + link(by_id[r["parent_id"]], current), ""]
            lines += [fence(r["signature"])]
            details = {k: v for k, v in r.items() if k in {"type", "access", "qualifiers", "parameters", "template_parameters", "initializer", "replacement", "arguments", "bases", "conditions", "role", "source_form", "opaque_scope", "default", "callable_suffix", "resolution", "classification", "parenthesized_spelling", "value_declaration_evidence"} and v not in (None, "", [], {})}
            if details:
                lines += [fence(json.dumps(details, indent=2, ensure_ascii=False, sort_keys=True), "json")]
            for comment in r["comments"]:
                lines += [fence(comment["text"], "text")]
        target = directory / current
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    index += ["", "```{toctree}", ":hidden:", "", "kinds", "types"]
    index += ["files/" + f["path"] for f in catalog["files"]]
    index += ["```", ""]
    (directory / "index.md").write_text("\n".join(index), encoding="utf-8")
    kinds = ["# Declaration kinds", ""]
    for kind, entries in sorted(by_kind.items()):
        kinds += [f"## {escape(kind)} ({len(entries)})", ""]
        kinds += ["- " + link(r, "kinds.md") + f" — {escape(r['source']['path'])}:{r['source']['line']}" for r in entries]
        kinds.append("")
    (directory / "kinds.md").write_text("\n".join(kinds), encoding="utf-8")
    types = ["# Types and namespaces", ""]
    for r in sorted(catalog["records"], key=lambda x: (x["qualified_name"], x["source"]["path"], x["source"]["start_byte"])):
        if r["kind"] in {"namespace", "class", "struct", "union", "enum", "template", "alias", "typedef"}:
            types.append("- " + link(r, "types.md") + " — " + escape(r["kind"]))
    (directory / "types.md").write_text("\n".join(types) + "\n", encoding="utf-8")


def stage_markdown(catalog, directory, stage):
    """Keep checked-in Markdown portable; convert only the Sphinx copy."""
    directory, stage = Path(directory), Path(stage)
    source_paths = {"files/" + f["path"] + ".md": f["path"] for f in catalog["files"]}
    for p in directory.rglob("*.md"):
        current = p.relative_to(directory).as_posix()
        value = re.sub(r'(?m)^<a id="(s-[a-f0-9]+)"></a>$', r'(\1)=', p.read_text())
        if current in source_paths:
            path = source_paths[current]
            old = markdown_source_link(path, catalog["source_revision"])
            new = posixpath.relpath("_source/" + path + ".html", "reference/" + posixpath.dirname(current))
            value = value.replace('href="' + old + '#L', 'href="' + new + '#L')
        target = stage / current
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(value, encoding="utf-8")


def validate_markdown(catalog, directory):
    actual = []
    for p in Path(directory).rglob("*.md"):
        actual.extend(re.findall(r'(?m)^<a id="(s-[a-f0-9]+)"></a>$', p.read_text()))
    if Counter(actual) != Counter(r["id"] for r in catalog["records"]):
        raise ValueError("Markdown occurrence parity failed")
    return len(actual)


def write_source_views(sources, directory):
    directory = Path(directory)
    for path, data in sorted(sources.items()):
        output = directory / "_source" / (path + ".html")
        output.parent.mkdir(parents=True, exist_ok=True)
        raw = directory / "_source/raw" / path
        raw.parent.mkdir(parents=True, exist_ok=True)
        raw.write_bytes(data)
        home_link = posixpath.relpath("index.html", str(PurePosixPath("_source") / PurePosixPath(path).parent))
        raw_link = posixpath.relpath("_source/raw/" + path, str(PurePosixPath("_source") / PurePosixPath(path).parent))
        body = ['<!doctype html><html lang="en"><meta charset="utf-8">',
                f"<title>{html.escape(path)} — Original Destiny</title>",
                '<style>body{margin:2rem;font:16px system-ui;color:#203040;background:#fff}pre{font:13px/1.65 monospace;overflow:auto}.line{display:block}.line:target{background:#fff2b8}.number{display:inline-block;min-width:5em;color:#687080;text-decoration:none;user-select:none}</style>',
                f'<a href="{home_link}">Catalog</a> · <a href="{raw_link}">Original file</a>',
                f"<h1>{html.escape(path)}</h1><pre>"]
        for number, line in enumerate(data.decode("utf-8").splitlines(), 1):
            body.append(f'<span class="line" id="L{number}"><a class="number" href="#L{number}">{number}</a>{html.escape(line)}</span>')
        body.append("</pre></html>\n")
        output.write_text("\n".join(body), encoding="utf-8")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.anchors = [], [], []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag in {"a", "link"} and "href" in attrs:
            self.links.append(attrs["href"])
            if tag == "a":
                self.anchors.append(attrs["href"])
        if tag in {"script", "img"} and "src" in attrs:
            self.links.append(attrs["src"])


def validate_html(directory, catalog=None):
    directory = Path(directory).resolve()
    pages, page_ids, occurrence_ids = {}, {}, []
    for p in directory.rglob("*.html"):
        parsed = Links()
        parsed.feed(p.read_text(encoding="utf-8"))
        path = p.resolve()
        pages[path] = parsed
        occurrence_ids.extend(x for x in parsed.ids if re.fullmatch("s-[a-f0-9]{24}", x))
        page_ids[path] = set(parsed.ids)
        if len(page_ids[path]) != len(parsed.ids):
            raise ValueError("duplicate HTML anchor in " + str(p))
    checked = 0
    for path, parsed in pages.items():
        for href in parsed.links:
            url = urlsplit(href)
            if url.scheme or url.netloc or not href or href == "#":
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_relative_to(directory) or not target.is_file():
                raise ValueError(f"broken local HTML link: {path.relative_to(directory)} -> {href}")
            if url.fragment and target.suffix == ".html" and unquote(url.fragment) not in page_ids[target]:
                raise ValueError(f"broken HTML anchor: {path.relative_to(directory)} -> {href}")
            checked += 1
    if catalog is not None and Counter(occurrence_ids) != Counter(r["id"] for r in catalog["records"]):
        raise ValueError("HTML occurrence parity failed")
    return checked
