"""Independent declaration-bearing CST census, separate from record emission."""
from .syntax import ambiguous_parameters, in_callable_body, key, walk

DECLARATORS = {"declaration", "field_declaration", "type_definition", "function_definition"}
SINGLE = {
    "namespace_definition", "class_specifier", "struct_specifier", "union_specifier",
    "enum_specifier", "enumerator", "alias_declaration", "using_declaration",
    "namespace_alias_definition", "template_declaration", "template_instantiation",
    "type_parameter_declaration", "variadic_type_parameter_declaration",
    "optional_type_parameter_declaration", "template_template_parameter_declaration",
    "parameter_declaration", "optional_parameter_declaration", "variadic_parameter_declaration",
    "preproc_def", "preproc_function_def", "preproc_include", "preproc_call",
    "friend_declaration", "static_assert_declaration", "lambda_expression",
    "structured_binding_declarator", "concept_definition", "linkage_specification",
}


def census(root, macros):
    expected = set()
    ambiguous = [p for n in walk(root) if n.type == "declaration" and in_callable_body(n)
                 for d in n.children_by_field_name("declarator") if (p := ambiguous_parameters(d))]
    for node in walk(root):
        if any(p.start_byte <= node.start_byte and node.end_byte <= p.end_byte for p in ambiguous):
            continue
        if node.type in SINGLE:
            expected.add(key(node))
        if node.type in DECLARATORS:
            for d in node.children_by_field_name("declarator"):
                expected.add(key(d, "declarator"))
        if node.type in {"for_range_loop", "condition_clause"}:
            if d := node.child_by_field_name("declarator"):
                expected.add(key(d, "binding"))
    expected.update(f"macro:{m['start']}:{m['end']}" for m in macros)
    return sorted(expected)
