"""Doxygen XML is supplementary documentation evidence, never the census."""
from collections import defaultdict
from pathlib import Path
import re
import subprocess

from lxml import etree as ET

from .inventory import DOCS, ROOT

KINDS = {
    "class": {"class"}, "struct": {"struct"}, "union": {"union"}, "namespace": {"namespace"},
    "function": {"function", "method", "constructor", "destructor", "operator", "test"},
    "variable": {"variable", "field", "local"}, "typedef": {"typedef", "alias"},
    "enum": {"enum"}, "define": {"macro_definition"}, "friend": {"friend"},
    "enumvalue": {"enumerator"},
}


def run_doxygen(work, extractions, executable=None):
    work = Path(work).resolve()
    projection = work / "projection"
    projection.mkdir(parents=True, exist_ok=True)
    for path, extracted in extractions.items():
        p = projection / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(extracted["projection"])
    executable = Path(executable or ROOT / "build/destiny-docs/tools/doxygen-1.18.0/bin/doxygen").resolve()
    if not executable.is_file():
        raise ValueError("Doxygen missing. Run: python -m destiny_docs.bootstrap")
    version = subprocess.run([str(executable), "--version"], capture_output=True, text=True, check=True).stdout.strip()
    if not version.startswith("1.18.0"):
        raise ValueError("Doxygen version mismatch: " + version)
    template = (DOCS / "Doxyfile.in").read_text()
    overrides = {
        "PROJECT_NAME": '"Original Destiny"', "PROJECT_NUMBER": '"114e89f"',
        "OUTPUT_DIRECTORY": '"../doxygen"', "INPUT": " ".join('"' + p + '"' for p in sorted(extractions)), "EXAMPLE_PATH": "",
        "GENERATE_HTML": "NO", "GENERATE_XML": "YES", "GENERATE_LATEX": "NO",
        "EXTRACT_ALL": "YES", "EXTRACT_PRIVATE": "YES", "EXTRACT_PRIV_VIRTUAL": "YES",
        "EXTRACT_STATIC": "YES", "EXTRACT_ANON_NSPACES": "YES", "EXTRACT_LOCAL_CLASSES": "YES",
        "HIDE_UNDOC_MEMBERS": "NO", "HIDE_UNDOC_CLASSES": "NO", "INTERNAL_DOCS": "YES",
        "ENABLE_PREPROCESSING": "NO", "MACRO_EXPANSION": "NO", "SKIP_FUNCTION_MACROS": "NO",
        "INHERIT_DOCS": "NO", "STRIP_FROM_PATH": '"."', "XML_PROGRAMLISTING": "YES",
        "QUIET": "YES", "WARN_LOGFILE": '"../warnings.log"', "WARN_IF_UNDOCUMENTED": "NO",
    }
    for name, value in overrides.items():
        template, count = re.subn(r"(?m)^" + name + r"\s*=.*(?:\\\n[^\n]*)*", lambda _: f"{name} = {value}", template)
        if count != 1:
            raise ValueError("expected one Doxyfile setting: " + name)
    if re.search(r"@[A-Z_]+@", template):
        raise ValueError("unexpanded Doxygen template variable")
    config = work / "Doxyfile"
    config.write_text(template)
    done = subprocess.run([str(executable), str(config)], cwd=projection, capture_output=True, text=True)
    (work / "doxygen.log").write_text(done.stdout + done.stderr)
    if done.returncode:
        raise ValueError("Doxygen failed: " + (done.stdout + done.stderr)[-2000:])
    return work / "doxygen/xml"


def reconcile_xml(directory, records):
    directory = Path(directory)
    parser = ET.XMLParser(resolve_entities=False, no_network=True)
    index = ET.parse(str(directory / "index.xml"), parser)
    expected = [x.get("refid") + ".xml" for x in index.getroot().findall("compound")]
    if any(Path(name).name != name or not (directory / name).is_file() for name in expected):
        raise ValueError("missing indexed Doxygen compound")
    by_file = defaultdict(list)
    for r in records:
        by_file[r["source"]["path"]].append(r)
    matched, unmatched, ambiguous, evidence, seen = 0, [], [], [], set()
    joined = {}
    for filename in sorted(expected):
        document = ET.parse(str(directory / filename), parser)
        nodes = document.findall(".//compounddef") + document.findall(".//memberdef") + document.findall(".//enumvalue")
        for node in nodes:
            kind = node.get("kind", "enumvalue" if node.tag == "enumvalue" else "")
            if kind not in KINDS:
                continue
            refid = node.get("id")
            if refid in seen:
                continue
            seen.add(refid)
            location = node.find("location")
            if location is None:
                location = node.getparent().find("location")
            name = node.findtext("name") or node.findtext("compoundname") or ""
            path = location.get("file", "") if location is not None else ""
            line = int(location.get("line", "0")) if location is not None else 0
            path = path.removeprefix("./")
            def same_name(r):
                names = [r["name"], r["qualified_name"], r["name"].split("::")[-1]]
                return any(re.sub(r"\s+", "", value) == re.sub(r"\s+", "", name) for value in names) or r["kind"] == "test" or (r["kind"] == "namespace" and name.startswith("anonymous_namespace{"))
            candidates = [r for r in by_file[path] if r["kind"] in KINDS[kind] and r["source"]["line"] <= line <= r["source"]["end_line"] and same_name(r)]
            row = {"refid": refid, "kind": kind, "name": name, "path": path, "line": line}
            if kind == "enumvalue":
                parent_id = joined.get(node.getparent().get("id"))
                candidates = [r for r in by_file[path] if r["kind"] == "enumerator" and r["parent_id"] == parent_id and same_name(r)]
            if not candidates and kind in {"function", "variable"}:
                candidates = [r for r in by_file[path] if r["kind"] in {"macro_use", "friend"} and r["source"]["line"] == line and same_name(r)]
                if candidates:
                    row["match_mode"] = "source_form_not_xml_kind"
            if len(candidates) == 1:
                r = candidates[0]
                r.setdefault("documentation_refs", []).append(refid)
                row["record_id"] = r["id"]
                joined[refid] = r["id"]
                matched += 1
            elif candidates:
                row["candidates"] = [r["id"] for r in candidates]
                ambiguous.append(row)
            else:
                row["reason"] = "external_generated_namespace" if kind == "namespace" and path == "[generated]" else "no_unique_source_spelling_match"
                unmatched.append(row)
            evidence.append(row)
    for r in records:
        if "documentation_refs" in r:
            r["documentation_refs"] = sorted(set(r["documentation_refs"]))
    return {"indexed_compounds": len(expected), "matched": matched, "unmatched": unmatched,
            "ambiguous": ambiguous, "evidence": evidence,
            "notice": "XML parses a recorded syntax projection. Source CST and macro evidence define catalog coverage; XML does not establish compiler semantics."}


def validate_xml(directory):
    directory = Path(directory)
    parser = ET.XMLParser(resolve_entities=False, no_network=True)
    schemas = {"doxygen": "compound.xsd", "doxygenindex": "index.xsd", "doxyfile": "doxyfile.xsd"}
    compiled = {name: ET.XMLSchema(ET.parse(str(directory / filename), parser)) for name, filename in schemas.items()}
    count = 0
    for path in sorted(directory.glob("*.xml")):
        tree = ET.parse(str(path), parser)
        schema = compiled.get(tree.getroot().tag)
        if schema is None:
            raise ValueError("unknown Doxygen XML root: " + path.name)
        schema.assertValid(tree)
        count += 1
    return count
