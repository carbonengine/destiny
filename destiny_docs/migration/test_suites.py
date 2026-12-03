"""Publish reviewable source and test identifiers for the two Destiny implementations."""
import ast
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

from ..inventory import REVISION, digest


SURFACES = {
    "serving": ("Public serving interfaces",
                "A routable matchmaker, simulation and observer with issued test principals. HTTP and gRPC cases use their respective public bindings. The binding and connection cases can also require the packaged Carbon SDK, independent client processes and a loopback fault proxy."),
    "gameplay": ("Gameplay and physics",
                 "A controllable gameplay host on the gameplay channel. The bundled adapter uses the packaged Carbon runtime. Curve observation requires the SDK-built curve observer."),
    "legacy": ("Released clients and wire formats",
               "Independent released and candidate runtime channels with the legacy adapter. The checks exchange captured bytes and client updates, advance their clocks and inspect the resulting player-visible state."),
    "migration": ("Capture, comparison and release",
                  "Use the migration setup guide for the public shadow CLI, candidate endpoints, native capture host and disposable release instruments."),
    "operations": ("Deployment and recovery",
                   "A disposable Agones namespace, issued gameplay credentials and an ops channel that can inspect and change the deployment. Backup trials need independent source and restore environments. Some cases require a site-specific fault or rollout control."),
    "sessions": ("Cross-session gameplay",
                 "These cases combine public serving, manually clocked shadow and native Carbon interfaces. Individual trials also require a pre-upgrade client, calibrated clocks, locale-specific endpoints, a native capture host or a credential-rotation canary."),
}

REQUIREMENTS = {
    "live_monolith_capture": "The original Carbon Ballpark and public capture hook. Writer fault cases need the native host and a controllable capture volume. The disconnect trial starts an isolated shadow process. The latency trial requires the deployment's published tick objective.",
    "shadow_gameplay_comparison": "The public shadow CLI, the byte-pinned native observations and local comparison peers. The peers can vary a single field, callback or tick so the tests can inspect the comparator's first reported difference.",
    "shadow_interchange_and_integrity": "The public shadow CLI and its file, process and HTTP interfaces. The reused-candidate reset scenario also requires a persistent, isolated step endpoint or candidate command.",
    "release_evidence_and_promotion": "A disposable release workflow, registry, separate capture approval and canary with real player routes. Mid-job failures require an instrumented runner and approval or publication audit records.",
    "production_isolation_and_diagnostics": "A disposable serving deployment with distinct principals. Individual trials need a shadow endpoint, export and usage feeds, operator signals, resource counters, quotas or fault controls from that deployment.",
    "allocation_resources_and_rollouts": "A selectable Agones Fleet and disposable namespaces for blank installation, canary and stable cohorts. Rollout trials need alternate image references, resource limits or routing controls.",
    "durable_state_and_restoration": "Independent source and restore deployments with reachable worker routes and a real backup/restore operator. Some trials require storage faults, multiple releases or a published recovery objective.",
    "serving_readiness_and_outages": "A disposable serving deployment, public readiness and gameplay probes, and an operator that can interrupt the selected role, dependency or authority.",
    "public_bindings_and_compatibility": "Routable HTTP and binary gRPC origins, protoc, Python protobuf and grpcio, and a packaged Carbon client for SDK checks. Some cases use an earlier protocol description, TLS material or a fault proxy.",
    "capacity_and_long_running_sessions": "A disposable Fleet with capacity for the selected admissions, public worker and observer routes, and observable ticks. The suite's Kubernetes fixture can temporarily change the Ready-worker floor.",
    "client_connections_and_limits": "Issued credentials and reachable endpoints, plus independent clients, the public transport fault proxy, TLS fixtures or site-specific resource instrumentation as the selected scenario requires.",
    "authorization_and_session_isolation": "Distinct authenticated principals with gameplay, observer, resolver and scheduler scopes. Rotation and expiry scenarios need a disposable credential provider.",
    "fixed_ticks_and_client_interpolation": "A clock-controlled gameplay host and a public client curve reader. The bundled Carbon adapter requires its SDK-built curve observer for interpolation checks.",
}
ROADMAP_ENTRY = re.compile(r"- (test_[a-z][a-z0-9]*(?:_[a-z0-9]+)*)")
GOOGLE_TEST = re.compile(r"^\s*(TEST(?:_F)?)\s*\(\s*(\w+)\s*,\s*(\w+)\s*\)", re.MULTILINE)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def title(value):
    terms = {"api": "API", "ci": "CI", "cpu": "CPU", "grpc": "gRPC", "http": "HTTP", "https": "HTTPS",
             "id": "ID", "ids": "IDs", "json": "JSON", "ndjson": "NDJSON", "tls": "TLS",
             "uuid": "UUID", "utf8": "UTF-8", "sha256": "SHA-256"}
    words = [terms.get(word, word) for word in value.split("_")]
    if words[0] not in terms.values():
        words[0] = words[0].capitalize()
    return " ".join(words)


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


class Listings:
    def __init__(self, downloads):
        self.downloads = downloads
        self.files = {}

    def add(self, tree, root, path):
        key = f"{tree}/{path}"
        if key in self.files:
            return self.files[key]
        raw = (root / path).read_bytes()
        listing = f"test-sources/{key}.html"
        target = self.downloads / listing
        target.parent.mkdir(parents=True, exist_ok=True)
        checksum = digest(raw)
        text = raw.decode("utf-8-sig")
        rows = [f'<span class="line" id="L{i}"><a href="#L{i}" aria-label="Line {i}">{i:4}</a>  {escape(line)}</span>'
                for i, line in enumerate(text.splitlines(), 1)]
        target.write_text(
            '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{escape(path)} | Destiny test source</title><style>body{{margin:1rem;font:1rem system-ui}}'
            'pre{overflow-x:auto;line-height:1.55}'
            '.line:target{background:#ffdf80;color:#181818}.line a{color:#295789}code{overflow-wrap:anywhere}</style>'
            f'<main><h1>{escape(path)}</h1><p>{tree.capitalize()} source · SHA-256 <code>{checksum}</code></p>'
            + '<pre>' + '\n'.join(rows) + '</pre></main></html>\n', encoding="utf-8")
        data = {"path": path, "tree": tree, "sha256": checksum, "listing": listing}
        self.files[key] = data
        return data


def reference(file, line):
    return {"path": file["path"], "line": line, "listing": f'{file["listing"]}#L{line}'}


def source_link(source, label, prefix="../downloads/migration/"):
    return link(prefix + quote(source["listing"], safe="/#"), label)


def original_cases(repo, original, listings):
    cpp, python = [], []
    tracked = git(repo, "ls-tree", "-r", "--name-only", REVISION, "tests", "python/destiny/test").splitlines()
    for path in tracked:
        filename = Path(path).name
        if path.startswith("tests/") and path.endswith(".cpp"):
            raw = (original / path).read_text(encoding="utf-8-sig")
            code = re.sub(r"/\*.*?\*/|//[^\n]*", lambda m: " " + "\n" * m[0].count("\n"), raw, flags=re.DOTALL)
            for match in GOOGLE_TEST.finditer(code):
                macro, group, name = match.groups()
                line = code.count("\n", 0, match.start(1)) + 1
                file = listings.add("original", original, path)
                cpp.append({"id": group + "." + name, "macro": macro, "source": reference(file, line)})
        elif path.startswith("python/destiny/test/") and filename.startswith("test_") and path.endswith(".py"):
            tree = ast.parse((original / path).read_bytes(), filename=path)
            module = ".".join(Path(path).with_suffix("").parts[1:])
            for cls in (node for node in tree.body if isinstance(node, ast.ClassDef)):
                for method in cls.body:
                    if isinstance(method, ast.FunctionDef) and method.name.startswith("test"):
                        file = listings.add("original", original, path)
                        python.append({"id": f"{module}.{cls.name}.{method.name}", "class": cls.name,
                                       "method": method.name, "source": reference(file, method.lineno)})
    for label, rows in (("GoogleTest", cpp), ("unittest", python)):
        if not rows or len({row["id"] for row in rows}) != len(rows):
            raise ValueError(f"missing or duplicate frozen {label} identifiers")
    return cpp, python


def current_cases(repo, listings):
    functions = {}
    for path in sorted((repo / "tests/e2e").rglob("cases_*.py")):
        rel = path.relative_to(repo).as_posix()
        tree = ast.parse(path.read_bytes(), filename=rel)
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
                if node.name in functions:
                    raise ValueError(f"duplicate scenario source {node.name}")
                source = reference(listings.add("current", repo, rel), node.lineno)
                functions[node.name] = (path.parent.name, source)
    audit = subprocess.run([sys.executable, str(repo / "tests/e2e/run.py"), "--audit"],
                           cwd=repo, capture_output=True, text=True)
    if audit.returncode:
        raise ValueError(f"acceptance registration failed: {audit.stdout}{audit.stderr}")
    categories = []
    for path in sorted((repo / "roadmaps/test_suite").glob("*.md")):
        cases = []
        surfaces = set()
        roadmap = listings.add("current", repo, path.relative_to(repo).as_posix())
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            match = ROADMAP_ENTRY.fullmatch(line)
            if not match or match[1] not in functions:
                raise ValueError(f"missing or duplicate scenario at {path.name}:{number}")
            name = match[1]
            surface, source = functions.pop(name)
            surfaces.add(surface)
            cases.append({"id": name, "source": source, "roadmap": reference(roadmap, number)})
        if len(surfaces) != 1:
            raise ValueError(f"review setup mapping for {path.name}: {sorted(surfaces)}")
        surface = surfaces.pop()
        setup = listings.add("current", repo, f"tests/e2e/{surface}/README.md")
        categories.append({"id": path.stem, "surface": surface, "setup": reference(setup, 1),
                           "requirements": REQUIREMENTS.get(path.stem, SURFACES[surface][1]), "cases": cases})
    if functions:
        raise ValueError(f"unlisted acceptance scenarios: {', '.join(sorted(functions))}")
    return categories


def write_page(pages, name, lines):
    (pages / (name + ".md")).write_text("\n".join(lines) + "\n", encoding="utf-8")


def contents(names):
    return ["", "```{toctree}", ":hidden:", "", *names, "```", ""]


def write_test_inventory(repo: Path, original_tree: Path, pages: Path, downloads: Path):
    """Write Sphinx navigation, an offline source bundle, and the complete machine-readable catalog."""
    listings = Listings(downloads)
    cpp, python = original_cases(repo, original_tree, listings)
    categories = current_cases(repo, listings)
    count = sum(len(cat["cases"]) for cat in categories)
    source = reference(listings.add("original", original_tree, "tests/CMakeLists.txt"), 1)
    data = {"version": 1, "original_revision": REVISION, "checkout_revision": git(repo, "rev-parse", "HEAD"),
            "counts": {"original_cpp": len(cpp), "original_python": len(python),
                       "acceptance": count, "categories": len(categories)},
            "original": {"cpp": cpp, "python": python}, "acceptance": categories,
            "sources": sorted(listings.files.values(), key=lambda row: (row["tree"], row["path"]))}
    (downloads / "test-suites.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    guide = (Path(__file__).parent / "testing.md").read_text(encoding="utf-8").splitlines()
    guide += ["", "## Frozen monolith inventory", "",
              f"Revision `{REVISION}` contains {len(cpp)} GoogleTest declarations and {len(python)} Python unittest methods. "
              "Their source listings preserve the original bytes' SHA-256 and line numbers. "
              + source_link(source, "Original CMake test registration"), ""]
    original_pages = []
    for suite, records in (("cpp", cpp), ("python", python)):
        files = defaultdict(list)
        for row in records:
            files[row["source"]["path"]].append(row)
        group = "GoogleTest" if suite == "cpp" else "Python unittest"
        page = "tests-original-" + suite
        original_pages.append(page)
        guide.append(f"- [{group} inventory]({page}.md) · {len(records)} tests in {len(files)} source files")
        discovery = [f"# Original {group} cases", "", "Choose a file to find its test identifiers and jump to their declarations.", ""]
        children = []
        for path, rows in sorted(files.items()):
            child = "tests-original-" + path.rsplit(".", 1)[0].replace("/", "-").replace("_", "-").lower()
            children.append(child)
            discovery.append(f"- [{path}]({child}.md) · {len(rows)}")
            body = [f"# {path}", "", f"{len(rows)} test declarations at `{REVISION[:12]}`.", ""]
            for row in rows:
                label = row["id"] if suite == "cpp" else f'{row["class"]}.{row["method"]}'
                body.append("- " + source_link(row["source"], label))
            write_page(pages, child, body)
        write_page(pages, page, discovery + contents(children))
    guide += ["", "## Distributed acceptance inventory", "",
              f"The runner registers {count} cases in {len(categories)} roadmap categories. Each case links to its assertion code in this documentation build. "
              + link("../downloads/migration/test-suites.json", "Download the complete JSON inventory"), ""]
    category_pages = []
    for surface, (heading, _) in SURFACES.items():
        guide += [f"### {heading}", "", "| Category | Cases |", "| --- | ---: |"]
        for cat in (c for c in categories if c["surface"] == surface):
            slug = cat["id"]
            page = "tests-" + slug.replace("_", "-")
            category_pages.append(page)
            guide.append(f'| [{title(slug)}]({page}.md) | {len(cat["cases"])} |')
            cases = cat["cases"]
            body = [f"# {title(slug)}", "", cat["requirements"] + " " + source_link(cat["setup"], "Adapter setup"),
                    "", "```sh", f"python3 tests/e2e/run.py --profile /path/to/disposable-lab.json --category {slug} --report {slug}.json", "```",
                    "", f'{len(cases)} scenarios. Select a behavior to inspect its implementation. ' +
                    source_link(cases[0]["roadmap"], "Roadmap source"), ""]
            for row in cases:
                body.append("- " + source_link(row["source"], title(row["id"].removeprefix("test_"))))
            write_page(pages, page, body)
        guide.append("")
    write_page(pages, "tests", guide + contents(original_pages + category_pages))
