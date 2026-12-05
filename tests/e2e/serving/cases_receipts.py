from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager

from .client import (
    GRPC,
    HTTP,
    OMIT,
    RpcError,
    endpoint,
    expect,
    new_id,
    parallel,
    receipt_order,
    refkey,
    suite,
)


def action(s, p, ship, **fields):
    return s.request(p, "control", {"subject": ship, **fields})


def drop(s, p, req, fault="drop_reply", binding=HTTP):
    deadline = fault == "deadline_after_forward"
    proxy = s.fixture(
        "one_shot_proxy",
        method="ApplyCommand",
        fault="hold_reply" if deadline else fault,
        binding=binding,
        upstream=endpoint(p, "simulation", binding),
        command_id=req["commandId"],
    )
    try:
        s.apply(
            p,
            req,
            binding=binding,
            uri=proxy["uri"],
            timeout=float(s.profile.get("lost_call_deadline_seconds", 0.1)) if deadline else s.timeout,
        )
    except RpcError as e:
        codes = {"DEADLINE_EXCEEDED"} if deadline else {"CANCELLED", "UNAVAILABLE", "DEADLINE_EXCEEDED"}
        assert e.code in codes, e
    except TimeoutError:
        pass
    except OSError:
        if deadline:
            raise
    else:
        raise AssertionError("faulted caller received a successful reply")
    finally:
        if deadline:
            s.fixture("release_proxy", proxy=proxy["id"])
    return proxy


@contextmanager
def admitted(s, p, req):
    gate = s.external_fixture("hold_tick", authority=p["authority"])
    external = gate is not OMIT
    if not external:
        with s.watch(p) as clock:
            clock.frame()
            clock.frame()
    with ThreadPoolExecutor(1) as pool:
        pending = pool.submit(s.apply, p, req)
        try:
            if external:
                s.fixture("await_admission", gate=gate, command_id=req["commandId"])
            else:
                s.observe_admission(p, req["commandId"])
                assert not pending.done(), "command committed before the pending interval could be observed"
            yield pending
        finally:
            if external:
                s.fixture("release_tick", gate=gate)


def test_a_spawn_receipt_names_the_requested_command_the_actual_ball_lifetime_and_the_authority_that_committed_it(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    r = s.apply(p, req)
    assert r["committedBy"] == p["authority"] and r["commandId"] == req["commandId"]
    assert refkey(r["ball"])[0] < 0 and refkey(r["ball"]) in s.at(p, r["committedTick"]).records


def test_the_commit_tick_on_a_visible_ship_spawn_receipt_is_the_first_tick_that_contains_its_new_lifetime(s):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    with s.watch(p, ego) as feed:
        before = feed.frame()
        receipt = s.spawn(p, 5, isGlobal=True)
        key = refkey(receipt["ball"])
        while before.tick < int(receipt["committedTick"]):
            assert key not in before.records
            before = feed.frame()
        assert before.tick == int(receipt["committedTick"]) and key in before.records


def test_two_successful_controls_in_one_tick_have_distinct_consecutive_indexes_and_apply_in_receipt_order(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    a, b = s.batch(p, [action(s, p, ship, gotoDirection={"x": 1}), action(s, p, ship, stop={})])
    assert receipt_order(b) == (receipt_order(a)[0], receipt_order(a)[1] + 1)
    assert s.snapshot(p).records[refkey(ship)]["state"]["mode"] == "BALL_MODE_STOP"


def test_a_rejected_command_between_two_successes_in_one_tick_does_not_consume_a_success_index_or_cancel_either_success(
    s,
):
    p = s.place("public")
    a, bad, b = s.batch(p, [s.spawn_request(p, i) for i in (4, 4, 5)])
    assert isinstance(bad, RpcError) and bad.code == "ALREADY_EXISTS"
    assert receipt_order(b) == (receipt_order(a)[0], receipt_order(a)[1] + 1)
    assert set(s.at(p, a["committedTick"]).records) == {refkey(a["ball"]), refkey(b["ball"])}


def test_a_spawn_followed_by_a_control_in_its_commit_tick_uses_the_new_generation_and_applies_both_commands_once(
    s,
):
    p = s.place("public")
    born = s.spawn_request(p, 71)
    ref = {"ballId": "71", "generation": "1"}
    move = action(s, p, ref, gotoDirection={"z": 1})
    a, b = s.batch(p, [born, move])
    assert a["ball"] == b["ball"] == ref and receipt_order(b)[1] == receipt_order(a)[1] + 1
    assert s.at(p, a["committedTick"]).records[refkey(ref)]["state"]["mode"] == "BALL_MODE_GOTO"
    assert [s.apply(p, req) for req in (born, move)] == [a, b]


def test_two_callers_spawning_the_same_item_in_one_tick_get_one_success_one_already_exists_and_one_live_ball(
    s,
):
    p = s.place("public")
    reqs = [s.spawn_request(p, 8) for _ in range(2)]
    results = s.batch(p, reqs, identities=["gameplay", "gameplay2"])
    rejected = [r for r in results if isinstance(r, RpcError)]
    won = [r for r in results if not isinstance(r, RpcError)]
    assert len(rejected) == len(won) == 1 and rejected[0].code == "ALREADY_EXISTS"
    assert set(s.at(p, won[0]["committedTick"]).records) == {(8, 1)}


def test_repeating_a_committed_spawn_after_its_ball_was_removed_returns_the_original_receipt_without_respawning_it(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p)
    receipt = s.apply(p, req)
    s.control(p, receipt["ball"], remove={})
    assert s.apply(p, req) == receipt and not s.snapshot(p).records


def test_concurrent_identical_submissions_by_one_caller_across_bindings_return_one_identical_receipt(s):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    a, b = parallel(lambda: s.apply(p, req, binding=GRPC), lambda: s.apply(p, req, binding=HTTP))
    assert a == b and set(s.snapshot(p).records) == {refkey(a["ball"])}


def test_reusing_a_pending_command_id_with_a_different_payload_returns_already_exists_and_only_the_winning_input_takes_effect(
    s,
):
    p = s.place("public")
    a = s.spawn_request(p, 61)
    with admitted(s, p, a) as pending:
        expect("ALREADY_EXISTS", s.apply, p, s.spawn_request(p, 62, cid=a["commandId"]))
    assert set(s.snapshot(p).records) == {refkey(pending.result()["ball"])} == {(61, 1)}


def test_reusing_a_committed_command_id_for_a_different_command_returns_already_exists_without_changing_the_ball(
    s,
):
    p = s.place("public")
    a = s.spawn(p)
    expect("ALREADY_EXISTS", s.control, p, a["ball"], cid=a["commandId"], remove={})
    assert set(s.snapshot(p).records) == {refkey(a["ball"])}


def test_reusing_an_id_with_an_explicit_optional_zero_instead_of_an_absent_value_is_a_conflict(s):
    p = s.place("public")
    ship, target = [s.spawn(p, i, positionM={"x": i * 10})["ball"] for i in (1, 2)]
    r = s.control(p, ship, follow={"target": target})
    expect(
        "ALREADY_EXISTS",
        s.control,
        p,
        ship,
        cid=r["commandId"],
        follow={"target": target, "surfaceRangeM": 0},
    )


def test_retrying_an_equivalent_command_with_reordered_json_fields_returns_the_original_receipt(s):
    p = s.place("public")
    req = s.spawn_request(p)
    r = s.apply(p, req, binding=HTTP)
    shuffled = {
        k: (dict(reversed(list(v.items()))) if isinstance(v, dict) else v)
        for k, v in reversed(list(req.items()))
    }
    assert s.apply(p, shuffled, binding=HTTP) == r


def test_two_authenticated_callers_can_submit_distinct_commands_under_the_same_id_in_one_match(s):
    p = s.place("public")
    cid = new_id()
    a = s.spawn(p, 1, cid=cid)
    b = s.spawn(p, 2, cid=cid, identity="gameplay2")
    assert a["ball"] != b["ball"] and set(s.snapshot(p).records) == {refkey(a["ball"]), refkey(b["ball"])}


def test_one_caller_can_reuse_a_command_id_in_an_unrelated_match_and_obtain_a_receipt_for_each_match(s):
    a, b = s.place("a"), s.place("b")
    cid = new_id()
    r = s.spawn(a, 1, "a", cid=cid)
    t = s.spawn(b, 2, "b", cid=cid)
    assert r["committedBy"] != t["committedBy"] and r["commandId"] == t["commandId"] == cid
    assert {(1, 1)} == set(s.snapshot(a).records) and {(2, 1)} == set(s.snapshot(b).records)


def test_a_timed_out_command_retried_with_the_same_id_changes_the_observed_world_at_most_once(s):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    drop(s, p, req, fault="deadline_after_forward")
    r = s.apply(p, req)
    assert set(s.snapshot(p).records) == {refkey(r["ball"])} and s.apply(p, req) == r


def test_losing_the_receipt_after_commit_and_retrying_on_the_other_binding_returns_the_original_tick_and_index(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    proxy = drop(s, p, req)
    committed = s.fixture("captured_reply", proxy=proxy["id"])
    assert s.apply(p, req, binding=GRPC) == committed
    assert refkey(committed["ball"]) in s.at(p, committed["committedTick"]).records


def test_a_terminal_rejection_retried_after_its_precondition_changes_returns_the_original_rejection(s):
    p = s.place("public")
    ref = {"ballId": "32", "generation": "1"}
    req = action(s, p, ref, remove={})
    first = expect("NOT_FOUND", s.apply, p, req)
    assert s.spawn(p, 32)["ball"] == ref
    second = expect("NOT_FOUND", s.apply, p, req)
    assert first.message == second.message and refkey(ref) in s.snapshot(p).records


def test_changing_the_payload_of_a_terminally_rejected_command_under_the_same_id_returns_already_exists(s):
    p = s.place("public")
    r = s.spawn_request(p)
    wrong = {**r, "spawn": {**r["spawn"], "radiusM": -1}}
    expect("INVALID_ARGUMENT", s.apply, p, wrong)
    expect("ALREADY_EXISTS", s.apply, p, r)
    assert not s.snapshot(p).records


def test_retrying_a_routing_rejection_with_the_current_authority_can_commit_once_under_the_same_command_id(s):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    stale = {**req, "authority": {**p["authority"], "epoch": str(int(p["authority"]["epoch"]) + 1)}}
    expect("FAILED_PRECONDITION", s.apply, p, stale)
    r = s.apply(p, req)
    assert s.apply(p, req) == r and set(s.snapshot(p).records) == {refkey(r["ball"])}


def test_a_rejected_spawn_for_an_unbound_key_can_be_retried_under_the_same_id_after_that_key_is_admitted(s):
    p = s.place("public")
    req = s.spawn_request(p, 0, "fleet")
    expect("FAILED_PRECONDITION", s.apply, p, req)
    assert s.place("public", "fleet") == p
    r = s.apply(p, req)
    assert s.apply(p, req) == r and set(s.snapshot(p).records) == {refkey(r["ball"])}


def test_receipts_for_successive_ticks_restart_the_successful_command_index_at_zero(s):
    p = s.place("public")
    a, b = s.spawn(p, 1), s.spawn(p, 2)
    assert receipt_order(a)[1] == receipt_order(b)[1] == 0 and receipt_order(a)[0] < receipt_order(b)[0]


def test_an_empty_tick_emits_no_spurious_command_effects_and_the_following_success_has_index_zero(s):
    p = s.place("public")
    with s.watch(p) as feed:
        feed.frame()
        empty = feed.frame()
        assert empty.upserts == empty.removals == []
        r = s.spawn(p)
        assert receipt_order(r)[1] == 0 and refkey(r["ball"]) in feed.through(r["committedTick"]).records


def test_retrying_lost_commands_after_disconnect_yields_receipts_matching_the_ticks_seen_by_an_uninterrupted_observer(
    s,
):
    p = s.place("public")
    with s.watch(p) as feed:
        feed.frame()
        for i in (93, 94):
            req = s.spawn_request(p, i)
            drop(s, p, req)
            r = s.apply(p, req)
            f = feed.through(r["committedTick"])
            assert refkey(r["ball"]) in f.records and r["commandId"] == req["commandId"]


def test_cancelling_one_of_two_waiters_for_the_same_command_does_not_cancel_the_other_callers_committed_receipt(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    with admitted(s, p, req) as waiting:
        drop(s, p, req, fault="disconnect_after_forward")
    receipt = waiting.result()
    assert s.apply(p, req) == receipt and set(s.snapshot(p).records) == {refkey(receipt["ball"])}


def test_concurrent_conflicting_controls_match_the_order_of_their_returned_tick_and_index_pairs(s):
    p = s.place("public")
    ship = s.spawn(p, 1, speedFraction=1)["ball"]
    results = parallel(
        lambda: s.control(p, ship, stop={}), lambda: s.control(p, ship, gotoDirection={"z": 1})
    )
    ordered = [receipt_order(r) for r in results]
    assert ordered[0] != ordered[1]
    expected_mode = "BALL_MODE_STOP" if ordered[0] > ordered[1] else "BALL_MODE_GOTO"
    assert s.snapshot(p).records[refkey(ship)]["state"]["mode"] == expected_mode


CASES = suite(list(globals().values()))
