from .control import (
    FENCED,
    TRANSIENT,
    admit,
    assert_one,
    cases,
    denied,
    expect,
    playable,
    refkey,
    resolved,
    resumed,
    reroute,
    uncertain,
)


def unbound(s, key):
    expect("NOT_FOUND", s.resolve, key)


def existing(s, p, ship):
    assert s.resolve("fleet")["authority"] == p["authority"]
    playable(s, p, ship)


def test_cold_start_with_delayed_storage_never_advertises_a_match_until_a_real_command_can_be_committed(
    s, ops
):
    with ops.fault("storage"):
        ops.run("restart", role="matchmaker")
        denied(s.place, "cold", timeout=3)
        denied(s.resolve, "cold", timeout=3)
    p = ops.eventually(lambda: s.place("cold"))
    playable(s, p, s.spawn(p, 71, "cold", speedFraction=1)["ball"])


def test_starting_the_match_service_before_capacity_is_ready_leaves_new_affinities_unbound_until_allocation_can_succeed(
    s, ops
):
    with ops.fault("no_ready_capacity"):
        ops.run("restart", role="matchmaker")
        ops.eventually(lambda: ops.run("readiness", role="matchmaker")["listening"])
        denied(s.place, "waiting", timeout=3)
        unbound(s, "waiting")
    p = ops.eventually(lambda: s.place("waiting"))
    assert s.resolve("waiting") == p
    playable(s, p, s.spawn(p, 72, "waiting", speedFraction=1)["ball"])


def test_a_worker_with_an_unreachable_advertised_command_endpoint_never_yields_a_successful_player_placement(
    s, ops
):
    with ops.fault("unreachable_advertised_endpoint", role="simulation"):
        denied(s.place, "bad-route", timeout=3)
        unbound(s, "bad-route")
    p = ops.eventually(lambda: s.place("bad-route"))
    playable(s, p, s.spawn(p, 91, "bad-route", speedFraction=1)["ball"])


def test_a_missing_serving_credential_prevents_anonymous_play_and_valid_provisioning_restores_authenticated_play(
    s, ops
):
    with ops.fault("missing_serving_credentials"):
        denied(
            s.place,
            "uncredentialed",
            identity={},
            timeout=2,
            codes=FENCED | {"PERMISSION_DENIED", "UNAUTHENTICATED"},
        )
    p = ops.eventually(lambda: s.place("uncredentialed"))
    req = s.spawn_request(p, 71, "uncredentialed", speedFraction=1)
    expect({"PERMISSION_DENIED", "UNAUTHENTICATED"}, s.apply, p, req, identity={})
    r = s.apply(p, req)
    playable(s, p, r["ball"])


def test_a_misconfigured_observation_endpoint_cannot_pass_a_readiness_check_that_requires_a_visible_post_spawn_tick(
    s, ops
):
    with ops.fault("unreachable_advertised_endpoint", role="replication"):
        started = uncertain(s.place, "probe", timeout=3)
        if started:
            ball = s.spawn(started, 91, "probe")["ball"]
            denied(s.snapshot, started, ball, timeout=2)
        assert ops.run("readiness", role="gameplay")["ready"] is False
    p = ops.eventually(lambda: s.place("repaired"))
    ball = s.spawn(p, 71, "repaired", speedFraction=1)["ball"]
    playable(s, p, ball)
    assert ops.run("readiness", role="gameplay")["ready"] is True


def test_losing_the_allocation_service_prevents_new_independent_matches_while_already_placed_clients_continue_playing(
    s, ops
):
    p, _, r = admit(s)
    with ops.fault("allocation_api"):
        denied(s.place, "independent", timeout=3)
        unbound(s, "independent")
        existing(s, p, r["ball"])
    new = ops.eventually(lambda: s.place("independent"))
    assert new["authority"]["matchId"] != p["authority"]["matchId"]


def test_temporary_name_resolution_failure_during_placement_can_be_retried_without_creating_a_second_match(
    s, ops
):
    with ops.fault("allocation_dns"):
        denied(s.place, "dns", timeout=3)
        unbound(s, "dns")
    p = ops.eventually(lambda: s.place("dns"))
    assert s.place("dns") == s.resolve("dns") == p
    records = ops.run("allocations", system=s.system)
    assert [row["worker"] for row in records] == [
        ops.run("owner", authority=p["authority"])["worker"]
    ]
    playable(s, p, s.spawn(p, 92, "dns", speedFraction=1)["ball"])


def test_interruption_between_capacity_reservation_and_placement_confirmation_does_not_permanently_consume_the_last_available_slot(
    s, ops
):
    with ops.policy(floor=1, ceiling=1, buffer=1):
        with ops.fault(
            "interrupt_reservation", system=s.system, affinity="last"
        ) as lease:
            denied(s.place, "last", timeout=3)
            ops.run("await_fault", lease=lease)
        p = ops.eventually(lambda: s.place("last"))
        assert s.resolve("last") == p
        assert len(ops.run("allocations", system=s.system)) == 1
        playable(s, p, s.spawn(p, 9, "last", speedFraction=1)["ball"])


def test_losing_the_commit_store_makes_new_commands_unavailable_without_announcing_a_tick_that_cannot_be_recovered(
    s, ops
):
    p, _, r = admit(s)
    with s.watch(p, timeout=4) as watch:
        before = watch.frame()
        committed = {before.tick: before.install()}
        cmd = s.request(p, "control", {"subject": r["ball"], "gotoDirection": {"y": 1}})
        with ops.fault("storage"):
            denied(s.apply, p, cmd, timeout=2)
            # A pre-partition frame already buffered on this socket is legitimate.
            frame = uncertain(watch.frame)
            if frame:
                committed[frame.tick] = frame.install(committed[before.tick])
        q = resumed(s, ops, "fleet", p, r["ball"])
        fresh = s.snapshot(q)
        assert fresh.tick >= max(committed)
        for tick, data in committed.items():
            if tick == before.tick:
                continue
            assert s.at(q, tick).install(committed[before.tick]) == data
        assert refkey(r["ball"]) in fresh.records


def test_restoring_the_commit_store_resumes_from_the_last_durable_tick_and_resolves_each_timed_out_command_by_its_original_id(
    s, ops
):
    p, _, r = admit(s)
    before = s.snapshot(p)
    commands = [s.spawn_request(p, n, "fleet") for n in (71, 72)]
    with ops.fault("storage"):
        for cmd in commands:
            denied(s.apply, p, cmd, timeout=1)
    q = resumed(s, ops, "fleet", p, r["ball"])
    receipts = [s.apply(q, reroute(cmd, q)) for cmd in commands]
    assert all(int(item["committedTick"]) >= before.tick for item in receipts)
    assert receipts == [s.apply(q, reroute(cmd, q)) for cmd in commands]
    assert set(s.snapshot(q).records) == {refkey(x["ball"]) for x in [r, *receipts]}


def test_losing_the_observation_service_leaves_authoritative_commands_playable_and_reconnected_views_catch_up_after_recovery(
    s, ops
):
    p, _, r = admit(s)
    ego = r["ball"]
    start = s.snapshot(p, ego)
    with ops.fault("replication"):
        denied(s.snapshot, p, ego, timeout=2)
        receipt = s.control(p, ego, gotoDirection={"z": 1})
        assert int(receipt["committedTick"]) > start.tick
    q = resolved(s, "fleet", p)
    with s.watch(q, ego=ego, after=start.tick) as stream:
        state = start.records
        while True:
            frame = stream.frame()
            state = frame.install(state)
            if frame.tick >= int(receipt["committedTick"]):
                break
    from serving.client import record_state, vector

    assert vector(record_state(state[refkey(ego)])["velocityMps"])[2] > 0


def test_a_network_partition_separating_an_owner_from_storage_prevents_it_from_serving_fresh_success_receipts_from_memory(
    s, ops
):
    p, _, r = admit(s)
    cmd = s.request(p, "control", {"subject": r["ball"], "gotoDirection": {"y": 1}})
    with ops.fault("owner_storage_partition", authority=p["authority"]):
        denied(s.apply, p, cmd, timeout=2)
        denied(s.control, p, r["ball"], stop={})
    q = resumed(s, ops, "fleet", p, r["ball"])
    receipt = s.apply(q, reroute(cmd, q))
    assert s.apply(q, reroute(cmd, q)) == receipt


def test_an_old_owner_rejoining_after_a_partition_cannot_overwrite_the_new_owners_first_successful_tick(
    s, ops
):
    p, _, r = admit(s)
    with ops.fault("owner_partition", authority=p["authority"]):
        q = ops.eventually(lambda: s.move(p))
        assert int(q["authority"]["epoch"]) > int(p["authority"]["epoch"])
        cmd = s.spawn_request(q, 42, "fleet")
        acknowledged = s.apply(q, cmd)
    denied(s.control, p, r["ball"], stop={})
    assert s.resolve("fleet") == q and s.apply(q, cmd) == acknowledged
    assert set(s.snapshot(q).records) == {
        refkey(r["ball"]),
        refkey(acknowledged["ball"]),
    }


def test_an_unhealthy_game_process_with_a_healthy_listener_stops_receiving_new_players(
    s, ops
):
    with ops.fault("unhealthy_worker_with_listener") as lease:
        endpoint = ops.run("fault_target", lease=lease)
        assert ops.run("readiness", role="worker", target=endpoint)["listening"]
        answer = uncertain(s.place, "healthy-only", timeout=3)
        if answer:
            assert ops.run("owner", authority=answer["authority"])["worker"] != endpoint
            playable(
                s, answer, s.spawn(answer, 801, "healthy-only", speedFraction=1)["ball"]
            )
        else:
            unbound(s, "healthy-only")
        assert ops.run("readiness", role="worker", target=endpoint)["ready"] is False


def test_a_stalled_game_clock_with_healthy_network_responses_is_reported_as_unplayable_before_more_players_are_admitted(
    s, ops
):
    p, _, r = admit(s)
    with ops.fault("stalled_clock", authority=p["authority"]):
        probe = lambda: ops.run("readiness", role="gameplay", authority=p["authority"])
        ops.eventually(lambda: not probe()["ready"])
        assert probe()["listening"]
        denied(s.place, "fleet", "new-member", timeout=2)
        unbound(s, "new-member")
    q = resumed(s, ops, "fleet", p, r["ball"])
    assert s.place("fleet", "new-member")["authority"] == q["authority"]
    playable(s, q, r["ball"])


def test_a_match_recovers_after_a_whole_node_is_lost_while_an_unaffected_match_keeps_its_original_route(
    s, ops
):
    p, _, a = admit(s, "first")
    q, _, b = admit(s, "second")
    pa = ops.run("owner", authority=p["authority"])
    pb = ops.run("owner", authority=q["authority"])
    if pa["node"] == pb["node"]:
        from runtime import Unavailable

        raise Unavailable(
            "node-loss trial requires the two tested matches on distinct worker nodes"
        )
    with ops.fault("node_loss", node=pa["node"]):
        existing_route = s.resolve("second")
        assert existing_route == q
        playable(s, q, b["ball"])
        replacement = ops.eventually(lambda: s.replacement(p, "first"))
        assert (
            ops.run("owner", authority=replacement["authority"])["node"] != pa["node"]
        )
        playable(s, replacement, a["ball"])
        assert s.resolve("second") == q


def test_a_rejected_or_expired_host_identity_prevents_new_allocations_without_revoking_existing_players_access_to_their_match(
    s, ops
):
    p, _, r = admit(s)
    with ops.fault("allocator_credential_expired"):
        denied(
            s.place,
            "other",
            timeout=2,
            codes=TRANSIENT
            | {"UNAUTHENTICATED", "PERMISSION_DENIED", "RESOURCE_EXHAUSTED"},
        )
        existing(s, p, r["ball"])
        unbound(s, "other")
    q = ops.eventually(lambda: s.place("other"))
    assert q["authority"]["matchId"] != p["authority"]["matchId"]


def test_a_short_control_plane_outage_during_worker_draining_does_not_turn_the_draining_endpoint_into_a_new_admission_target(
    s, ops
):
    p, _, r = admit(s)
    owner = ops.run("owner", authority=p["authority"])["worker"]
    with ops.fault("draining", authority=p["authority"]):
        with ops.fault("allocation_api"):
            denied(s.place, "late", timeout=2)
            playable(s, p, r["ball"])
        q = ops.eventually(lambda: s.place("late"))
        assert ops.run("owner", authority=q["authority"])["worker"] != owner
        assert s.resolve("fleet")["authority"]["matchId"] == p["authority"]["matchId"]


def test_a_storage_volume_temporarily_unavailable_after_restart_cannot_be_mistaken_for_a_new_empty_universe(
    s, ops
):
    p, req, r = admit(s)
    with ops.fault("volume_unavailable"):
        ops.run("restart", role="stateless")
        denied(s.place, "fleet", timeout=2, codes=TRANSIENT | {"FAILED_PRECONDITION"})
        denied(s.resolve, "fleet", timeout=2, codes=TRANSIENT | {"FAILED_PRECONDITION"})
    q = resumed(s, ops, "fleet", p, r["ball"])
    assert s.apply(q, reroute(req, q)) == r
    assert_one(s, q, r["ball"])


CASES = cases(globals())
