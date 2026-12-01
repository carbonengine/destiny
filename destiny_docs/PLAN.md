# Original Destiny C++ Catalog — accepted implementation plan

Spec: `GOAL_PROMPT.md` and the accepted plan in this Codex chat.

- [x] Task 1: lock tooling, preserve Trinity provenance and inventory 77 files.
- [x] Task 2: implement source extraction, macro adapters and independent census.
- [x] Task 3: reconcile Doxygen XML and emit validated hierarchical JSON.
- [x] Task 4: render Markdown, Sphinx HTML and portable source listings.
- [x] Task 5: prove completeness/reproducibility, add CI and review deliverables.

Public tooling interface: `python -m destiny_docs {build,check,validate}`.
Canonical artifacts: catalog, JSON Schema, coverage and manifest JSON plus
generated Markdown in `source/reference`. Build artifacts: XML and HTML in
`build/destiny-docs`. Extraction and rendering do not require an engine build.

Review focus: individual multi-declarators; declarations versus macro body
patterns; inactive preprocessor branches; original byte locations through
syntax adapters; source links in detached HTML; source-only versus compiler
claims; input/output drift; all catalog entries represented in rendered docs.
