#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
case "$1" in
    candidate)
        runtime=${DESTINY_E2E_LEGACY:-/opt/destiny-native/bin/destiny-native}
        image=${DESTINY_E2E_LEGACY_IMAGE:-}
        ;;
    reference)
        runtime=${DESTINY_E2E_LEGACY_REFERENCE:-}
        image=${DESTINY_E2E_LEGACY_REFERENCE_IMAGE:-}
        ;;
    *) exit 2 ;;
esac
if [ -n "$image" ]; then
    exec docker run --rm -i --network=none --volume "$here:/acceptance:ro" \
        "$image" --python /acceptance/carbon_adapter.py
fi
if [ -z "$runtime" ] || [ ! -x "$runtime" ]; then
    while IFS= read -r request; do
        printf '%s\n' '{"error":{"code":"UNSUPPORTED_CAPABILITY","message":"Configure the packaged candidate or released Carbon runtime for this channel"}}'
    done
    exit 0
fi
exec "$runtime" --python "$here/carbon_adapter.py"
