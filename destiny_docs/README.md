# Destiny architecture and source reference

The published guide covers the original monolith, the distributed services, the changes between them, and both test suites. The original C++ catalog describes 77 files at revision `114e89fa584f0e1a81eb0a679aabf41af8870072`. The migration guide and test inventories describe the checkout used to build the site.

- [Browse the Markdown reference](source/reference/index.md)
- [Hierarchical JSON catalog](catalog.json) and [JSON Schema](catalog.schema.json)
- [Coverage](coverage.json), [provenance](manifest.json) and [XML reconciliation](doxygen-evidence.json)
- [Scope and interpretation](source/about.md)
- [Execution prompt](GOAL_PROMPT.md), [plan](PLAN.md) and [execution ledger](PROGRESS.md)
- [Independent review and corrections](REVIEW.md)

## Build and verify

Run the same documentation gate as CI from the repository root on Linux x86_64. The checkout needs the pinned original Git commit. A full checkout includes it.

```sh
./.github/workflows/target/x86_64-unknown-linux-musl/release/ci-docs
```

The runner installs hash-locked dependencies into a private Python 3.12 environment. It verifies the Doxygen archive, runs the documentation tests, checks the tracked catalog, builds the site and validates the delivered bundle.

Open `build/destiny-docs/html/index.html` after building. The entire HTML
directory can be copied elsewhere. It includes source listings, original
source files and downloadable catalog artifacts. Intermediate Doxygen XML
and its XSDs are in `build/destiny-docs/extraction/doxygen/xml`.

`build` updates the generated JSON files and `source/reference` Markdown.
`check` independently rebuilds into temporary storage, rejects stale checked-in
artifacts, and validates a relocated HTML bundle. `validate` checks the saved
catalog and every saved evidence file against fresh source/XML extraction,
generator/toolchain hashes, schema, hierarchy and Markdown. It also checks HTML
links, bundle content hashes, downloadable artifacts and exact original source
bytes. Regeneration of the migration guide and test inventories from the current
checkout verifies the published Markdown, downloads, navigation and search coverage.
The complete review is available offline after the build.

Follow **Review the Destiny migration** on the home page to compare the architecture,
inspect source changes and find runnable test commands. The source-change and
test-suite inventories are available under `html/downloads/migration/`. The
validation report records the number of searchable review pages and verified downloads.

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

Checked-in Markdown uses explicit HTML anchors and immutable GitHub links
to the pinned revision of each file in `include/`, `src/`, and `tests/`. The Sphinx
staging copy converts those anchors to MyST labels and links to bundled source
listings. `bundle-manifest.json` detects changes to the portable HTML files.
Sphinx intermediate doctrees stay outside that bundle.

To update the source snapshot, review the C/C++ inputs at the new revision,
update their hashes and revision in `source-inventory.json` and the revision
pin in `inventory.py`, then regenerate and run the checks.

The adapted Doxygen template and Sphinx configuration are self-contained.
`reuse.json` records the hashes of the Trinity starter files they came from.
