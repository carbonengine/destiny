# Destiny
> Core game world simulation engine for popular spaceship based MMO Eve Online.

The distributed server uses Agones to place interacting groups on one authoritative
Ballpark, Summer to serve the game APIs, and carbon-grpc to connect Blue clients.
The migration pipeline replays monolithic Destiny ticks against the candidate.
[Build and run the services](services/README.md) · [Protobuf API](proto/README.md) · [Shadow comparison](shadow/README.md) · [End-to-end acceptance suite](tests/e2e/README.md)
 
# How to build

Run the Release build and test suite with PowerShell 7.4+, Git, CMake 3.31+
and Ninja.

```powershell
pwsh -NoProfile -File ./tools/Build-Destiny.ps1
```

The script selects the host's Release preset and uses the Carbon toolchain's
link-time optimization. It initializes the pinned vcpkg submodules and reuses
the build directory on subsequent runs. Use `-Preset`, `-BuildDirectory`,
`-Jobs` or `-SkipTests` to configure the same pipeline locally or in CI.

- Linux x64 uses GCC and downloads the pinned Carbon Linux port in
  `build/carbon-linux`. vcpkg also needs the host C/C++ build tools, including
  make, Autotools, `autoconf-archive`, pkg-config, curl, Perl, Python 3 and
  archive utilities. Set `ACLOCAL_PATH` when the Autoconf macros are installed
  in a local directory. The script reuses `VCPKG_DOWNLOADS` and honors a
  configured `X_VCPKG_ASSET_SOURCES`.
- Windows x64 requires a Visual Studio developer shell with MSVC 14.51 and
  Windows SDK 10.0.26100.0.
- macOS x64 and arm64 require the Xcode command-line tools.

The [Original Destiny C++ reference](destiny_docs/README.md) catalogs the pinned
source as hierarchical JSON, Markdown and portable HTML, with source locations
and independently checked declaration coverage.

## Configuring
Configuration is best managed using the presets included in the project. To see the list of available presets, run
the following from the project root:

`cmake --list-presets`

To configure your project with a given preset, run the following from the project root:

`cmake --preset [preset]`

This will build using the default generator as configured by the `CMAKE_GENERATOR` environment variable on the host
machine. The generator can also be explicitly provided during configuration:

`cmake -G [generator] --preset [preset]`

For typical use cases, we recommend the `Ninja Multi-Config` generator.

## Building
After configuration is complete, run the following:

`cmake --build [BUILD_DIRECTORY]`

## 📄 License and Legal Notices

© 2026 CCP Games

This software is provided by CCP Games and does not include or distribute any third-party libraries or frameworks.

Core game world simulation engine for MMOs whose titles start with Eve. 

Trademark Notice: CCP Games is a trademark of CCP ehf.

This project is licensed under the [MIT License](LICENSE.md). Nothing in the [MIT License](LICENSE.md) grants any rights to CCP Games' trademarks or game content.
