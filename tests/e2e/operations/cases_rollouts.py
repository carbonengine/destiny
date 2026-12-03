from concurrent.futures import ThreadPoolExecutor

from serving.client import RpcError, parallel
from .control import (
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


def fleet(ops, environment=None):
    kwargs = {"environment": environment} if environment else {}
    return ops.run("fleet", **kwargs)


def eligible(view):
    return {
        row["worker"]
        for row in view["workers"]
        if row["state"] == "Ready" and row["eligible"]
    }


def owner(ops, placement, environment=None):
    kwargs = {"environment": environment} if environment else {}
    return ops.run(
        "owner", authority=placement["authority"], placement=placement, **kwargs
    )


def allocated(s, ops, key, environment=None):
    p = s.place(key)
    worker = owner(ops, p, environment)
    assert worker["state"] == "Allocated"
    return p, worker


def wait_ready(ops, expected, environment=None):
    def sample():
        view = fleet(ops, environment)
        return view if len(eligible(view)) >= expected else None

    return ops.eventually(sample)


def release(ops, name):
    image = ops.setting("releases").get(name)
    if not image:
        from runtime import Unavailable

        raise Unavailable(f"release {name!r} is missing from this deployment profile")
    return image


def test_deploying_the_declared_shadow_environment_from_an_empty_namespace_allows_a_client_to_place_spawn_steer_and_observe(
    s, ops
):
    with ops.sandbox("blank") as blank:
        start = fleet(ops, "blank")
        assert not start["workers"] and not start["serving_endpoints"]
        installed = ops.run("deploy", environment="blank", release="current")
        try:
            assert installed["applied"]
            p = ops.eventually(lambda: blank.place("first"))
            r = blank.spawn(p, 801, "first", speedFraction=1)
            playable(blank, p, r["ball"])
            blank.control(p, r["ball"], remove={})
            blank.retire(p)
        finally:
            ops.run("undo_deploy", environment="blank", lease=installed["lease"])


def test_applying_the_same_release_twice_preserves_existing_match_ids_live_ships_and_advertised_routes(
    s, ops
):
    p, req, r = admit(s)
    for _ in range(2):
        assert ops.run("deploy", release="current")["applied"]
        q = ops.eventually(lambda: s.resolve("fleet"))
        assert q == p and s.apply(q, req) == r
        playable(s, q, r["ball"])


def test_the_declared_placement_selector_only_assigns_eligible_ready_capacity_in_the_requested_environment(
    s, ops
):
    with ops.fault("ineligible_capacity") as lease:
        rejected = set(ops.run("fault_target", lease=lease))
        view = wait_ready(ops, 1)
        allowed = eligible(view)
        assert rejected and allowed.isdisjoint(rejected)
        p, worker = allocated(s, ops, "selector")
        assert worker["worker"] in allowed
        assert worker["environment"] == view["environment"]
        playable(s, p, s.spawn(p, 72, "selector", speedFraction=1)["ball"])


def test_placing_a_burst_of_independent_groups_consumes_the_configured_warm_capacity_and_replenishes_it_up_to_the_declared_ceiling(
    s, ops
):
    with ops.policy(floor=2, buffer=2, ceiling=4):
        ready = eligible(wait_ready(ops, 2))
        results = parallel(lambda: s.place("burst-a"), lambda: s.place("burst-b"))
        assigned = {owner(ops, p)["worker"] for p in results}
        assert len(assigned) == 2 and assigned.issubset(ready)
        replenished = wait_ready(ops, 2)
        assert len(replenished["workers"]) <= 4 and assigned.isdisjoint(
            eligible(replenished)
        )
        for key, p in zip(("burst-a", "burst-b"), results):
            playable(s, p, s.spawn(p, 801, key, speedFraction=1)["ball"])


def test_sustained_demand_above_the_declared_capacity_ceiling_never_takes_an_allocated_match_away_from_connected_players(
    s, ops
):
    with ops.policy(floor=1, buffer=1, ceiling=1):
        p, _, r = admit(s)
        with s.watch(p, ego=r["ball"]) as observer:
            start = observer.frame()
            for i in range(4):
                denied(
                    s.place,
                    f"excess-{i}",
                    codes=TRANSIENT | {"RESOURCE_EXHAUSTED"},
                    timeout=3,
                )
                assert s.resolve("fleet") == p
                assert len(fleet(ops)["workers"]) <= 1
            played = playable(s, p, r["ball"])
            assert observer.through(played["committedTick"]).tick > start.tick


def test_when_demand_falls_unused_capacity_returns_to_the_configured_floor_and_active_matches_remain_playable(
    s, ops
):
    with ops.policy(floor=2, buffer=1, ceiling=4):
        p, _, r = admit(s)
        releases = [
            ops.eventually(lambda k=key: s.place(k))
            for key in ("extra-one", "extra-two")
        ]
        assert len(wait_ready(ops, 1)["workers"]) > 2
        for q in releases:
            s.retire(q)
        ops.eventually(lambda: len(fleet(ops)["workers"]) == 2)
        assert s.resolve("fleet") == p
        playable(s, p, r["ball"])


def test_an_exhausted_shadow_environment_cannot_consume_reserved_production_capacity_or_publish_a_production_route(
    s, ops
):
    # "stable" is a disposable replica of the reserved environment.
    with ops.sandbox("stable") as stable, ops.policy(floor=1, buffer=1, ceiling=1):
        ready_before = eligible(wait_ready(ops, 1, "stable"))
        p, w = allocated(s, ops, "shadow-only")
        denied(s.place, "overflow", codes=TRANSIENT | {"RESOURCE_EXHAUSTED"}, timeout=3)
        assert ready_before == eligible(fleet(ops, "stable"))
        assert w["environment"] != fleet(ops, "stable")["environment"]
        expect("NOT_FOUND", stable.resolve, "shadow-only", system=s.system)
        q = stable.place("reserved", system=s.system)
        assert owner(ops, q, "stable")["worker"] in ready_before
        assert q["simulationTarget"] != p["simulationTarget"]


def test_a_scale_down_racing_a_new_allocation_returns_a_usable_route_or_an_explicit_retryable_failure(
    s, ops
):
    with ops.policy(floor=2, ceiling=3, buffer=2):
        wait_ready(ops, 2)
        with ThreadPoolExecutor(1) as pool:
            placing = pool.submit(s.place, "racing")
            with ops.policy(floor=1, ceiling=1, buffer=1):
                try:
                    p = placing.result()
                except RpcError as error:
                    assert error.code in TRANSIENT | {"RESOURCE_EXHAUSTED"}
                    p = ops.eventually(lambda: s.place("racing"))
                assert s.resolve("racing") == p
                playable(s, p, s.spawn(p, 801, "racing", speedFraction=1)["ball"])


def test_restarting_matchmaking_during_an_unconfirmed_allocation_eventually_recovers_or_releases_the_reservation(
    s, ops
):
    with ThreadPoolExecutor(1) as pool:
        with ops.fault(
            "hold_reservation_confirmation", system=s.system, affinity="pending"
        ) as lease:
            pending = pool.submit(uncertain, s.place, "pending", timeout=3)
            ops.run("await_fault", lease=lease)
            ops.run("restart", role="matchmaker")
        answer = pending.result()
    p = ops.eventually(lambda: s.place("pending"))
    if answer:
        assert answer["authority"]["matchId"] == p["authority"]["matchId"]
    worker = owner(ops, p)["worker"]
    ops.eventually(
        lambda: (
            [x["worker"] for x in ops.run("allocations", system=s.system)] == [worker]
        )
    )
    playable(s, p, s.spawn(p, 801, "pending", speedFraction=1)["ball"])


def test_a_release_with_an_unavailable_game_image_leaves_already_allocated_matches_serving_and_reports_no_successful_new_rollout(
    s, ops
):
    p, _, r = admit(s)
    old = owner(ops, p)["release"]
    with ops.policy(image=release(ops, "unpullable")):

        def failed():
            status = ops.run("rollout_status")
            return status if status["failed"] else None

        status = ops.eventually(failed)
        assert not status["ready"]
        assert owner(ops, p)["release"] == old
        playable(s, p, r["ball"])


def test_a_rolling_upgrade_replaces_idle_capacity_while_allocated_matches_finish_on_their_existing_release(
    s, ops
):
    p, _, r = admit(s)
    old = owner(ops, p)
    new = release(ops, "next")
    assert new != old["release"]
    with ops.policy(image=new):
        ops.eventually(
            lambda: any(
                w["release"] == new and w["state"] == "Ready"
                for w in fleet(ops)["workers"]
            )
        )
        assert owner(ops, p)["release"] == old["release"]
        playable(s, p, r["ball"])
        q, w = allocated(s, ops, "upgrade")
        assert w["release"] == new
        s.control(p, r["ball"], remove={})
        s.retire(p)
        ops.eventually(
            lambda: all(w["worker"] != old["worker"] for w in fleet(ops)["workers"])
        )
        playable(s, q, s.spawn(q, 801, "upgrade", speedFraction=1)["ball"])


def test_changing_the_fleet_resource_budget_does_not_move_half_of_an_interacting_group_to_another_match(
    s, ops
):
    p = s.place("fleet", "escort")
    a, b = [
        s.spawn(p, i, key, speedFraction=1)["ball"]
        for i, key in ((81, "fleet"), (82, "escort"))
    ]
    with ops.policy(resources=ops.setting("alternative_resources")):
        q = resolved(s, "fleet", p)
        assert s.resolve("escort") == q
        for observer in (a, b):
            assert set(s.snapshot(q, observer).records) == {refkey(a), refkey(b)}
        playable(s, q, a)
        playable(s, q, b)


def test_routing_a_canary_cohort_by_whole_match_keeps_new_members_of_an_existing_fleet_on_that_fleets_original_release(
    s, ops
):
    p, _, r = admit(s, "fleet")
    first = owner(ops, p)["release"]
    with ops.policy(new_placements="canary"):
        q = s.place("fleet", "escort")
        assert q["authority"] == p["authority"] and owner(ops, q)["release"] == first
        other = s.place("independent")
        assert owner(ops, other)["release"] == release(ops, "canary") != first
        escort = s.spawn(q, 44, "escort")["ball"]
        assert set(s.snapshot(q, escort).records) == {refkey(escort), refkey(r["ball"])}


def test_independent_canary_and_stable_matches_can_share_local_item_ids_without_exchanging_observations(
    s, ops
):
    with ops.sandbox("canary") as canary, ops.sandbox("stable") as stable:
        p, _, a = admit(canary, "both", 81)
        stable.system = canary.system
        q, _, b = admit(stable, "both", 81)
        assert p["authority"]["matchId"] != q["authority"]["matchId"]
        extra = canary.spawn(p, 82, "both")["ball"]
        playable(canary, p, a["ball"])
        assert set(canary.snapshot(p, a["ball"]).records) == {
            refkey(a["ball"]),
            refkey(extra),
        }
        current = stable.snapshot(q, b["ball"]).records
        from serving.client import record_state

        assert set(current) == {refkey(b["ball"])}
        assert record_state(current[refkey(b["ball"])])["mode"] == "BALL_MODE_STOP"


def test_rolling_back_new_placements_preserves_the_canary_receipts_owed_to_players_already_in_flight(
    s, ops
):
    with ops.policy(new_placements="canary"):
        p, req, r = admit(s)
        assert owner(ops, p)["release"] == release(ops, "canary")
        with ops.policy(new_placements="stable"):
            q = s.resolve("fleet")
            assert s.apply(q, reroute(req, q)) == r
            assert_one(s, q, r["ball"])
            fresh = s.place("new")
            assert owner(ops, fresh)["release"] == release(ops, "stable")


def test_draining_the_last_canary_match_releases_its_affinities_before_the_stable_service_readmits_them(
    s, ops
):
    with ops.policy(new_placements="canary"):
        p, _, r = admit(s)
        s.place("fleet", "wing")
        with ops.policy(new_placements="stable"):
            assert s.place("fleet", "wing") == p
            expect("FAILED_PRECONDITION", s.retire, p)
            s.control(p, r["ball"], remove={})
            s.retire(p)
            for key in ("fleet", "wing"):
                expect("NOT_FOUND", s.resolve, key)
            q = s.place("fleet", "wing")
            assert q["authority"]["matchId"] != p["authority"]["matchId"]
            assert owner(ops, q)["release"] == release(ops, "stable")
            playable(s, q, s.spawn(q, 801, "wing", speedFraction=1)["ball"])


def test_an_interrupted_rollout_can_be_retried_until_a_new_session_places_steers_and_reconnects_on_the_verified_release(
    s, ops
):
    image = release(ops, "next")
    with ops.policy(image=image):
        with ops.fault("rollout_interruption"):
            ops.run("deploy", release="next")
            assert not ops.run("rollout_status")["ready"]
        assert ops.run("deploy", release="next")["applied"]
        ops.eventually(lambda: ops.run("rollout_status")["ready"])
        p, _, r = admit(s)
        assert owner(ops, p)["release"] == image
        receipt = playable(s, p, r["ball"])
        with s.watch(
            s.resolve("fleet"), ego=r["ball"], after=int(receipt["committedTick"])
        ) as feed:
            assert feed.frame().tick == int(receipt["committedTick"]) + 1


def test_a_rollback_to_the_previous_supported_release_can_read_matches_written_during_the_compatible_upgrade(
    s, ops
):
    with ops.policy(image=release(ops, "next")):
        p, req, r = admit(s)
        assert owner(ops, p)["release"] == release(ops, "next")
        point = ops.run("checkpoint")
    from .cases_restoration import restore

    with (
        ops.policy(restore_image=release(ops, "previous")),
        restore(ops, point) as target,
    ):
        q = resumed(target, ops, "fleet", p, r["ball"])
        assert owner(ops, q, "restore")["release"] == release(ops, "previous")
        assert target.apply(q, reroute(req, q)) == r
        playable(target, q, r["ball"])


def test_an_incompatible_persisted_match_is_refused_before_a_rollback_can_acknowledge_commands_against_an_empty_replacement(
    s, ops
):
    with ops.policy(image=release(ops, "incompatible_writer")):
        p, req, r = admit(s)
        assert owner(ops, p)["release"] == release(ops, "incompatible_writer")
        point = ops.run("checkpoint")
    with (
        ops.policy(restore_image=release(ops, "previous")),
        ops.sandbox("restore") as target,
    ):
        report = ops.run("restore_point", point=point, destination="restore")
        assert (
            not report["restored"]
            or not ops.run("readiness", role="gameplay", environment="restore")["ready"]
        )
        denied(
            target.place,
            "fleet",
            system=s.system,
            timeout=2,
            codes=TRANSIENT | {"FAILED_PRECONDITION", "DATA_LOSS"},
        )
        denied(target.resolve, "fleet", system=s.system, timeout=2)
    recovered=s.resolve("fleet")
    assert s.apply(recovered,reroute(req,recovered)) == r


def test_a_failed_canary_gameplay_probe_leaves_the_production_cohort_on_the_previously_verified_release(
    s, ops
):
    with ops.sandbox("stable") as stable:
        p, _, r = admit(stable, "before-probe")
        original = owner(ops, p, "stable")["release"]
        with ops.fault("canary_probe_divergence"):
            report = ops.run("promote", release="canary")
            assert report["promoted"] is False and report["exit_code"] != 0
        q, _, after = admit(stable, "after-probe")
        assert owner(ops, q, "stable")["release"] == original
        playable(stable, p, r["ball"])
        playable(stable, q, after["ball"])


CASES = cases(globals())
