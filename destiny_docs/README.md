# Original Destiny C++ reference

This package generates one source-derived reference as hierarchical JSON,
Markdown and searchable HTML. The snapshot covers the 77 original C++ files
at `114e89fa584f0e1a81eb0a679aabf41af8870072`. It includes implementation
locals, parameters, private members, tests, macro forms and inactive branches.

- [Browse the Markdown reference](source/reference/index.md)
- [Hierarchical JSON catalog](catalog.json) and [JSON Schema](catalog.schema.json)
- [Coverage](coverage.json), [provenance](manifest.json) and [XML reconciliation](doxygen-evidence.json)
- [Scope and interpretation](source/about.md)
- [Execution prompt](GOAL_PROMPT.md), [plan](PLAN.md) and [execution ledger](PROGRESS.md)
- [Independent review and corrections](REVIEW.md)

## Build and verify

Run from the repository root on Linux x86_64:

```sh
uv venv --python 3.12 build/destiny-docs/venv
uv pip sync --python build/destiny-docs/venv/bin/python destiny_docs/requirements.lock
build/destiny-docs/venv/bin/python -m destiny_docs.bootstrap
build/destiny-docs/venv/bin/python -m unittest discover -s destiny_docs/tests -v
build/destiny-docs/venv/bin/python -m destiny_docs build
build/destiny-docs/venv/bin/python -m destiny_docs check
build/destiny-docs/venv/bin/python -m destiny_docs validate
```

Open `build/destiny-docs/html/index.html` after building. The entire HTML
directory can be copied elsewhere: it includes source listings, original
source files and downloadable catalog artifacts. Intermediate Doxygen XML
and its XSDs are in `build/destiny-docs/extraction/doxygen/xml`.

`build` updates the generated JSON files and `source/reference` Markdown.
`check` independently rebuilds into temporary storage, rejects stale checked-in
artifacts, and validates a relocated HTML bundle. `validate` checks the saved
catalog and every saved evidence file against fresh source/XML extraction,
generator/toolchain hashes, schema, hierarchy and Markdown. It also checks HTML
links, bundle content hashes, downloadable artifacts and exact original source
bytes. A missing tool, source
drift, unexplained parse error, omitted declarator or broken link fails.

`--output DIRECTORY` changes the build artifact location. `--doxygen PATH`
selects an existing official Doxygen 1.18.0 executable. Automated binary
bootstrap supports Linux x86_64 and verifies the official archive SHA-256;
other hosts must supply Doxygen themselves. Python dependencies are locked
with distribution hashes for Python 3.12. No engine build is required.

## Data contract

`catalog.json` contains a recursive project/directory/file/lexical tree whose
`record_id` leaves and scopes refer to `records`. Every occurrence appears
exactly once in that tree. `indices` provide kind and qualified-name views;
`relationships` retain conservative source-level links. Each record preserves
its original source spelling and byte range. IDs are deterministic for the
same source snapshot, not promises of stability across edits.

`coverage.json` reports the independent per-file declarator census and XML
reconciliation. `manifest.json` binds source bytes, generator/configuration
bytes, dependency versions and Trinity reuse provenance. Empty kind counts
are valid: the current snapshot contains no spelled template declarations.

The source parser uses position-preserving syntax adapters for a small set of
legacy macro forms; every application is recorded in `file_details`. Doxygen
parses that projection and contributes reference IDs. Its classifications never
override source kinds, and generated dependency namespaces are not imported.
Original comments are displayed literally rather than executed as directives.
One bare-identifier declaration cannot be classified without external type
information; it is retained as `ambiguous_declaration`, with no invented
parameters. Direct initializers with visible value arguments record the source
declarations supporting that classification. Python C API macro spellings in
C++ are recorded as external candidates, without importing dependency headers.

Checked-in Markdown uses explicit HTML anchors and links to the original files
in the repository's `include/`, `src/`, and `tests/` directories. The Sphinx
staging copy converts those anchors to MyST labels and links to bundled source
listings. `bundle-manifest.json` detects changes to the portable HTML files.
Sphinx intermediate doctrees stay outside that bundle.

To update the source snapshot, review the C/C++ inputs at the new revision,
update their hashes and revision in `source-inventory.json` and the revision
pin in `inventory.py`, then regenerate and run the checks.

The adapted Doxygen template and Sphinx configuration are self-contained.
`reuse.json` records the hashes of the Trinity starter files they came from.
