"""Reproducible inventory → syntax/XML → JSON → Markdown/HTML pipeline."""
from collections import Counter
import importlib.metadata
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

import jsonschema

from .catalog import assemble
from .doxygen import reconcile_xml, run_doxygen, validate_xml
from .extract import extract_source
from .inventory import DOCS, ROOT, REVISION, SOURCE_INVENTORY, digest, inventory_sources, json_bytes, original_tree
from .render import render_markdown, stage_markdown, validate_html, validate_markdown, write_source_views
from .syntax import directive_ranges, tokens
from .validation import validate_extraction, validate_structure
from .review import stage_review, validate_review

ARTIFACTS = ("catalog.json", "coverage.json", "manifest.json", "doxygen-evidence.json")
PACKAGES = ("sphinx", "breathe", "myst-parser", "sphinx-rtd-theme", "tree-sitter", "tree-sitter-cpp", "jsonschema", "lxml")


def compare_artifacts(old, new):
    def snapshot(directory):
        directory = Path(directory)
        paths = [directory / name for name in ARTIFACTS if (directory / name).is_file()]
        paths += list((directory / "source/reference").rglob("*.md"))
        return {p.relative_to(directory).as_posix(): digest(p.read_bytes()) for p in paths}
    a, b = snapshot(old), snapshot(new)
    changed = sorted(p for p in a.keys() | b.keys() if a.get(p) != b.get(p))
    if changed:
        raise ValueError("stale generated artifacts: " + ", ".join(changed[:20]))


def bundle_hashes(output):
    output = Path(output)
    return {p.relative_to(output).as_posix(): digest(p.read_bytes()) for p in sorted(output.rglob("*"))
            if p.is_file() and p != output / "bundle-manifest.json"}


def seal_bundle(output):
    (Path(output) / "bundle-manifest.json").write_bytes(json_bytes(bundle_hashes(output)))


def validate_bundle(output, artifacts, sources, catalog=None, *, report=None):
    output, artifacts = Path(output), Path(artifacts)
    if json.loads((output / "bundle-manifest.json").read_text()) != bundle_hashes(output):
        raise ValueError("portable HTML bundle content drift")
    for name in (*ARTIFACTS, "catalog.schema.json"):
        expected = (DOCS if name == "catalog.schema.json" else artifacts) / name
        if (output / "downloads" / name).read_bytes() != expected.read_bytes():
            raise ValueError("bundled download differs from canonical artifact: " + name)
    with tempfile.TemporaryDirectory(prefix="destiny-source-views-") as tmp:
        expected = Path(tmp)
        write_source_views(sources, expected)
        expected_hashes = bundle_hashes(expected / "_source")
        if bundle_hashes(output / "_source") != expected_hashes:
            raise ValueError("bundled original source or listing differs from pinned bytes")
    current = validate_review(output)
    if report is not None:
        report["migration_review"] = current
    return validate_html(output, catalog)


def inputs():
    files = inventory_sources()
    sources = {f["path"]: (original_tree() / f["path"]).read_bytes() for f in files}
    known_macros = set()
    for data in sources.values():
        lexical = list(tokens(data))
        for start, end in directive_ranges(data, lexical):
            if m := re.match(rb"#\s*define\s+(\w+)", data[start:end]):
                known_macros.add(m[1].decode())
    extractions = {path: extract_source(path, data, known_macros) for path, data in sources.items()}
    return files, sources, extractions


def generator_manifest(files):
    paths = list(DOCS.glob("*.py")) + [SOURCE_INVENTORY]
    paths.extend(DOCS / name for name in ("requirements.lock", "catalog.schema.json", "Doxyfile.in",
                                          "source/conf.py", "source/index.rst", "source/about.md", "reuse.json"))
    paths.extend(path for path in (DOCS / "migration").rglob("*") if path.suffix in {".py", ".md"})
    return {"schema_version": "1.0.0", "source_revision": REVISION,
            "source_manifest_sha256": digest(json_bytes(files)), "files": files,
            "generator_files": {p.relative_to(DOCS).as_posix(): digest(p.read_bytes()) for p in sorted(paths)},
            "python": ".".join(map(str, sys.version_info[:2])),
            "packages": {p: importlib.metadata.version(p) for p in PACKAGES},
            "doxygen": "1.18.0", "trinity_reuse": json.loads((DOCS / "reuse.json").read_text())}


def audit_doxygen_warnings(work, records):
    warning_path = work / "warnings.log"
    warnings = []
    for line in warning_path.read_text().splitlines() if warning_path.exists() else []:
        normalized = line.replace(str(work / "projection") + "/", "")
        match = re.match(r"(.+?):(\d+): warning: documented symbol '(.+)' was not declared or defined\.", normalized)
        if match:
            path, number, spelling = match.groups()
            candidates = [r["id"] for r in records if r["source"]["path"] == path and r["source"]["line"] == int(number) and "ExposeToBlue" in r["name"]]
            if len(candidates) == 1 and "ExposeToBlue" in spelling:
                warnings.append({"message": normalized, "reason": "definition_present_but_declaration_is_an_unexpanded_EXPOSE_TO_BLUE_macro", "record_id": candidates[0]})
                continue
        raise ValueError("unaccounted Doxygen warning: " + normalized)
    log = (work / "doxygen.log").read_text()
    if "warning:" in log.lower() or "error:" in log.lower():
        raise ValueError("Doxygen process diagnostic: " + log[-2000:])
    return warnings


def generate(work, artifacts, doxygen=None, html=True):
    work, artifacts = Path(work).resolve(), Path(artifacts).resolve()
    work.mkdir(parents=True, exist_ok=True)
    artifacts.mkdir(parents=True, exist_ok=True)
    files, sources, extracted = inputs()
    diagnostics = {p: e["diagnostics"] for p, e in extracted.items() if e["diagnostics"]}
    (work / "syntax-diagnostics.json").write_bytes(json_bytes(diagnostics))
    for e in extracted.values():
        validate_extraction(e)
    catalog = assemble(files, extracted)
    xml = run_doxygen(work / "extraction", extracted, doxygen)
    xml_count = validate_xml(xml)
    evidence = reconcile_xml(xml, catalog["records"])
    unaccounted = [r for r in evidence["unmatched"] if r["reason"] != "external_generated_namespace"]
    if unaccounted:
        (work / "unaccounted-xml.json").write_bytes(json_bytes(unaccounted))
        raise ValueError("unaccounted XML declarations; see " + str(work / "unaccounted-xml.json"))
    evidence["warnings"] = audit_doxygen_warnings(work / "extraction", catalog["records"])
    evidence["validated_xml_files"] = xml_count
    catalog["file_details"] = {p: {"comments": e["comments"], "adapters": e["adapters"], "projection_sha256": digest(e["projection"])} for p, e in extracted.items()}
    validate_structure(catalog)
    jsonschema.Draft202012Validator(json.loads((DOCS / "catalog.schema.json").read_text())).validate(catalog)
    coverage = {"schema_version": "1.0.0", "status": "COMPLETE_SOURCE_CATALOG", "source_files": len(files),
                "occurrences": len(catalog["records"]), "source_revision": REVISION,
                "counts_by_kind": dict(sorted(Counter(r["kind"] for r in catalog["records"]).items())),
                "files": [{"path": f["path"], "expected_occurrences": len(extracted[f["path"]]["census"]), "emitted_occurrences": len(extracted[f["path"]]["records"]), "census_sha256": digest(json_bytes(extracted[f["path"]]["census"])), "unhandled_syntax": 0} for f in files],
                "missing_occurrences": 0, "unhandled_syntax": 0, "unaccounted_xml_declarations": 0,
                "xml_documentation_matches": evidence["matched"], "xml_ambiguous_matches": len(evidence["ambiguous"]),
                "xml_external_namespaces": len(evidence["unmatched"]), "accounted_doxygen_warnings": len(evidence["warnings"]),
                "compiler_resolved": False, "behavioral_completeness_claimed": False,
                "notice": "Completeness is relative to the pinned source grammar/declarator census and recorded adapters. No preprocessor configuration, dependency expansion or type resolution is implied."}
    for absent_kind in ("template", "template_parameter", "explicit_instantiation", "union", "concept"):
        coverage["counts_by_kind"].setdefault(absent_kind, 0)
    values = {"catalog.json": catalog, "coverage.json": coverage, "manifest.json": generator_manifest(files), "doxygen-evidence.json": evidence}
    for name, value in values.items():
        (artifacts / name).write_bytes(json_bytes(value))
    reference = artifacts / "source/reference"
    # Only this package's generated directory is replaced; authored files and
    # original code are never deleted by the generator.
    if reference.exists():
        shutil.rmtree(reference)
    render_markdown(catalog, reference)
    markdown_count = validate_markdown(catalog, reference)
    report = {"source_files": len(files), "occurrences": len(catalog["records"]), "markdown_anchors": markdown_count, "xml_files_validated": xml_count, "schema_valid": True, "source_census_complete": True}
    if html:
        stage = work / "sphinx-source"
        if stage.exists():
            shutil.rmtree(stage)
        stage.mkdir()
        for name in ("conf.py", "index.rst", "about.md"):
            shutil.copyfile(DOCS / "source" / name, stage / name)
        stage_markdown(catalog, reference, stage / "reference")
        review_assets = work / "review-downloads"
        if review_assets.exists():
            shutil.rmtree(review_assets)
        stage_review(stage / "migration", review_assets)
        output = work / "html"
        if output.exists():
            shutil.rmtree(output)
        command = [sys.executable, "-m", "sphinx", "-b", "html", "-d", str(work / "doctrees"), "-E", "-n", "-W", "--keep-going", "-D", "breathe_projects.destiny=" + str(xml), str(stage), str(output)]
        build = subprocess.run(command, capture_output=True, text=True)
        (work / "sphinx.log").write_text(build.stdout + build.stderr)
        if build.returncode:
            raise ValueError("Sphinx failed; see " + str(work / "sphinx.log") + "\n" + build.stderr[-1600:])
        write_source_views(sources, output)
        downloads = output / "downloads"
        downloads.mkdir()
        for name in ARTIFACTS:
            shutil.copyfile(artifacts / name, downloads / name)
        shutil.copyfile(DOCS / "catalog.schema.json", downloads / "catalog.schema.json")
        shutil.copytree(review_assets, downloads / "migration")
        seal_bundle(output)
        report["html_local_links_validated"] = validate_bundle(output, artifacts, sources, catalog, report=report)
        report["bundle_contents_verified"] = True
    (work / "validation.json").write_bytes(json_bytes(report))
    return report


def validate_saved(artifacts=DOCS, output=None, doxygen=None):
    artifacts = Path(artifacts)
    # Rebuild *all* saved evidence, including XML references, indices,
    # relationships, comments, coverage and Markdown. Record-only comparison
    # silently accepted missing non-record portions of the deliverable.
    with tempfile.TemporaryDirectory(prefix="destiny-catalog-validate-") as tmp:
        root = Path(tmp)
        report = generate(root / "build", root / "artifacts", doxygen, html=False)
        compare_artifacts(artifacts, root / "artifacts")
    catalog = json.loads((artifacts / "catalog.json").read_text())
    if output:
        sources = {f["path"]: (original_tree() / f["path"]).read_bytes() for f in catalog["files"]}
        report["html_local_links_validated"] = validate_bundle(output, artifacts, sources, catalog, report=report)
        report["bundle_contents_verified"] = True
    return report


def check(work, doxygen=None):
    work = Path(work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="destiny-catalog-check-") as tmp:
        root = Path(tmp)
        report = generate(root / "build", root / "artifacts", doxygen)
        compare_artifacts(DOCS, root / "artifacts")
        # A fresh HTML bundle is moved outside both the checkout and its build
        # location before link validation: no working-tree source links survive.
        shutil.move(str(root / "build/html"), root / "detached-html")
        catalog = json.loads((root / "artifacts/catalog.json").read_text())
        sources = {f["path"]: (original_tree() / f["path"]).read_bytes() for f in catalog["files"]}
        report["detached_html_links_validated"] = validate_bundle(root / "detached-html", root / "artifacts", sources, catalog, report=report)
        report["deterministic_artifacts"] = True
    (work / "check.json").write_bytes(json_bytes(report))
    return report
