# Disposable deployment controls

The deployment cases combine a normal serving client with an external operator. The operator creates the conditions for the case. The clients then examine placements, generations, exact replayed receipts, committed frames, route fencing and playable movement.

`ops` can be a process or HTTP channel in any language. The supplied operator uses `kubectl` against explicitly named Agones namespaces and PostgreSQL backup utilities inside the test database pod. Set `DESTINY_E2E_OPERATOR` to a JSON file for that operator and pass both the operator and serving profiles to the runner.

```json
{
  "kubectl": ["kubectl", "--kubeconfig=/path/to/disposable.kubeconfig"],
  "environments": {
    "active": {
      "namespace": "destiny-e2e",
      "manifests": {"current": "/path/to/rendered-current.yaml"},
      "probes": {"matchmaker": "http://matchmaker.in-the-lab:8080/readyz"}
    },
    "restore": {"namespace": "destiny-e2e-restore"},
    "blank": {"namespace": "destiny-e2e-blank", "manifests": {"current": "/path/to/rendered-blank.yaml"}}
  }
}
```

The runner's own `serving` profile identifies the primary client. Its `environments.restore`, `.blank`, `.stable` and `.canary` entries are complete serving profiles for the corresponding disposable deployments. Configure the `stable` namespace as a replica of the production cohort. Restoration trials require the public endpoints of the restored world to be routable independently of the source. Provide the cluster's complete recovery mechanism through hooks when it includes allocator reconciliation, external routing state or more than one database.

| Operator requests | Result used by the cases |
| --- | --- |
| `fleet`, `owner`, `allocations` | Return the environment, reachable serving endpoints and GameServers with identity, eligibility, observed state, node and release. `owner` resolves the advertised placement. `allocations` filters by solar system. |
| `configure`, `revert` | Apply an external policy and return a lease. Revert that lease on cleanup. Supported Agones policies change buffer, floor, ceiling, resource requests or image. Cohort-routing policies use the site's routing control. |
| `deploy`, `undo_deploy`, `rollout_status` | Apply the named rendered manifests, undo a disposable blank installation, or read the progress and failures of the rollout. |
| `restart`, `readiness` | Restart the named role or all workloads. Probe the configured endpoint and return `listening` and `ready`. The gameplay probe must exercise the site's published post-spawn readiness path. |
| `fault`, `fault_target`, `await_fault`, `heal` | Arm a fault and return its lease, report its target, wait for the requested boundary or heal the lease. The bundled operator supports storage and observation outages, temporary volume loss and a worker excluded by the allocation selector. |
| `checkpoint`, `damage_copy`, `restore_point`, `discard_restore` | Return an opaque recovery-point handle, damage a separate copy, restore into the dedicated sandbox, or restore its prior contents. Every restore returns `restored` and an error on refusal. The reference operator uses a consistent database dump, a checksum and one transactional restore. |

Provider-specific barriers include the moment a reservation, handoff, retirement or tick is being committed. A barrier returns only the observed phase and tick or lease. The test independently checks the result using ordinary clients. Configure process hooks by operation, or by operation and fault kind, such as `fault.hold_handoff_confirmation`. A hook reads one raw request and returns one raw JSON value at exit. A hook implementing fault leases must also supply the corresponding wait and heal operations. Other deployment controls cover node loss, exhausted storage, DNS and owner partitions, stalled clocks, session credentials, canary routing and promotion. They require the actual facilities of the target lab.

Use `operations.releases` in the runner profile to identify the real `next`, `stable`, `canary`, `previous`, `incompatible_writer` and deliberately `unpullable` image references. Supply `alternative_resources`, `long_lived_ticks`, `restore_playable_seconds` and `future_resume_margin_ticks` from the deployment and its test configuration. The runner's bounded recovery polling uses `recovery_timeout_seconds`.
