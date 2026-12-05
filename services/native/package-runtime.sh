#!/bin/bash
set -euo pipefail

if [[ $# != 2 ]]; then
    echo "Usage: $0 CMAKE_BUILD_DIR OUTPUT_DIR" >&2
    exit 2
fi

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
build=$(realpath "$1")
output=$(realpath -m "$2")
deps=${DESTINY_NATIVE_DEPENDENCY_DIR:-$build/vcpkg_installed/x64-linux-release}
if [[ ! -x "$deps/tools/carbon-exefile/exefile" || ! -f "$build/_destiny.so" ]]; then
    echo 'Build the Linux x64 Release target and its Carbon dependencies before packaging.' >&2
    exit 1
fi

install -d "$output"/{bin,lib,licenses,python,tools/carbon-exefile}
install -m 644 "$here/../../LICENSE.md" "$output/licenses/Destiny.md"
install -m 755 "$here/destiny-native" "$output/bin/destiny-native"
install -m 644 "$here/driver.py" "$output/bin/driver.py"
install -m 755 "$deps/tools/carbon-exefile/exefile" "$output/tools/carbon-exefile/exefile"
install -m 755 "$build/_destiny.so" "$output/lib/_destiny.so"
patchelf --set-rpath '$ORIGIN' "$output/lib/_destiny.so"

for library in "$deps"/lib/*.so*; do
    case $(basename -- "$library") in
        libgtest*|libgmock*) continue ;;
    esac
    cp -a -- "$library" "$output/lib/"
done
cp -a -- "$deps/bin/"*.so "$output/bin/"
tar -C "$deps" --exclude=__pycache__ --exclude='lib/python3.12/test' \
    --exclude='lib/python3.12/site-packages' -cf - lib/python3.12 bin/python \
    | tar -C "$output" -xf -
tar -C "$here/../../python" --exclude=__pycache__ --exclude=destiny/test -cf - destiny \
    | tar -C "$output/python" -xf -

shopt -s nullglob
for notice in "$deps"/share/*/copyright; do
    port=$(basename -- "$(dirname -- "$notice")")
    install -D -m 644 "$notice" "$output/licenses/$port/copyright"
done

vcpkg_root=$(sed -n 's/^Z_VCPKG_ROOT_DIR:INTERNAL=//p' "$build/CMakeCache.txt")
for notice in "$vcpkg_root"/buildtrees/{carbon-*,greenlet}/src/*.clean/LICENSE*; do
    [[ -f $notice ]] || continue
    relative=${notice#"$vcpkg_root/buildtrees/"}
    install -D -m 644 "$notice" "$output/licenses/${relative%%/*}/$(basename -- "$notice")"
done
