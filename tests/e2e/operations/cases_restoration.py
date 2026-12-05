import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager

from .control import (
    admit,
    assert_one,
    cases,
    denied,
    expect,
    playable,
    receipt_order,
    record_state,
    refkey,
    resolved,
    resumed,
    reroute,
    uncertain,
)


@contextmanager
def restore(ops, point):
    with ops.sandbox("restore") as target:
        result = ops.run("restore_point", point=point, destination="restore")
        assert result["restored"], result
        try:
            yield target
        finally:
            # The clone owns all restored lifetimes, including private ships
            # that an administrator cannot enumerate through replication.
            target.placements.clear()
            target.balls.clear()
            ops.run("discard_restore", destination="restore")


def original_receipt(s, placement, request, receipt):
    actual = s.apply(placement, reroute(request, placement))
    assert actual == receipt


def test_after_a_full_service_restart_each_active_affinity_resolves_to_its_original_match_and_each_retired_affinity_remains_released(
    s, ops
):
    first, second = s.place("fleet", "escort"), s.place("pocket")
    old = s.place("released")
    s.retire(old)
    a = s.spawn(first, 9, "fleet")["ball"]
    b = s.spawn(second, 9, "pocket")["ball"]
    ops.run("restart", role="all")
    for key, previous, ball in (
        ("fleet", first, a),
        ("escort", first, a),
        ("pocket", second, b),
    ):
        playable(s, resumed(s, ops, key, previous, ball), ball)
    expect("NOT_FOUND", s.resolve, "released")


def test_recovery_restores_visible_generations_in_the_snapshot_and_private_lifetimes_can_still_be_controlled_with_their_original_receipts(
    s, ops
):
    p, public_req, public = admit(s)
    secret_req = s.spawn_request(p, -1, "fleet")
    secret = s.apply(p, secret_req)
    ops.run("restart", role="all")
    next_p = resumed(s, ops, "fleet", p, public["ball"])
    assert_one(s, next_p, public["ball"])
    for body, receipt in ((public_req, public), (secret_req, secret)):
        original_receipt(s, next_p, body, receipt)
    assert (
        s.control(next_p, secret["ball"], gotoDirection={"z": 1})["ball"]
        == secret["ball"]
    )
    assert_one(s, next_p, public["ball"])


def test_losing_storage_connectivity_after_admission_but_before_reply_recovers_one_final_command_outcome_on_retry(
    s, ops
):
    p = s.place("fleet")
    req = s.spawn_request(p, 53, "fleet")
    with ops.fault(
        "disconnect_storage_on_admission",
        authority=p["authority"],
        command_id=req["commandId"],
    ) as lease:
        with ThreadPoolExecutor(1) as pool:
            pending = pool.submit(uncertain, s.apply, p, req, timeout=4)
            ops.run("await_fault", lease=lease)
            assert pending.result() is None
    recovered = ops.eventually(
        lambda: s.apply(resolved(s, "fleet", p), reroute(req, s.resolve("fleet")))
    )
    q = resolved(s, "fleet", p)
    original_receipt(s, q, req, recovered)
    assert_one(s, q, recovered["ball"])


def test_storage_exhaustion_mid_tick_leaves_either_the_whole_new_tick_or_its_predecessor_readable_after_space_is_restored(
    s, ops
):
    p = s.place("fleet")
    a = s.spawn(p, 801, "fleet")["ball"]
    b = s.spawn(p, 802, "fleet")["ball"]
    before = s.snapshot(p)
    requests = [
        s.request(p, "control", {"subject": ball, "gotoDirection": {"x": 1}})
        for ball in (a, b)
    ]
    with ops.fault(
        "exhaust_storage_during_tick",
        authority=p["authority"],
        command_ids=[r["commandId"] for r in requests],
    ) as lease:
        outcomes = s.batch(p, requests)
        evidence = ops.run("await_fault", lease=lease)
        tick = int(evidence["tick"])
        assert tick > before.tick
    q = resumed(s, ops, "fleet", p, a)
    # Read the affected historical frame even when the resumed clock has advanced.
    with s.watch(q, after=before.tick) as history:
        balls = before.records
        for _ in range(before.tick + 1, tick + 1):
            balls = history.frame().install(balls)
        modes = [record_state(balls[refkey(ball)])["mode"] for ball in (a, b)]
        assert modes in (["BALL_MODE_STOP"] * 2, ["BALL_MODE_GOTO"] * 2), modes
    final = [s.apply(q, reroute(req, q)) for req in requests]
    for initial, retried in zip(outcomes, final):
        if isinstance(initial, dict):
            assert initial == retried
    assert set(s.snapshot(q).records) == {refkey(a), refkey(b)}


def test_ordinary_reads_during_recovery_never_present_an_empty_match_as_the_successor_to_a_known_populated_match(
    s, ops
):
    p, _, r = admit(s)
    before = s.snapshot(p)
    with ops.fault("hold_recovery", authority=p["authority"]) as lease:
        ops.run("restart", role="owner", authority=p["authority"])
        ops.run("await_fault", lease=lease)
        for _ in range(3):
            read = uncertain(
                lambda: s.snapshot(s.resolve("fleet", timeout=1), timeout=1)
            )
            if read is not None:
                assert read.tick >= before.tick and set(read.records) == {
                    refkey(r["ball"])
                }
    assert_one(s, resumed(s, ops, "fleet", p, r["ball"]), r["ball"])


def test_a_restore_to_an_explicit_recovery_point_reconstructs_affinity_bindings_entities_and_receipts_from_that_same_point(
    s, ops
):
    p, req, r = admit(s)
    assert s.place("fleet", "escort") == p
    point = ops.run("checkpoint")
    later = s.spawn(p, 802, "escort")["ball"]
    s.place("fleet", "late-member")
    with restore(ops, point) as target:
        q = resumed(target, ops, "escort", p, r["ball"])
        assert resolved(target, "fleet", p) == q
        expect("NOT_FOUND", target.resolve, "late-member", system=s.system)
        original_receipt(target, q, req, r)
        assert_one(target, q, r["ball"])
        expect("NOT_FOUND", target.control, q, later, stop={})


def test_a_restored_match_with_a_reused_item_id_preserves_its_current_generation_and_rejects_the_previous_lifetime(
    s, ops
):
    p, _, a = admit(s)
    s.control(p, a["ball"], remove={})
    b = s.spawn(p, 801, "fleet")
    assert refkey(b["ball"])[1] > refkey(a["ball"])[1]
    with restore(ops, ops.run("checkpoint")) as target:
        q = resumed(target, ops, "fleet", p, b["ball"])
        assert_one(target, q, b["ball"])
        expect(
            {"NOT_FOUND", "FAILED_PRECONDITION"}, target.control, q, a["ball"], stop={}
        )
        assert target.control(q, b["ball"], stop={})["ball"] == b["ball"]


def test_a_recovery_point_taken_during_a_handoff_has_one_authority_after_restore_and_keeps_the_committed_command_order(
    s, ops
):
    p, first, a = admit(s)
    s.place("fleet", "wing")
    second = s.request(p, "control", {"subject": a["ball"], "stop": {}})
    b = s.apply(p, second)
    assert receipt_order(a) < receipt_order(b)
    with ThreadPoolExecutor(1) as pool:
        with ops.fault("hold_handoff_confirmation", authority=p["authority"]) as lease:
            moving = pool.submit(s.move, p)
            ops.run("await_fault", lease=lease)
            point = ops.run("checkpoint")
        moved = moving.result()
    with restore(ops, point) as target:
        q = resumed(target, ops, "fleet", p, a["ball"])
        assert resolved(target, "wing", p) == q
        for req, r in ((first, a), (second, b)):
            original_receipt(target, q, req, r)
        # Probe both epoch numbers at the restored endpoint, never at the source.
        for old in (p, moved):
            if old["authority"] != q["authority"]:
                stale = target.request(
                    old, "control", {"subject": a["ball"], "stop": {}}
                )
                denied(target.apply, q, stale)
        playable(target, q, a["ball"])


def test_a_recovery_point_taken_during_retirement_restores_either_the_complete_active_match_or_the_complete_retirement(
    s, ops
):
    p = s.place("fleet", "wing")
    with ThreadPoolExecutor(1) as pool:
        with ops.fault(
            "hold_retirement_confirmation", authority=p["authority"]
        ) as lease:
            retiring = pool.submit(s.retire, p)
            ops.run("await_fault", lease=lease)
            point = ops.run("checkpoint")
        retiring.result()
    with restore(ops, point) as target:
        # The operator waits for the restored matchmaker to accept calls.
        from serving.client import RpcError

        routes = []
        for key in ("fleet", "wing"):
            try:
                routes.append(target.resolve(key, system=s.system))
            except RpcError as error:
                assert error.code == "NOT_FOUND"
                routes.append(None)
        assert routes[0] == routes[1]
        q = target.place("fleet", "wing", system=s.system)
        if routes[0]:
            assert (
                q == routes[0]
                and q["authority"]["matchId"] == p["authority"]["matchId"]
            )
        else:
            assert q["authority"]["matchId"] != p["authority"]["matchId"]
        playable(target, q, target.spawn(q, 801, "wing", speedFraction=1)["ball"])


def test_an_incomplete_or_corrupt_recovery_point_is_rejected_before_serving_and_does_not_overwrite_the_last_recoverable_copy(
    s, ops
):
    p, req, r = admit(s)
    good = ops.run("checkpoint")
    for damage in ("truncate", "bit_flip"):
        damaged = ops.run("damage_copy", point=good, damage=damage)
        refusal = ops.run("restore_point", point=damaged, destination="restore")
        assert refusal["restored"] is False and refusal["error"]
        with ops.sandbox("restore") as target:
            denied(target.resolve, "fleet", system=s.system)
    with restore(ops, good) as target:
        q = resumed(target, ops, "fleet", p, r["ball"])
        original_receipt(target, q, req, r)
        assert_one(target, q, r["ball"])


def test_restoring_several_matches_with_shared_local_ids_keeps_routes_and_receipt_histories_in_their_original_matches(
    s, ops
):
    a, req_a, ra = admit(s, "port", 81)
    b, req_b, rb = admit(s, "starboard", 81)
    assert a["authority"]["matchId"] != b["authority"]["matchId"]
    extra = s.spawn(a, 82, "port")["ball"]
    with restore(ops, ops.run("checkpoint")) as target:
        pa = resumed(target, ops, "port", a, ra["ball"])
        pb = resumed(target, ops, "starboard", b, rb["ball"])
        original_receipt(target, pa, req_a, ra)
        original_receipt(target, pb, req_b, rb)
        assert set(target.snapshot(pa).records) == {refkey(ra["ball"]), refkey(extra)}
        assert_one(target, pb, rb["ball"])
        denied(target.apply, pb, req_a)
        denied(target.apply, pa, req_b)


def test_replaying_an_older_client_command_after_restore_does_not_repeat_a_spawn_acknowledged_before_the_recovery_point(
    s, ops
):
    p, old, first = admit(s)
    s.control(p, first["ball"], remove={})
    new = s.spawn(p, 801, "fleet")["ball"]
    with restore(ops, ops.run("checkpoint")) as target:
        q = resumed(target, ops, "fleet", p, new)
        original_receipt(target, q, old, first)
        assert_one(target, q, new)
        assert new != first["ball"]


def test_a_client_resuming_from_a_tick_later_than_the_restored_recovery_point_gets_an_explicit_resynchronization_outcome(
    s, ops
):
    p, _, r = admit(s)
    point = ops.run("checkpoint")
    window = int(ops.setting("future_resume_margin_ticks"))
    assert window >= 2
    with s.watch(p) as stream:
        for _ in range(window + 1):
            last = stream.frame()
    with restore(ops, point) as target:
        q = resumed(target, ops, "fleet", p, r["ball"])
        fresh = target.snapshot(q)
        assert last.tick > fresh.tick, (
            "increase future_resume_margin_ticks for this restore latency"
        )

        def resume():
            with target.watch(q, after=last.tick) as stream:
                return stream.frame()

        expect({"OUT_OF_RANGE", "FAILED_PRECONDITION"}, resume)
        assert_one(target, q, r["ball"])


def test_a_long_lived_match_restored_from_its_declared_recovery_point_meets_its_published_time_to_first_playable_command(
    s, ops
):
    p, req, r = admit(s)
    minimum = int(ops.setting("long_lived_ticks"))
    limit = float(ops.setting("restore_playable_seconds"))
    assert minimum > 0 and limit > 0
    with s.watch(p) as feed:
        start = feed.frame().tick
        while feed.frame().tick - start < minimum:
            pass
    point = ops.run("checkpoint")
    start = time.monotonic()
    with restore(ops, point) as target:
        q = resumed(target, ops, "fleet", p, r["ball"])
        original_receipt(target, q, req, r)
        playable(target, q, r["ball"])
        assert time.monotonic() - start <= limit


def test_a_restore_exercised_in_an_isolated_environment_never_sends_ticks_notifications_or_commands_to_the_original_live_match(
    s, ops
):
    p, _, r = admit(s)
    original = r["ball"]
    # Keep a continuous source observer across the isolated operation.
    with s.watch(p, ego=original) as source:
        frame = source.frame()
        ballpark = frame.install()
        with restore(ops, ops.run("checkpoint")) as target:
            q = resumed(target, ops, "fleet", p, original)
            new = target.spawn(q, 9901, "fleet")["ball"]
            target.control(q, original, gotoDirection={"z": 1})
            assert refkey(new) in target.snapshot(q).records
            cutoff = s.snapshot(p, original).tick
            while frame.tick < cutoff:
                frame = source.frame()
                ballpark = frame.install(ballpark)
                assert set(ballpark) == {refkey(original)}
                assert (
                    record_state(ballpark[refkey(original)])["mode"] == "BALL_MODE_STOP"
                )
            assert_one(s, p, original)


CASES = cases(globals())
