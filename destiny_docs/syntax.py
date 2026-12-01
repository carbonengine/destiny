"""Lexical evidence and byte-preserving, source-only C++ macro adapters."""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Token:
    kind: str
    text: str
    start: int
    end: int


def tokens(data):
    """Recognize tokens without mistaking comments or literals for code."""
    i = 0
    while i < len(data):
        start = i
        if data[i:i + 1].isspace():
            i += 1
            continue
        if data[i:i + 2] == b"//":
            j = data.find(b"\n", i)
            i = len(data) if j < 0 else j
            kind = "comment"
        elif data[i:i + 2] == b"/*":
            j = data.find(b"*/", i + 2)
            i = len(data) if j < 0 else j + 2
            kind = "comment"
        elif (m := re.match(rb'(?:u8|u|U|L)?R"([^ ()\\\t\r\n]{0,16})\(', data[i:])):
            closing = b")" + m[1] + b'"'
            j = data.find(closing, i + m.end())
            i = len(data) if j < 0 else j + len(closing)
            kind = "literal"
        elif (m := re.match(rb"(?:u8|u|U|L)?[\"']", data[i:])):
            quote = data[i + m.end() - 1]
            i += m.end()
            while i < len(data):
                if data[i] == 92:
                    i += 2
                elif data[i] == quote:
                    i += 1
                    break
                else:
                    i += 1
            i = min(i, len(data))
            kind = "literal"
        elif (m := re.match(rb"[A-Za-z_$][A-Za-z_0-9$]*", data[i:])):
            i += m.end()
            kind = "identifier"
        else:
            i += 1
            kind = "punctuation"
        yield Token(kind, data[start:i].decode("utf-8", errors="replace"), start, i)


def directive_ranges(data, lexical):
    ranges = []
    for t in lexical:
        if t.text != "#":
            continue
        line_start = data.rfind(b"\n", 0, t.start) + 1
        if data[line_start:t.start].strip():
            continue
        end = data.find(b"\n", t.end)
        end = len(data) if end < 0 else end + 1
        while data[t.start:end].rstrip(b"\r\n").endswith(b"\\") and end < len(data):
            n = data.find(b"\n", end)
            end = len(data) if n < 0 else n + 1
        ranges.append((t.start, end))
    return ranges


def project(data, known_macros=()):
    """Return same-length parser input and original macro occurrence evidence."""
    lexical = list(tokens(data))
    code = [t for t in lexical if t.kind != "comment"]
    directives = directive_ranges(data, code)
    local_macros = set(known_macros)
    for start, end in directives:
        if m := re.match(rb"#\s*define\s+([A-Za-z_]\w*)", data[start:end]):
            local_macros.add(m[1].decode())
    out = bytearray(data)
    macros, adapters = [], []

    def replace(start, end, text):
        for j in range(start, end):
            if out[j] not in (10, 13):
                out[j] = 32
        out[start:start + len(text)] = text

    for i, t in enumerate(code):
        if t.kind != "identifier" or any(a <= t.start < b for a, b in directives):
            continue
        # tree-sitter-cpp 0.23.4 incorrectly requires an extra declarator after
        # 'template class X<T>;'. Preserve its source type keyword as evidence
        # and parse the remaining explicit-instantiation production.
        if t.text == "template" and i + 1 < len(code) and code[i + 1].text in {"class", "struct"}:
            marker = code[i + 1]
            replace(marker.start, marker.end, b"")
            adapters.append({"adapter": "class_template_instantiation", "start": marker.start, "end": marker.end, "name": marker.text})
        if t.text == "extern" and i + 1 < len(code) and code[i + 1].text == "template":
            replace(t.start, t.end, b"")
            adapters.append({"adapter": "extern_template_marker", "start": t.start, "end": t.end, "name": t.text})
        # C++ grammar recovery for two expression-only operator call forms.
        if t.text == "operator":
            tail = [x.text for x in code[i + 1:i + 4]]
            previous = code[i - 1].text if i else ""
            if tail == ["[", "]", "("] and previous in {">", "."}:
                replace(t.start, code[i + 2].end, b"op")
                adapters.append({"adapter": "operator_call", "start": t.start, "end": code[i + 2].end})
            elif tail[:2] in (["delete", "("], ["new", "("]) and previous in {";", "{", "}", "=", "return"}:
                replace(t.start, code[i + 1].end, b"op")
                adapters.append({"adapter": "operator_call", "start": t.start, "end": code[i + 1].end})
        # An inactive branch can begin with the else half of an if outside
        # the directive. Parse its body independently while retaining the
        # original keyword and conditional context as adapter evidence.
        if t.text == "else":
            preceding = next(((a, b) for a, b in reversed(directives) if b <= t.start), None)
            if preceding and not data[preceding[1]:t.start].strip() and re.match(rb"#\s*(if|ifdef|ifndef|elif|else)\b", data[preceding[0]:preceding[1]]):
                replace(t.start, t.end, b"")
                adapters.append({"adapter": "conditional_else_fragment", "start": t.start, "end": t.end, "name": "else"})
        is_call = i + 1 < len(code) and code[i + 1].text == "("
        modifiers = {"_CRTIMP2", "__cdecl", "APIENTRY", "_STD_BEGIN", "_STD_END"}
        recognized = t.text in local_macros or t.text in modifiers or t.text in {"EXPOSE_TO_BLUE", "ON_BLOCK_EXIT", "TEST", "TEST_F"} or t.text.startswith(("BLUE_", "TYPEDEF_BLUE", "MAP_", "EXPOSURE_", "ASSERT_", "EXPECT_", "CCP_"))
        candidate = (is_call and re.fullmatch(r"[A-Z][A-Z_0-9]+", t.text)) or re.fullmatch(r"Py[A-Za-z0-9]*_[A-Z][A-Z_0-9]+", t.text) or t.text in {"Py_None", "Py_True", "Py_False", "Py_NotImplemented", "Py_Ellipsis"}
        if not recognized and not candidate:
            continue
        end, args, close_index = t.end, [], None
        if is_call:
            level = 0
            arg_start = code[i + 1].end
            for j in range(i + 1, len(code)):
                s = code[j]
                if s.kind == "literal":
                    continue
                if s.text == "(":
                    level += 1
                elif s.text == ")":
                    level -= 1
                    if level == 0:
                        args.append(data[arg_start:s.start].decode().strip())
                        end, close_index = s.end, j
                        break
                elif s.text == "," and level == 1:
                    args.append(data[arg_start:s.start].decode().strip())
                    arg_start = s.end
            if close_index is None:
                continue
        evidence = {"name": t.text, "start": t.start, "end": end, "arguments": args,
                    "resolution": "source_definition" if t.text in local_macros else "recognized_source_form" if recognized else "external_candidate"}
        macros.append(evidence)
        if t.text in modifiers:
            replace(t.start, t.end, b"")
            adapters.append({**evidence, "adapter": "opaque_scope_marker" if t.text.startswith("_STD_") else "declaration_modifier"})
        elif t.text == "CCP_INT64_FORMAT":
            replace(t.start, t.end, b'""')
            adapters.append({**evidence, "adapter": "format_literal"})
        elif t.text in {"BLUE_CLASS", "BLUE_INTERFACE"} and len(args) == 1:
            name_tokens = code[i + 2:close_index]
            if len(name_tokens) == 1 and name_tokens[0].kind == "identifier":
                n = name_tokens[0]
                replace(t.start, n.start, b"class" if t.text == "BLUE_CLASS" else b"struct")
                replace(n.end, end, b"")
                adapters.append({**evidence, "adapter": "blue_type", "declared_name": n.text})
        elif t.text in {"TEST", "TEST_F"} and len(args) == 2:
            replace(t.start, end, b"void t()")
            adapters.append({**evidence, "adapter": "test", "declared_name": ".".join(args)})
        elif t.text.startswith(("EXPOSURE_", "MAP_")):
            replace(t.start, end, b";")
            adapters.append({**evidence, "adapter": "exposure_statement"})
        elif t.text in {"EXPOSE_TO_BLUE", "TYPEDEF_BLUECLASS"}:
            replace(t.start, end, b";")
            adapters.append({**evidence, "adapter": "blue_declaration_marker"})
    # The C++ grammar requires a newline terminator for preprocessor input,
    # although the original last include can legitimately end at EOF. The
    # added byte is explicit and all published source spans are clamped to EOF.
    if directives and directives[-1][1] == len(data) and not data.endswith(b"\n"):
        out.extend(b"\n")
        adapters.append({"adapter": "preprocessor_eof_newline", "start": len(data), "end": len(data)})
    return bytes(out), macros, adapters, lexical


def walk(node, all_children=False):
    yield node
    for child in node.children if all_children else node.named_children:
        yield from walk(child, all_children)


def callable_declarator(node):
    """Follow only the declarator spine, never an initializer's lambda."""
    while node:
        if node.type in {"function_declarator", "abstract_function_declarator"}:
            return node
        node = node.child_by_field_name("declarator")
    return None


def ambiguous_parameters(node):
    """Bare identifier arguments can be type names or direct initializers."""
    fn = callable_declarator(node)
    name = fn.child_by_field_name("declarator") if fn else None
    if not name or name.type not in {"identifier", "qualified_identifier"}:
        return None
    params = fn.child_by_field_name("parameters") if fn else None
    if not params or not params.named_children:
        return None
    if all(p.type == "parameter_declaration" and len(p.named_children) == 1 and p.named_children[0].type in {"type_identifier", "qualified_identifier"} for p in params.named_children):
        return params
    return None


def in_callable_body(node):
    current = node.parent
    while current:
        if current.type in {"class_specifier", "struct_specifier", "union_specifier"}:
            return False
        if current.type in {"function_definition", "lambda_expression"}:
            return True
        current = current.parent
    return False


def key(node, role="node"):
    return f"{node.type}:{node.start_byte}:{node.end_byte}:{role}"
