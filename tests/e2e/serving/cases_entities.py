from .client import OMIT, expect, refkey, suite, vector


def test_a_positive_item_id_spawns_exactly_that_id_with_a_nonzero_generation_visible_in_the_committed_frame(
    s,
):
    p = s.place("public")
    receipt = s.spawn(p, 817)
    key = refkey(receipt["ball"])
    assert key[0] == 817 and key[1] > 0
    assert set(s.at(p, receipt["committedTick"]).records) == {key}


def test_a_zero_object_id_returns_a_unique_replicated_nonitem_id_that_can_be_controlled_by_its_receipt(s):
    p = s.place("public")
    a, b = [s.spawn(p, 0)["ball"] for _ in range(2)]
    assert -1073741824 <= refkey(a)[0] < 0 and a != b
    s.control(p, a, gotoDirection={"x": 1})
    assert s.snapshot(p).records[refkey(a)]["state"]["mode"] == "BALL_MODE_GOTO"


def test_a_negative_object_id_returns_a_private_allocated_lifetime_that_accepts_controls_but_never_appears_in_either_feed(
    s,
):
    p = s.place("public")
    ego = s.spawn(p, 1)["ball"]
    a = s.spawn(p, -18, isGlobal=True)["ball"]
    assert refkey(a)[0] < -1073741824
    assert s.control(p, a, stop={})["ball"] == a
    for who in (None, ego):
        assert refkey(a) not in s.snapshot(p, who).records


def test_two_automatic_spawns_in_one_tick_receive_distinct_ids_and_neither_overwrites_an_item(s):
    p = s.place("public")
    item = s.spawn(p, 88)["ball"]
    a, b = s.batch(p, [s.spawn_request(p, 0), s.spawn_request(p, 0)])
    keys = {refkey(x) for x in (item, a["ball"], b["ball"])}
    assert len(keys) == 3 and set(s.snapshot(p).records) == keys


def test_two_consecutive_private_spawns_receive_distinct_live_references_and_both_must_be_removed_before_retirement(
    s,
):
    p = s.place("public")
    a, b = [s.spawn(p, -1)["ball"] for _ in range(2)]
    assert a != b
    for ball in (a, b):
        expect("FAILED_PRECONDITION", s.retire, p)
        s.control(p, ball, remove={})
    s.retire(p)
    expect("NOT_FOUND", s.resolve, "public")


def test_an_omitted_object_id_rejects_spawn_while_explicit_zero_allocates_a_nonitem(s):
    p = s.place("public")
    expect("INVALID_ARGUMENT", s.spawn, p, OMIT)
    assert not s.snapshot(p).records
    assert refkey(s.spawn(p, 0)["ball"])[0] < 0


def test_a_duplicate_spawn_of_a_live_item_under_a_fresh_command_id_returns_already_exists_and_preserves_its_motion(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 81, velocityMps={"x": 30})["ball"]
    expect("ALREADY_EXISTS", s.spawn, p, 81, positionM={"y": 1234})
    state = s.snapshot(p).records[refkey(ship)]["state"]
    assert vector(state["positionM"])[1] == 0 and vector(state["velocityMps"])[0] > 0


def test_removing_and_respawning_an_item_in_one_tick_replaces_the_old_generation_with_a_distinct_live_generation(
    s,
):
    p = s.place("public")
    a = s.spawn(p, 31)["ball"]
    removed, born = s.batch(
        p, [s.request(p, "control", {"subject": a, "remove": {}}), s.spawn_request(p, 31)]
    )
    b = born["ball"]
    assert refkey(b)[0] == 31 and refkey(b)[1] > refkey(a)[1]
    f = s.at(p, removed["committedTick"])
    assert f.removals == [a] and set(f.records) == {refkey(b)}


def test_a_delayed_control_for_a_removed_generation_returns_not_found_and_preserves_the_replacement_trajectory(
    s,
):
    p = s.place("public")
    old = s.spawn(p, 1)["ball"]
    s.control(p, old, remove={})
    new = s.spawn(p, 1, velocityMps={"y": 50})["ball"]
    expect("NOT_FOUND", s.control, p, old, gotoDirection={"x": 1})
    state = s.snapshot(p).records[refkey(new)]["state"]
    assert vector(state["velocityMps"])[1] > 0 and vector(state["positionM"])[0] == 0


def test_a_delayed_follow_request_for_a_reused_target_id_cannot_follow_its_new_generation(s):
    p = s.place("public")
    ego, old = [s.spawn(p, i, positionM={"x": i * 10})["ball"] for i in (1, 2)]
    s.control(p, old, remove={})
    new = s.spawn(p, 2, positionM={"x": 40})["ball"]
    expect("NOT_FOUND", s.control, p, ego, follow={"target": old})
    assert s.snapshot(p, ego).records[refkey(ego)]["mode"] != "BALL_MODE_FOLLOW"
    s.control(p, ego, follow={"target": new})


def test_removing_then_respawning_a_cloaked_item_starts_a_new_lifetime_without_its_old_cloak_or_target(s):
    p = s.place("public")
    target, old = [s.spawn(p, i, positionM={"x": 10 * i})["ball"] for i in (1, 2)]
    s.control(p, old, follow={"target": target})
    s.control(p, old, cloak={"mode": "CLOAK_MODE_GM"})
    assert s.snapshot(p).records[refkey(old)]["isCloaked"]
    s.control(p, old, remove={})
    new = s.spawn(p, 2, positionM={"x": 20})["ball"]
    assert new != old and not s.snapshot(p).records[refkey(new)].get("isCloaked", False)
    assert s.snapshot(p, target).records[refkey(new)]["mode"] != "BALL_MODE_FOLLOW"


def test_a_rejected_spawn_does_not_consume_the_first_visible_generation_of_the_corrected_item(s):
    p = s.place("public")
    expect("INVALID_ARGUMENT", s.spawn, p, 415, radiusM=-1)
    assert not s.snapshot(p).records
    assert refkey(s.spawn(p, 415)["ball"]) == (415, 1)


def test_a_future_generation_and_a_never_spawned_subject_return_not_found_without_affecting_other_balls(s):
    p = s.place("public")
    ego = s.spawn(p, 9, isFree=False)["ball"]
    for ref in ({**ego, "generation": str(int(ego["generation"]) + 1)}, {**ego, "ballId": "10"}):
        expect("NOT_FOUND", s.control, p, ref, remove={})
    f = s.snapshot(p)
    assert set(f.records) == {refkey(ego)} and vector(f.upserts[0]["state"]["positionM"]) == (0, 0, 0)


def test_the_same_numeric_ball_id_in_two_live_matches_can_be_removed_in_one_while_the_other_keeps_moving(s):
    a, b = s.place("a"), s.place("b")
    one = s.spawn(a, 21, "a")["ball"]
    two = s.spawn(b, 21, "b", velocityMps={"z": 30})["ball"]
    s.control(a, one, remove={})
    assert not s.snapshot(a).records
    with s.watch(b, two) as feed:
        before, after = feed.frame(), feed.frame()
        assert (
            vector(after.records[refkey(two)]["positionM"])[2]
            > vector(before.records[refkey(two)]["positionM"])[2]
        )


def test_a_retired_match_id_cannot_address_the_new_match_even_when_system_affinity_item_id_and_generation_coincide(
    s,
):
    old = s.place("public")
    a = s.spawn(old, 9)["ball"]
    s.control(old, a, remove={})
    s.retire(old)
    new = s.place("public")
    b = s.spawn(new, 9)["ball"]
    assert a == b and old["authority"]["matchId"] != new["authority"]["matchId"]
    req = s.request(old, "control", {"subject": a, "remove": {}})
    expect(("FAILED_PRECONDITION", "NOT_FOUND"), s.apply, new, req)
    assert refkey(b) in s.snapshot(new).records


def test_a_subject_and_target_in_different_matches_cannot_establish_a_follow_relation_by_reusing_their_numeric_ids(
    s,
):
    a, b = s.place("a"), s.place("b")
    subject = s.spawn(a, 1, "a")["ball"]
    s.spawn(b, 1, "b")
    target = s.spawn(b, 2, "b")["ball"]
    expect("NOT_FOUND", s.control, a, subject, follow={"target": target})
    assert s.snapshot(a, subject).records[refkey(subject)]["mode"] != "BALL_MODE_FOLLOW"


def test_a_replicated_nonitem_with_a_negative_id_can_be_steered_but_cannot_be_chosen_as_a_follow_or_orbit_target(
    s,
):
    p = s.place("public")
    item, nonitem = [s.spawn(p, i)["ball"] for i in (1, 0)]
    s.control(p, nonitem, gotoDirection={"x": 1})
    assert s.snapshot(p).records[refkey(nonitem)]["state"]["mode"] == "BALL_MODE_GOTO"
    for action in ("follow", "orbit"):
        expect("FAILED_PRECONDITION", s.control, p, item, **{action: {"target": nonitem}})


CASES = suite(list(globals().values()))
