# Session conformance

The invariant and partial-failure categories exercise the public serving interfaces, the manually clocked shadow service, the original Carbon park and live monolith capture. Run them with the main runner and pass each roadmap filename stem in a separate `--category` argument.

`shadow_candidate_http` identifies an isolated shadow step endpoint. The locale case also reads `session_locale_endpoints`, a map of supported host locale names to distinct shadow step URLs. Launch each service and its native host in the named locale. The clock case uses the gameplay adapter's host clock. The held-out comparison uses `legacy_reference` alongside the pinned release captures.

Use `environments.canary` for the scoped serving configuration. Its optional `fixture_channel` selects a deployment adapter in the root `channels` map. The canary case uses the existing serving fixture operations `issue_credential`, `rotate_credential` and `revoke_credential`. A deployment can implement these operations in any language.

## Disposable Kubernetes credential fixture

The included `credential_fixture.py` adapter uses the namespace's actual Carbon credential Secret, stateless Deployments and Agones Fleet. Set `environments.canary.fixture_channel` to `canary_credentials` and add a channel like the following.

```json
{
  "channels": {
    "canary_credentials": {
      "argv": ["python3", "{suite}/sessions/credential_fixture.py", "/private/canary-issuer.json"],
      "timeoutSeconds": 300
    }
  }
}
```

The issuer settings contain the namespaced Kubernetes target. Select an isolated, disposable deployment with enough room for a replacement worker. It needs no inline credential values.

```json
{
  "disposable": true,
  "namespace": "destiny-e2e-canary",
  "kubectl": ["kubectl"],
  "secret": "destiny-secrets",
  "fleet": "destiny-simulation",
  "deployments": ["destiny-matchmaker", "destiny-replication"],
  "timeout_seconds": 120
}
```

The issuer adds a unique principal with the requested `command` or `watch_all` capabilities and rotates its bearer while preserving the principal and instance ID. It rolls the configured Deployments and Fleet and waits for allocatable workers with the new configuration. Existing allocated workers retain their startup credentials. The case creates its match after issuance and changes owner after rotation. Explicit revocation removes the case's credential and restores the Fleet template label. Secret patches use Kubernetes resource versions to preserve concurrent changes to unrelated principals.
