#!/usr/bin/env bash
set -euo pipefail

namespace="${1:?expected test namespace}"
image="${2:?expected image already loaded into the test cluster}"
report="${3:?expected output JSON path}"
shift 3
names=("$@")
if (( ${#names[@]} == 0 )); then
  names=(
    test_a_command_id_one_byte_short_or_long_returns_invalid_argument_and_a_valid_16_byte_id_succeeds
    test_a_spawn_receipt_names_the_requested_command_the_actual_ball_lifetime_and_the_authority_that_committed_it
    test_repeating_a_committed_spawn_after_its_ball_was_removed_returns_the_original_receipt_without_respawning_it
    test_the_commit_tick_on_a_visible_ship_spawn_receipt_is_the_first_tick_that_contains_its_new_lifetime
    test_a_gameplay_caller_without_scheduler_permission_cannot_relocate_or_retire_an_empty_or_live_match
    test_a_resolve_only_caller_can_read_an_existing_route_but_cannot_create_bindings_or_submit_commands
  )
fi

umask 077
scratch="$(mktemp -d)"
k=(kubectl --namespace "$namespace")
pod=""
cleanup() {
  if [[ -n "$pod" ]]; then
    "${k[@]}" delete "$pod" --ignore-not-found --wait=false >&2 || true
  fi
  rm -rf -- "$scratch"
}
trap cleanup EXIT

pod="$(kubectl set image --local -f shadow/ci/acceptance-pod.yaml "probe=$image" -o yaml |
       "${k[@]}" create -f - -o name)"
"${k[@]}" wait --for=condition=Ready "$pod" --timeout=90s
"${k[@]}" exec "$pod" -- mkdir -p /tmp/suite
tar --exclude=__pycache__ -czf - tests/e2e roadmaps/test_suite proto shadow/ci/acceptance-probe.py |
  "${k[@]}" exec -i "$pod" -- tar -xzf - -C /tmp/suite

failed=0
for name in "${names[@]}"; do
  [[ "$name" =~ ^test_[a-z0-9_]+$ ]] || { echo "Invalid test name $name" >&2; exit 2; }
  # Retiring a match releases its GameServer asynchronously. Wait for fresh capacity for each case.
  deadline=$((SECONDS + 120))
  until [[ "$("${k[@]}" get gameservers.agones.dev -l agones.dev/fleet=destiny-simulation \
      -o 'jsonpath={.items[?(@.status.state=="Ready")].metadata.name}')" != "" ]]; do
    if (( SECONDS >= deadline )); then
      echo "No Ready GameServer became available before $name" >&2
      exit 1
    fi
    sleep 2
  done
  if ! "${k[@]}" exec "$pod" -- /opt/destiny-native/bin/destiny-native --python \
      /tmp/suite/shadow/ci/acceptance-probe.py --name "$name" --report "/tmp/$name.json"; then
    failed=1
  fi
  "${k[@]}" exec "$pod" -- cat "/tmp/$name.json" > "$scratch/$name.json"
done

python3 - "$scratch" "$report" "${names[@]}" <<'PY'
import json
import sys
from pathlib import Path

source, report, *names = sys.argv[1:]
results = {}
for name in names:
    data = json.loads((Path(source) / (name + ".json")).read_bytes())["results"]
    if set(data) != {name} or name in results:
        raise SystemExit(f"Unexpected result set for {name}")
    results.update(data)
Path(report).write_text(json.dumps({"version": 1, "results": results}, indent=2) + "\n")
if any(item["status"] != "pass" for item in results.values()):
    raise SystemExit(1)
PY
exit "$failed"
