#!/bin/sh
# Usage: build-curve-observer.sh /path/to/installed-carbon-sdk /path/to/runtime/lib /path/to/output.so
set -eu
sdk=$1
lib=$2
output=$3
src=$(dirname "$0")/curve_observer.cpp
"${CXX:-c++}" -std=c++17 -shared -fPIC -DBLUE_WITH_PYTHON -DCCP_STACKLESS \
    -DCCP_ASSERT_ENABLED=0 '-DCCP_BUILD_FLAVOR=""' -isystem "$sdk/include" \
    -isystem "$sdk/include/python3.12" "$src" -L "$lib" -l:blue.so -o "$output"
