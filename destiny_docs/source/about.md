# Reading the original C++ catalog

The source snapshot is original Destiny at
`114e89fa584f0e1a81eb0a679aabf41af8870072`. Every catalog occurrence has
original byte coordinates, a source hash, and a link to the bundled source.
The catalog covers headers, implementation files and C++ tests. The migration
guide documents the service architecture, the source changes and the tests
for both implementations.

The JSON tree preserves directories, files and lexical containment. Indices
provide alternative views by declaration kind and qualified source name.
Declarations and definitions retain separate occurrence IDs. A relationship
is added when their written signatures identify one declaration and one
definition unambiguously; this is not compiler type resolution.

All conditional branches are retained. Conditions show the original directive
and preceding alternatives; they are not evaluated for a platform. Include
guards remain visible. A declaration in disabled code is still documented.

Blue class/interface forms and GoogleTest test forms receive explicitly
recorded syntax adapters. These adapters preserve original byte positions.
Their spelling and operands remain in the catalog; dependency-generated
members are not fabricated. Opaque CRT scope markers are recorded without
guessing their expansion. An external macro candidate is a source spelling,
not proof that a dependency defines it as a macro.

Mixed-case Python C API macro spellings in C++ are included as external
candidates. A source declaration that can be either a function declaration or
a direct initializer remains `ambiguous_declaration` when its argument names
cannot be resolved from visible source values. It retains the complete spelling
and does not fabricate parameter declarations. A classified direct initializer
records the visible value declarations used as evidence.

Additional recorded adapters cover legacy operator calls, conditional `else`
fragments and an EOF newline required by the parser after a final include.
The appended newline does not change any original byte position; published
source ranges end at the original EOF. Missing punctuation and parser recovery
are checked across named and anonymous tokens and cause generation to fail.

Macro replacement text is retained at the definition. Invocations refer to
possible source definitions without choosing a preprocessor configuration.
Locals that would be introduced by expansion are not invented.

The catalog displays original comments and declarations literally, including
historical statements and TODOs. The migration guide explains behavior and
links each implementation to its source.

Completeness means that every scoped file and every occurrence in the
independent declaration census has a catalog entry and a rendered anchor.
Unhandled parser errors fail generation. Doxygen XML is separately validated
against its emitted schemas and reconciled with source records. Its generated
external namespaces and warnings about declarations hidden inside Blue macros
are retained with explicit reasons. This does not claim compiler-resolved or
behavioral completeness.

The documentation reuses the supplied Trinity Doxygen/Sphinx/Breathe/MyST
foundation. Human-readable pages and machine-readable data are generated
together. The HTML bundle includes original source files and source listings,
so its links continue to work after download.
