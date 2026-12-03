# Review the Destiny migration

The original reference describes the C++ and Blue server at `{{revision}}`. The migration guide describes the source in this documentation build. Both can be read offline, including the code changes and individual test definitions.

1. Follow one tick from input to the observer in [Architecture](architecture.md). It identifies where game authority lives before and after the migration.
2. Use [Behavior and source changes](differences.md) to review the invariants, the additional failure cases and the patch for each affected file.
3. Open [Test suites](tests.md) to go from a historical unit test or a roadmap scenario to its exact source and execution prerequisites. The [original C++ reference](../reference/index.md) indexes the engine declarations.

```{toctree}
:maxdepth: 1

architecture
differences
tests
```
