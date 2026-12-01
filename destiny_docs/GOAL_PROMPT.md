# Original Destiny C++ catalog execution prompt

Execute the accepted plan under one native Codex goal, from dependency setup
through final artifact generation and verification. Do not set a token budget.

Adapt the supplied Trinity documentation foundation into a complete,
reproducible extracted reference for original Destiny C++ at revision
`114e89fa584f0e1a81eb0a679aabf41af8870072`. Implement source inventory,
declaration and macro extraction, hierarchical JSON, Markdown and portable
Sphinx HTML, and independent completeness checks. Preserve all written
declarations and conditional variants, existing comments, and source locations.

## Binding decisions

- Catalog original Destiny only: initially 77 C++ source/header files.
- Include private/internal/local declarations and all conditional branches.
- Exclude Python, Rust, local compatibility wrappers and dependency inventories.
- Extract reference facts only; do not author behavior explanations or claim
  compiler resolution, implicit instantiations, macro expansion or proof.
- Derive `destiny_docs` from `trinity_docs`, preserving the supplied starter.
- Preserve all original code, earlier migration evidence and unrelated changes.
- Use a locked documentation environment and checksum-pinned Doxygen 1.18.0.

## Implementation and acceptance

1. Inventory every scoped file and verify pinned source hashes.
2. Traverse source syntax, including conditionals and individual declarators.
   Handle Blue and GoogleTest syntax with source-mapped adapters. Preserve
   macro replacement text once, never manufacture expanded local declarations.
3. Reconcile an independent declarator census and Doxygen XML evidence.
   Reject unaccounted syntax, omitted declarations and ambiguous invented joins.
4. Emit versioned JSON/schema, recursive physical and lexical hierarchy,
   semantic indices, provenance and coverage reports. Preserve all source
   occurrences; relate declaration/definition pairs only when unambiguous.
5. Generate Markdown and searchable HTML from the same catalog, with complete
   entry parity and bundled line-addressable source views.
6. Provide `python -m destiny_docs build`, `check`, and `validate`, and a
   docs-only CI job. Check in JSON/Markdown; deliver HTML/XML as build artifacts.
7. Test independent fixtures, negative omissions, source mappings, actual
   Destiny constructs, deterministic regeneration and detached HTML links.
   Obtain fresh implementation review and fix material findings.

Mark the native goal complete only after actual generation, successful tests,
reproducibility checks and validated deliverables. Record concrete limitations
instead of silently weakening the accepted scope.
