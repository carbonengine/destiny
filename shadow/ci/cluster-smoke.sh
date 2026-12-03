#!/usr/bin/env bash
set -euo pipefail

expected_image_id="${1:?expected tested candidate image ID}"
report="${2:?expected smoke report path}"
namespace=destiny-shadow
job=destiny-role-smoke
kind_image=kindest/node:v1.34.3@sha256:08497ee19eace7b4b5348db5c6a1591d7752b164530a36f855cb0f2bdcbadd48

test -s services/tests/cluster_smoke.py
test "$(docker image inspect -f '{{.Id}}' destiny-services:ci)" = "$expected_image_id"
umask 077
scratch="$(mktemp -d)"
cluster="destiny-ci-${scratch##*.}"
cluster="${cluster,,}"
export KUBECONFIG="$scratch/kubeconfig"
export KIND_EXPERIMENTAL_PROVIDER=docker
export HELM_CONFIG_HOME="$scratch/helm-config"
export HELM_CACHE_HOME="$scratch/helm-cache"
export HELM_DATA_HOME="$scratch/helm-data"

cleanup() {
  local status=$?
  if (( status != 0 )) && [[ -f "$KUBECONFIG" ]]; then
    kubectl --request-timeout=10s -n "$namespace" get pods,pvc,gameservers.agones.dev || true
    kubectl --request-timeout=10s -n "$namespace" get events --sort-by=.lastTimestamp || true
    kubectl --request-timeout=10s -n "$namespace" logs "job/$job" --tail=200 || true
    kubectl --request-timeout=10s -n agones-system get pods || true
  fi
  if [[ -x "$scratch/kind" ]]; then
    "$scratch/kind" delete cluster --name "$cluster" || true
  fi
  rm -rf -- "$scratch"
}
trap cleanup EXIT

download() {
  local url="$1" file="$2" sha="$3"
  curl --proto '=https' --fail --location --silent --show-error --retry 3 \
    --max-time 120 --output "$file" "$url"
  printf '%s  %s\n' "$sha" "$file" | sha256sum --check
}

download https://kind.sigs.k8s.io/dl/v0.31.0/kind-linux-amd64 "$scratch/kind" \
  eb244cbafcc157dff60cf68693c14c9a75c4e6e6fedaf9cd71c58117cb93e3fa
chmod +x "$scratch/kind"
download https://get.helm.sh/helm-v3.19.0-linux-amd64.tar.gz "$scratch/helm.tgz" \
  a7f81ce08007091b86d8bd696eb4d86b8d0f2e1b9f6c714be62f82f96a594496
tar -xzf "$scratch/helm.tgz" -C "$scratch" linux-amd64/helm
download https://codeload.github.com/agones-dev/agones/tar.gz/refs/tags/v1.62.0 "$scratch/agones.tgz" \
  7a8e773f0675f6e33de69dacf3a58246df4ede3f0e2684677261dbc388b751a1
tar -xzf "$scratch/agones.tgz" -C "$scratch" agones-1.62.0/install/helm/agones

"$scratch/kind" create cluster --name "$cluster" --image "$kind_image" \
  --kubeconfig "$KUBECONFIG" --wait 120s
docker tag destiny-services:ci destiny-services:local
"$scratch/kind" load docker-image --name "$cluster" destiny-services:local
kubectl apply -f deploy/overlays/shadow/namespace.yaml
"$scratch/linux-amd64/helm" install agones "$scratch/agones-1.62.0/install/helm/agones" \
  --namespace agones-system --create-namespace --wait --timeout 5m \
  --set "gameservers.namespaces={$namespace}" \
  --set agones.controller.replicas=1,agones.extensions.replicas=1 \
  --set agones.ping.install=false,agones.allocator.install=false
kubectl wait --for=condition=Available apiservice/v1.allocation.agones.dev --timeout=90s

python3 - "$scratch" <<'PY'
import json
import secrets
import sys
import uuid
from pathlib import Path

directory = Path(sys.argv[1])
password = secrets.token_hex(32)
roles = {
    "gameplay": ["place", "resolve", "command"],
    "gameplay2": ["place", "resolve", "command"],
    "resolver": ["resolve"],
    "scheduler": ["relocate", "retire"],
    "replicator": ["watch_all"],
    "gateway": ["resolve", "watch_view"],
}
credentials = [
    {"principal": name, "authorization": secrets.token_hex(32),
     "application_instance_uuid": str(uuid.uuid4()), "capabilities": capabilities}
    for name, capabilities in roles.items()
]
(directory / "password").write_text(password)
(directory / "database-url").write_text(f"postgres://destiny:{password}@destiny-postgres:5432/destiny")
(directory / "credentials.json").write_text(json.dumps(credentials))
PY
kubectl -n "$namespace" create secret generic destiny-secrets \
  --from-file=POSTGRES_PASSWORD="$scratch/password" \
  --from-file=DATABASE_URL="$scratch/database-url" \
  --from-file=credentials.json="$scratch/credentials.json"
kubectl kustomize deploy/overlays/shadow > "$scratch/overlay.yaml"
kubectl apply --server-side --dry-run=server -f "$scratch/overlay.yaml"
kubectl apply --server-side -f "$scratch/overlay.yaml"

kubectl -n "$namespace" rollout status statefulset/destiny-postgres --timeout=240s
kubectl -n "$namespace" wait --for=jsonpath='{.status.phase}'=Bound \
  pvc/postgres-data-destiny-postgres-0 --timeout=30s
kubectl -n "$namespace" rollout status deployment/destiny-matchmaker --timeout=240s
kubectl -n "$namespace" rollout status deployment/destiny-replication --timeout=240s
deadline=$((SECONDS + 240))
until kubectl -n "$namespace" get fleet.agones.dev destiny-simulation -o json \
  | jq -e '(.status.readyReplicas // 0) >= 3' > /dev/null; do
  if (( SECONDS >= deadline )); then
    echo 'The shadow Fleet did not reach three Ready GameServers' >&2
    exit 1
  fi
  sleep 3
done

kubectl -n "$namespace" create configmap "$job" --from-file=services/tests/cluster_smoke.py
kubectl -n "$namespace" apply -f shadow/ci/cluster-smoke.yaml
deadline=$((SECONDS + 390))
while (( SECONDS < deadline )); do
  state="$(kubectl -n "$namespace" get "job/$job" -o json |
    jq -r '.status.conditions[]? | select(.status == "True" and (.type == "Complete" or .type == "Failed")) | .type')"
  case "$state" in
    Complete)
      kubectl -n "$namespace" logs "job/$job" | tee "$report"
      rg -q '^PASS: Blue gRPC and HTTP clients,' "$report"
      bash shadow/ci/acceptance.sh "$namespace" destiny-services:local \
        "$(dirname "$report")/e2e-serving-v1.json"
      exit 0
      ;;
    Failed)
      exit 1
      ;;
  esac
  sleep 3
done
echo 'The Destiny role smoke job did not finish before its deadline' >&2
exit 1
