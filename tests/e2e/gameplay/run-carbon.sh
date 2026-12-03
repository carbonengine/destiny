#!/bin/sh
# Launch with an installed Linux Carbon runtime or a complete compatible rootfs.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ -n "${DESTINY_E2E_CARBON_ROOTFS:-}" ]; then
    set -- bwrap --die-with-parent --ro-bind "$DESTINY_E2E_CARBON_ROOTFS" / \
        --dev /dev --proc /proc --tmpfs /tmp --ro-bind "$here" /mnt --chdir /mnt
    if [ -n "${DESTINY_E2E_CURVE_OBSERVER:-}" ]; then
        set -- "$@" --ro-bind "$DESTINY_E2E_CURVE_OBSERVER" /tmp/curve-observer.so \
            --setenv DESTINY_E2E_CURVE_OBSERVER /tmp/curve-observer.so
    fi
    exec "$@" /bin/sh -c 'exec /opt/destiny-native/bin/destiny-native --python /mnt/carbon_adapter.py 3>&1 1>&2'
fi
exec "${DESTINY_E2E_CARBON:-/opt/destiny-native/bin/destiny-native}" \
    --python "$here/carbon_adapter.py" 3>&1 1>&2
