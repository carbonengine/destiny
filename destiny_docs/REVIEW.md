# Implementation review and corrections

A fresh reviewer inspected the implementation against `GOAL_PROMPT.md` and
`PLAN.md`. The first review requested changes for eight important findings;
there were no critical findings or declined judgments. Each finding received
a failing regression before its correction.

| Finding | Correction and regression evidence |
| --- | --- |
| Lambda initializers and constructor-style locals appeared as functions | Follow the declarator spine only. Resolve bare-identifier direct initializers using visible value declarations, retain unresolved alternatives explicitly, and exclude invented parameters from the census. `test_initializers_do_not_invent_callables_or_parameters` and original `combine`/`corner` checks. |
| Inactive conditional `else` appeared as a local of type `else` | Record a source-mapped conditional-fragment adapter; reject keyword declaration types. `test_conditional_else_fragment_is_not_a_declaration` and the original Ballpark check. |
| Standalone Markdown used Sphinx-only anchors and source paths | Emit portable explicit HTML anchors and repository-relative source links; convert only the staging copy to MyST labels and bundled source links. Render tests cover both representations. |
| Anonymous missing tokens escaped diagnostics | Inspect all CST children and the root error flag. Record the operator-new and final-include newline adapters. Missing-semicolon and original Partition/StdAfx regressions. |
| Trailing comments were attached to the next declaration | Require a preceding comment to begin on a line without code. `test_inline_comments_do_not_attach_to_next_declaration` and original `mTrackingPtr` regression. |
| Test records contained synthetic token metadata | Use the original macro invocation for the declarator span; omit fabricated return type and parameter metadata. `test_macro_test_metadata_is_original_spelling`. |
| Mixed-case Python C API macro spellings were omitted | Retain mixed-case uppercase-suffix forms and object constants as external candidates. Independent expected counts cover `Py_RETURN_NONE`, tuple/list setters and reference-count forms across all 77 files. |
| Saved validation accepted missing evidence or corrupted bundle contents | Rebuild and compare the entire saved catalog, Markdown, coverage and XML evidence. Validate both indices completely; compare downloadable artifacts and source bytes with canonical content; verify all HTML bundle hashes. Mutation tests cover erased indices, relationships, file details, documentation references, coverage, XML evidence, downloads and source listings. |

The minor packaging finding was also corrected: Sphinx doctrees now live in
the build directory outside the portable HTML bundle.

The original `Triangle triangle(m_a, m_c, m_d);` in `src/BoxShape.cpp:26`
remains an explicit `ambiguous_declaration`: its argument names require
information outside that file to classify. Its spelling, location, enclosing
scope and alternatives are preserved without invented parameter records.

The final review disposition is implemented and regression-tested. The original
review was not represented as an approval; a second review was not requested.
