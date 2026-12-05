"""One canonical occurrence catalog with recursive and indexed views."""
from collections import defaultdict
from pathlib import PurePosixPath

from .inventory import REVISION, digest, json_bytes


def assemble(files, extractions):
    records = [r for f in files for r in extractions[f["path"]]["records"]]
    tree = {"kind": "project", "name": "Original Destiny", "children": []}
    directories = {".": tree}
    nodes = {r["id"]: {"record_id": r["id"], "kind": r["kind"], "name": r["name"], "children": []} for r in records}
    for f in files:
        path = PurePosixPath(f["path"])
        parent = tree
        for i in range(1, len(path.parts)):
            d = "/".join(path.parts[:i])
            if d not in directories:
                directories[d] = {"kind": "directory", "name": path.parts[i - 1], "children": []}
                parent["children"].append(directories[d])
            parent = directories[d]
        file_node = {"kind": "file", "name": path.name, "path": f["path"], "children": []}
        parent["children"].append(file_node)
        for r in extractions[f["path"]]["records"]:
            parent_node = nodes[r["parent_id"]] if r["parent_id"] else file_node
            parent_node["children"].append(nodes[r["id"]])
    by_kind, by_name = defaultdict(list), defaultdict(list)
    for r in records:
        by_kind[r["kind"]].append(r["id"])
        by_name[r["qualified_name"]].append(r["id"])
    relationships = []
    callable_groups = defaultdict(list)
    for r in records:
        if isinstance(r.get("parameters"), list) and r["kind"] != "test":
            # A lexical join, not type equivalence. File-local spellings never
            # acquire cross-translation-unit links.
            local = r["source"]["path"] if "static" in r.get("qualifiers", []) or "<anonymous" in r["qualified_name"] else ""
            signature = (r["qualified_name"], r.get("type", ""), tuple(p["type"] for p in r["parameters"]), r.get("callable_suffix", ""), local)
            callable_groups[signature].append(r)
    for group in callable_groups.values():
        declarations = [r for r in group if r.get("role") == "declaration"]
        definitions = [r for r in group if r.get("role") == "definition"]
        if len(declarations) == len(definitions) == 1:
            relationships.append({"kind": "declaration_definition", "from": declarations[0]["id"], "targets": [definitions[0]["id"]], "resolution": "unique_written_signature"})
    file_paths = {f["path"] for f in files}
    for r in records:
        if r["kind"] == "include":
            name = r["name"].strip('"<>')
            choices = [str(PurePosixPath(r["source"]["path"]).parent / name), "include/" + name, "src/" + name]
            targets = sorted(set(choices) & file_paths)
            relationships.append({"kind": "include", "from": r["id"], "spelling": r["name"], "target_files": targets, "resolution": "unique_source_path" if len(targets) == 1 else "unresolved"})
        if r["kind"] == "macro_use":
            definitions = [x["id"] for x in records if x["kind"] == "macro_definition" and x["name"] == r["name"]]
            if definitions:
                relationships.append({"kind": "macro_definition_candidates", "from": r["id"], "targets": definitions, "resolution": "unevaluated_conditions"})
    return {"schema_version": "1.0.0", "project": "Original Destiny", "source_revision": REVISION,
            "scope": "all written C/C++ declarations and recognized macro source forms; no compiler expansion or behavioral analysis",
            "source_manifest_sha256": digest(json_bytes(files)), "files": files,
            "records": records, "tree": tree, "indices": {"by_kind": dict(sorted(by_kind.items())), "by_qualified_name": dict(sorted(by_name.items()))},
            "relationships": relationships}
