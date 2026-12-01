# Execution ledger — plan: destiny_docs/PLAN.md

Native goal created before all implementation/setup actions.

Pre-flight: source extraction produces occurrence records and an independent
census; catalog consumes both; renderer consumes catalog; validation reconciles
inventory, census, catalog and rendered anchors.

Ruling: implement in the existing `destiny-rs-dev` checkout, confined to the new
documentation package and docs CI. The user approved preserving the supplied
untracked Trinity starter and current changes; a second checkout would omit
that input. No runtime source or existing changes will be staged or reset.

Ruling: use this checked-in ledger and checklist rather than skill scripts
requiring commit-shaped tasks. The accepted plan does not request commits;
tests and a final independent review supply the execution evidence.

Task 1: complete — Python 3.12 environment locked with distribution hashes;
official Doxygen 1.18.0 archive verified; original Trinity files hashed and
preserved; all 77 original C++ file hashes match the pinned inventory.

Task 2: complete — source and census tests observed RED then GREEN. All 77
files parse with no unhandled errors or unexplained census differences.
Additional regressions cover legacy modifiers/operator expressions, exact
callable metadata, multiple initializers and macro conditional context.

Task 3: complete — 130 XML files validate against emitted XSDs; 1,087 XML
records join source occurrences without ambiguous joins. Two generated
external namespaces are explicitly excluded. Ten ExposeToBlue warnings are
accounted for by exact source definitions whose declarations are macro forms.

Ruling: keep raw XML classification distinct from source classification.
Doxygen calls some Blue invocations functions; their source records stay
macro forms. Treating them as compiler declarations would invent entities.

Task 4: first full Sphinx build caught a short RST title underline; corrected
the authored heading before repeating the warning-as-error build.

Final review: a fresh reviewer requested changes for eight important fidelity
and validation findings. Added failing regressions, then corrected declaration
classification, conditional fragments, missing-token detection, comment
attachment, test source spans, C API macro candidates, standalone Markdown
navigation, and full saved-output/bundle validation. See `REVIEW.md` for each
finding and its disposition. Sphinx doctrees were also moved out of the bundle.

Ruling: retain the single unresolved bare-identifier declaration as explicit
source ambiguity. Resolving external member/type semantics would exceed the
accepted source-only scope; reporting invented parameter declarations would
be inaccurate. Visible value arguments support the remaining direct-initializer
classifications, with their source evidence recorded.

Tasks 4–5: complete. The final documentation suite passed all 36 tests.
`python -m destiny_docs build`, `check` and `validate` all exited successfully.
The generated catalog contains 6,896 source occurrences from all 77 pinned
files; JSON Schema, independent census, 130 XML files, 6,896 Markdown/HTML
anchors and 64,245 local HTML links passed validation. A clean build reproduced
all saved JSON and Markdown byte-for-byte. The relocated HTML bundle passed
link, content-hash, download and original-source-byte checks. All five supplied
Trinity files retain their original hashes. No absolute host paths appear in
the four generated JSON artifacts.

Documentation-only CI is installed in `.github/workflows/destiny-docs.yml`;
its commands have been run locally. The remote workflow has not been run.
Machine-readable verification reports are in
`build/destiny-docs/validation.json` and `build/destiny-docs/check.json`.
The native goal is ready for completion after these verified deliverables.
