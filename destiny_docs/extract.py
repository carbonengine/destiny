"""Extract source-spelled declarations without compiler expansion."""
import hashlib
import re
from bisect import bisect_right

from tree_sitter import Language, Parser
import tree_sitter_cpp

from .census import census
from .syntax import ambiguous_parameters, callable_declarator, key, project, walk

LANGUAGE = Language(tree_sitter_cpp.language())
TYPE_KINDS = {"class_specifier": "class", "struct_specifier": "struct", "union_specifier": "union", "enum_specifier": "enum", "namespace_definition": "namespace"}
PARAM_KINDS = {"parameter_declaration", "optional_parameter_declaration", "variadic_parameter_declaration"}
TEMPLATE_PARAMS = {"type_parameter_declaration", "variadic_type_parameter_declaration", "optional_type_parameter_declaration", "template_template_parameter_declaration"}
SIMPLE_KINDS = {"alias_declaration": "alias", "using_declaration": "using", "namespace_alias_definition": "namespace_alias", "template_instantiation": "explicit_instantiation", "friend_declaration": "friend", "static_assert_declaration": "static_assert", "concept_definition": "concept", "structured_binding_declarator": "structured_binding"}


def extract_source(path, data, known_macros=()):
    projected, macros, adapters, lexical = project(data, known_macros)
    root = Parser(LANGUAGE).parse(projected).root_node
    records, diagnostics, condition_regions = [], [], []
    starts = [0] + [i + 1 for i, c in enumerate(data) if c == 10]
    sha = hashlib.sha256(data).hexdigest()
    comments = [t for t in lexical if t.kind == "comment"]
    adapted_types = {a["start"]: a for a in adapters if a["adapter"] in {"blue_type", "test"}}

    def text(node):
        return data[node.start_byte:node.end_byte].decode("utf-8") if node else ""

    def location(start, end):
        start, end = min(start, len(data)), min(end, len(data))
        return {"path": path, "start_byte": start, "end_byte": end,
                "line": bisect_right(starts, start), "end_line": bisect_right(starts, max(start, end - 1)),
                "column": start - starts[bisect_right(starts, start) - 1] + 1, "sha256": sha}

    def name_of(d):
        if d is None:
            return ""
        if d.type == "operator_cast":
            return text(d).split("(", 1)[0].strip()
        if d.type in {"identifier", "field_identifier", "type_identifier", "qualified_identifier", "operator_name", "destructor_name", "structured_binding_declarator"}:
            return text(d)
        child = d.child_by_field_name("declarator") or d.child_by_field_name("name")
        if child:
            return name_of(child)
        for child in d.named_children:
            if child.type != "comment":
                value = name_of(child)
                if value:
                    return value
        return ""

    def parameter_info(p):
        declarator = p.child_by_field_name("declarator")
        name = name_of(declarator)
        default = p.child_by_field_name("default_value")
        end = default.start_byte if default else p.end_byte
        raw = data[p.start_byte:end].rstrip().rstrip(b"=").rstrip()
        if declarator and name:
            leaf = next((x for x in walk(declarator) if x.type in {"identifier", "field_identifier"} and text(x) == name), None)
            if leaf:
                offset = leaf.start_byte - p.start_byte
                raw = raw[:offset] + raw[offset + leaf.end_byte - leaf.start_byte:]
        return {"name": name, "type": re.sub(r"\s+", " ", raw.decode()).strip(), "default": text(default), "spelling": text(p)}

    def attached(node):
        result, pos = [], node.start_byte
        before = [c for c in comments if c.end <= pos]
        for c in reversed(before):
            gap = data[c.end:pos]
            if gap.strip() or gap.count(b"\n") > 2:
                break
            line_start = data.rfind(b"\n", 0, c.start) + 1
            if data[line_start:c.start].strip():
                break
            result.insert(0, {"text": c.text, "source": location(c.start, c.end)})
            pos = c.start
        after = next((c for c in comments if c.start >= node.end_byte), None)
        if after and not data[node.end_byte:after.start].strip() and b"\n" not in data[node.end_byte:after.start]:
            result.append({"text": after.text, "source": location(after.start, after.end)})
        return result

    def emit(kind, name, node, parent, scope, access, conditions, coverage_key=None, statement=None, **extra):
        statement = statement or node
        cov = coverage_key or key(node)
        identity = "s-" + hashlib.sha256(f"{path}\0{kind}\0{cov}".encode()).hexdigest()[:24]
        body = statement.child_by_field_name("body")
        signature_end = body.start_byte if body else statement.end_byte
        signature = data[statement.start_byte:signature_end].decode().strip()
        qualified = name if "::" in name else "::".join([*scope, name])
        rec = {"id": identity, "kind": kind, "name": name, "qualified_name": qualified,
               "parent_id": parent, "access": access, "conditions": conditions,
               "source": location(node.start_byte, node.end_byte),
               "spelling": text(node), "signature": signature,
               "comments": attached(statement), "coverage_key": cov, **extra}
        records.append(rec)
        return rec

    def visit(n, parent=None, scope=(), access=None, conditions=(), in_type=False, in_function=False):
        t = n.type
        conditions = list(conditions)
        if t == "call_expression":
            inner = n.child_by_field_name("function")
            if inner and inner.type == "call_expression":
                target = inner.child_by_field_name("function")
                args = inner.child_by_field_name("arguments")
                if target and target.type == "primitive_type" and args and any(c.type == "pointer_expression" for c in args.named_children):
                    diagnostics.append({"kind": "ambiguous_function_pointer_syntax", "source": location(n.start_byte, n.end_byte), "text": text(n)})
        if t in {"preproc_if", "preproc_ifdef"}:
            previous, branch = [], n
            while branch:
                condition_node = branch.child_by_field_name("condition") or branch.child_by_field_name("name")
                directive = next((c.type for c in branch.children if c.type.startswith("#")), "#else")
                label = (directive + " " + text(condition_node)).strip()
                context = {"directive": label, "line": branch.start_point.row + 1, "previous_branches": previous.copy()}
                alternative = branch.child_by_field_name("alternative")
                condition_regions.append((branch.start_byte, alternative.start_byte if alternative else branch.end_byte, conditions + [context]))
                for child in branch.named_children:
                    if child != alternative and child != condition_node:
                        visit(child, parent, scope, access, conditions + [context], in_type, in_function)
                previous.append(label)
                branch = alternative
            return
        if t in TYPE_KINDS:
            a = adapted_types.get(n.start_byte)
            name = a["declared_name"] if a else text(n.child_by_field_name("name"))
            name = name or f"<anonymous {TYPE_KINDS[t]}@{n.start_point.row + 1}:{n.start_point.column + 1}>"
            r = emit(TYPE_KINDS[t], name, n, parent, scope, access, conditions,
                     source_form=a["name"] if a else t,
                     role="definition" if n.child_by_field_name("body") else "forward_or_elaborated",
                     bases=[text(x) for x in n.named_children if x.type == "base_class_clause"])
            default = "unspecified" if a else "private" if t == "class_specifier" else "public" if t in {"struct_specifier", "union_specifier"} else None
            for child in n.named_children:
                if child.type in {"field_declaration_list", "declaration_list", "enumerator_list"}:
                    visit(child, r["id"], (*scope, name), default, conditions, t != "namespace_definition", False)
            return
        if t == "template_declaration":
            parameters = n.child_by_field_name("parameters")
            r = emit("template", "<template>", n, parent, scope, access, conditions, template_parameters=text(parameters))
            for child in n.named_children:
                visit(child, r["id"], scope, access, conditions, in_type, in_function)
            return
        if t == "linkage_specification":
            r = emit("linkage", "extern " + text(n.child_by_field_name("value")), n, parent, scope, access, conditions)
            for child in n.named_children:
                visit(child, r["id"], scope, access, conditions, in_type, in_function)
            return
        if t in {"field_declaration_list", "declaration_list", "compound_statement", "translation_unit"}:
            current_access = access
            for child in n.named_children:
                if child.type == "access_specifier":
                    current_access = text(child)
                else:
                    visit(child, parent, scope, current_access, conditions, in_type, in_function)
            return
        if t in {"declaration", "field_declaration", "type_definition", "function_definition"}:
            declarators = n.children_by_field_name("declarator")
            for child in n.named_children:
                if child not in declarators and child.type in TYPE_KINDS:
                    visit(child, parent, scope, access, conditions, in_type, in_function)
            for d in declarators:
                a = adapted_types.get(n.start_byte)
                name = a["declared_name"] if a and a["adapter"] == "test" else name_of(d)
                fn = callable_declarator(d)
                fn_name = fn.child_by_field_name("declarator") if fn else None
                pointer_variable = bool(fn_name and fn_name.type == "parenthesized_declarator" and any(x.type in {"pointer_declarator", "reference_declarator"} for x in walk(fn_name)))
                is_fn = (fn is not None and not pointer_variable) or t == "function_definition"
                uncertain = ambiguous_parameters(d) if in_function and t == "declaration" else None
                value_evidence = []
                if uncertain:
                    ancestors, ancestor = {parent}, parent
                    while ancestor:
                        ancestor = next(r["parent_id"] for r in records if r["id"] == ancestor)
                        ancestors.add(ancestor)
                    arguments = {text(p.child_by_field_name("type")) for p in uncertain.named_children}
                    value_evidence = [r["id"] for r in records if r["name"] in arguments and r["parent_id"] in ancestors and r["kind"] in {"local", "parameter", "field", "variable", "enumerator"}]
                    is_fn = False
                kind = "typedef" if t == "type_definition" else "test" if a and a["adapter"] == "test" else "function" if is_fn else "field" if in_type and not in_function else "local" if in_function else "variable"
                if uncertain and not value_evidence:
                    kind = "ambiguous_declaration"
                if kind == "function" and (in_type or "::" in name):
                    kind = "method"
                if is_fn and "operator" in name:
                    kind = "operator"
                elif is_fn and name.split("::")[-1].startswith("~"):
                    kind = "destructor"
                elif is_fn and not n.child_by_field_name("type"):
                    kind = "constructor"
                target = n if t == "function_definition" else d
                initializer = d.child_by_field_name("value")
                if uncertain and value_evidence:
                    initializer = uncertain
                if not initializer:
                    next_declarator = next((x for x in declarators if x.start_byte > d.start_byte), None)
                    initializer = next((x for x in n.children_by_field_name("default_value") if x.start_byte > d.end_byte and (not next_declarator or x.start_byte < next_declarator.start_byte)), None)
                params = fn.child_by_field_name("parameters") if fn else None
                suffix = data[params.end_byte:fn.end_byte].decode().strip() if params else ""
                prefix = data[n.start_byte:d.start_byte].decode()
                qualifiers = re.findall(r"\b(?:const|volatile|static|constexpr|consteval|inline|virtual|explicit|noexcept|override|final|extern|mutable)\b", prefix + " " + suffix)
                r = emit(kind, name or "<unnamed>", target, parent, scope, access, conditions,
                         coverage_key=key(d, "declarator"), statement=n, type=text(n.child_by_field_name("type")),
                         initializer=text(initializer), qualifiers=qualifiers,
                         role="definition" if t == "function_definition" else "declaration",
                         declarator_source=location(d.start_byte, d.end_byte))
                if uncertain:
                    r["parenthesized_spelling"] = text(uncertain)
                    r["classification"] = "direct_initializer_with_visible_value_argument" if value_evidence else "function_or_direct_initializer_unresolved"
                    r["value_declaration_evidence"] = value_evidence
                if kind == "test":
                    for field in ("type", "initializer", "qualifiers"):
                        r.pop(field)
                    r["source_form"] = a["name"]
                    r["declarator_source"] = location(a["start"], a["end"])
                if is_fn and kind != "test":
                    r["parameters"] = [parameter_info(p) for p in params.named_children if p.type in PARAM_KINDS] if params else []
                    r["callable_suffix"] = suffix
                if r.get("type") in {"else", "return", "break", "continue", "case", "goto", "throw"}:
                    diagnostics.append({"kind": "invalid_declaration_type", "source": r["source"], "text": r["type"]})
                for child in d.named_children:
                    if uncertain and child == uncertain:
                        continue
                    visit(child, r["id"], (*scope, name), access, conditions, False, is_fn or in_function)
                if t == "function_definition" and (body := n.child_by_field_name("body")):
                    visit(body, r["id"], (*scope, name), None, conditions, False, True)
            return
        if t in PARAM_KINDS or t in TEMPLATE_PARAMS:
            d = n.child_by_field_name("declarator") or n.child_by_field_name("name")
            name = name_of(d)
            if t in TEMPLATE_PARAMS and not name:
                name = next((text(c) for c in n.named_children if c.type == "type_identifier"), "")
            r = emit("template_parameter" if t in TEMPLATE_PARAMS or n.parent.type == "template_parameter_list" else "parameter", name or "<unnamed>", n, parent, scope, access, conditions, type=text(n.child_by_field_name("type")), default=text(n.child_by_field_name("default_value") or n.child_by_field_name("default_type")))
            for c in n.named_children:
                visit(c, r["id"], scope, access, conditions, False, in_function)
            return
        if t == "enumerator":
            emit("enumerator", text(n.child_by_field_name("name")), n, parent, scope, access, conditions, initializer=text(n.child_by_field_name("value")))
            return
        if t in {"preproc_def", "preproc_function_def"}:
            emit("macro_definition", text(n.child_by_field_name("name")), n, parent, scope, access, conditions,
                 parameters=text(n.child_by_field_name("parameters")), replacement=text(n.child_by_field_name("value")))
            return
        if t in {"preproc_include", "preproc_call"}:
            directive = text(n.child_by_field_name("directive"))
            argument = text(n.child_by_field_name("path") or n.child_by_field_name("argument"))
            emit("include" if t == "preproc_include" else "macro_undef" if directive == "#undef" else "directive", argument.strip(), n, parent, scope, access, conditions, directive=directive)
            return
        if t in SIMPLE_KINDS:
            name = text(n.child_by_field_name("name")) or text(n.child_by_field_name("declarator"))
            if not name:
                name = re.sub(r"^\s*(using|friend)\s+|;\s*$", "", text(n)).strip()
            if t == "friend_declaration":
                function = next((x for x in walk(n) if x.type == "function_declarator"), None)
                name = name_of(function) if function else re.sub(r"^(class|struct)\s+", "", name)
            r = emit(SIMPLE_KINDS[t], name, n, parent, scope, access, conditions)
            for child in n.named_children:
                visit(child, r["id"], scope, access, conditions, in_type, in_function)
            return
        if t == "lambda_expression":
            name = f"<lambda@{n.start_point.row + 1}:{n.start_point.column + 1}>"
            r = emit("lambda", name, n, parent, scope, access, conditions)
            for child in n.named_children:
                visit(child, r["id"], (*scope, name), None, conditions, False, True)
            return
        if t in {"for_range_loop", "condition_clause"} and (d := n.child_by_field_name("declarator")):
            emit("local", name_of(d), d, parent, scope, access, conditions, coverage_key=key(d, "binding"), statement=n, type=text(n.child_by_field_name("type")))
        for child in n.named_children:
            visit(child, parent, scope, access, conditions, in_type, in_function)

    visit(root)
    for m in macros:
        parents = [r for r in records if r["source"]["start_byte"] <= m["start"] and m["end"] <= r["source"]["end_byte"]]
        owner = min(parents, key=lambda r: r["source"]["end_byte"] - r["source"]["start_byte"], default=None)
        cov = f"macro:{m['start']}:{m['end']}"
        records.append({"id": "s-" + hashlib.sha256(f"{path}\0macro_use\0{cov}".encode()).hexdigest()[:24],
                        "kind": "macro_use", "name": m["name"], "qualified_name": m["name"],
                        "parent_id": owner["id"] if owner else None, "access": None,
                        "conditions": max((c for a, b, c in condition_regions if a <= m["start"] < b), key=len, default=[]), "source": location(m["start"], m["end"]),
                        "spelling": data[m["start"]:m["end"]].decode(), "signature": data[m["start"]:m["end"]].decode(),
                        "comments": [], "coverage_key": cov, "arguments": m["arguments"], "resolution": m["resolution"]})
    scope_markers = [a for a in adapters if a["adapter"] == "opaque_scope_marker"]
    for r in records:
        preceding = [a["name"] for a in scope_markers if a["start"] < r["source"]["start_byte"]]
        if preceding and preceding[-1] == "_STD_BEGIN":
            r["opaque_scope"] = "_STD_BEGIN (unexpanded)"
    for node in walk(root, all_children=True):
        if node.type == "ERROR" or node.is_missing:
            diagnostics.append({"kind": "missing_token" if node.is_missing else "syntax_error", "source": location(node.start_byte, node.end_byte), "text": text(node)[:300]})
    if root.has_error and not diagnostics:
        diagnostics.append({"kind": "parser_recovery", "source": location(0, len(data)), "text": "CST contains an error not exposed as a child node"})
    return {"records": sorted(records, key=lambda r: (r["source"]["start_byte"], r["kind"], r["id"])),
            "diagnostics": diagnostics, "census": census(root, macros), "adapters": adapters,
            "comments": [{"text": c.text, "source": location(c.start, c.end)} for c in comments],
            "projection": projected}
