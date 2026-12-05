"""Fail-closed checks on inputs, occurrence census, hierarchy and output."""
from collections import Counter, defaultdict


def validate_extraction(result):
    if result["diagnostics"]:
        raise ValueError("unhandled source syntax: " + str(result["diagnostics"][:3]))
    actual = Counter(r["coverage_key"] for r in result["records"])
    expected = set(result["census"])
    missing, extra = expected - actual.keys(), actual.keys() - expected
    duplicates = [k for k, count in actual.items() if count != 1]
    if missing or extra or duplicates:
        raise ValueError(f"declaration census mismatch: missing={sorted(missing)}, extra={sorted(extra)}, duplicates={duplicates}")


def validate_structure(catalog):
    records = catalog["records"]
    by_id = {r["id"]: r for r in records}
    if len(by_id) != len(records):
        raise ValueError("duplicate occurrence ID")
    files = {f["path"] for f in catalog["files"]}
    for r in records:
        if r["source"]["path"] not in files:
            raise ValueError("record outside inventory: " + r["id"])
        if r["parent_id"] is not None:
            if r["parent_id"] not in by_id:
                raise ValueError("unknown parent: " + r["id"])
            parent = by_id[r["parent_id"]]
            if parent["source"]["path"] != r["source"]["path"]:
                raise ValueError("cross-file lexical parent")
        seen, current = set(), r
        while current["parent_id"]:
            if current["id"] in seen:
                raise ValueError("cyclic lexical hierarchy")
            seen.add(current["id"])
            current = by_id[current["parent_id"]]
    visited, tree_files = [], []

    def visit(node, parent=None):
        if "record_id" in node:
            ident = node["record_id"]
            if ident not in by_id or by_id[ident]["parent_id"] != parent:
                raise ValueError("hierarchy disagrees with record parent")
            visited.append(ident)
            parent = ident
        if node["kind"] == "file":
            tree_files.append(node["path"])
        for child in node["children"]:
            visit(child, parent)

    visit(catalog["tree"])
    if Counter(visited) != Counter(by_id.keys()) or Counter(tree_files) != Counter(files):
        raise ValueError("hierarchy does not cover every occurrence/file exactly once")
    for index, field in (("by_kind", "kind"), ("by_qualified_name", "qualified_name")):
        expected = defaultdict(list)
        for r in records:
            expected[r[field]].append(r["id"])
        if catalog["indices"][index] != dict(expected):
            raise ValueError(index + " index mismatch")
    for relation in catalog["relationships"]:
        if relation["from"] not in by_id or any(t not in by_id for t in relation.get("targets", [])):
            raise ValueError("unresolved internal relationship")
