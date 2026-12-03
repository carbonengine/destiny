from .client import RpcError, expect, parallel, refkey, suite, vector


def joined(s, p, keys):
    for key in keys:
        assert s.resolve(key) == p


def absent(s, keys):
    for key in keys:
        expect("NOT_FOUND", s.resolve, key)


def test_placing_two_unbound_affinities_returns_one_authority_that_accepts_a_spawn_for_each_key(s):
    p = s.place("fleet", "escort")
    for i, key in enumerate(("fleet", "escort"), 1):
        assert s.spawn(p, i, key)["committedBy"] == p["authority"]
    assert len(s.snapshot(p).records) == 2


def test_resolving_each_key_after_joint_placement_returns_the_same_match_and_usable_endpoints(s):
    p = s.place("fleet", "escort")
    for i, key in enumerate(("fleet", "escort"), 1):
        route = s.resolve(key)
        assert route == p
        ball = s.spawn(route, i, key)["ball"]
        assert refkey(ball) in s.snapshot(route, ball).records


def test_placing_repeated_or_reordered_keys_preserves_the_original_match_and_epoch(s):
    p = s.place("fleet", "escort", "escort")
    assert s.place("escort", "fleet") == s.place("fleet", "fleet", "escort") == p


def test_placing_an_existing_key_with_a_new_key_routes_both_to_the_existing_match_even_when_it_is_busy(s):
    p = s.place("fleet")
    ball = s.spawn(p, 1, "fleet", velocityMps={"x": 20})["ball"]
    with s.watch(p, ball) as feed:
        feed.frame()
        assert s.place("fleet", "reinforcement") == p
        joined(s, p, ["reinforcement", "fleet"])
        assert refkey(ball) in feed.frame().records


def test_extending_a_match_through_a_chain_of_overlapping_keys_binds_both_ends_to_the_same_match(s):
    keys = ["fleet", "escort", "reinforcement", "convoy"]
    p = s.place(keys[0])
    for a, b in zip(keys, keys[1:]):
        assert s.place(a, b) == p
    joined(s, p, keys)


def test_simultaneous_placements_sharing_an_unbound_key_return_one_match_and_bind_both_nonshared_keys(s):
    a, b = parallel(lambda: s.place("a", "common"), lambda: s.place("common", "b"))
    assert a == b
    joined(s, a, ["a", "common", "b"])


def test_a_bridge_request_racing_two_disjoint_placements_either_joins_all_keys_or_rejects_without_partial_rebinding(
    s,
):
    a, b, bridge = parallel(
        lambda: s.place("a", "aa"),
        lambda: s.place("b", "bb"),
        lambda: s.place("a", "bridge", "b"),
        errors=True,
    )
    assert not isinstance(a, RpcError) and not isinstance(b, RpcError)
    if isinstance(bridge, RpcError):
        assert bridge.code == "FAILED_PRECONDITION" and a != b
        joined(s, a, ["a", "aa"])
        joined(s, b, ["b", "bb"])
        absent(s, ["bridge"])
    else:
        assert a == b == bridge
        joined(s, a, ["a", "aa", "bridge", "b", "bb"])


def test_requesting_keys_from_two_live_matches_returns_failed_precondition_and_keeps_each_original_route(s):
    a, b = s.place("a"), s.place("b")
    expect("FAILED_PRECONDITION", s.place, "a", "b")
    assert s.resolve("a") == a and s.resolve("b") == b and a != b


def test_a_rejected_bridge_between_live_matches_leaves_the_requests_previously_unbound_key_unresolved(s):
    s.place("a")
    s.place("b")
    expect("FAILED_PRECONDITION", s.place, "a", "new", "b")
    absent(s, ["new"])


def test_placing_a_public_fleet_and_an_escort_through_a_shared_key_allows_their_ships_to_collide_in_the_same_tick(
    s,
):
    p = s.place("public", "fleet")
    assert s.place("escort", "fleet") == p
    left = s.spawn_request(
        p, 1, "public", positionM={"x": -2}, velocityMps={"x": 8}, radiusM=5, isMassive=True
    )
    right = s.spawn_request(
        p, 2, "escort", positionM={"x": 2}, velocityMps={"x": -8}, radiusM=5, isMassive=True
    )
    a, b = s.batch(p, [left, right])
    frame = s.at(p, a["committedTick"])
    one = frame.records[refkey(a["ball"])]["state"]
    two = frame.records[refkey(b["ball"])]["state"]
    assert vector(one["velocityMps"])[0] < vector(two["velocityMps"])[0], (one, two)


def test_isolated_matches_in_one_system_can_use_the_same_ball_id_without_cross_match_motion_or_visibility(s):
    a, b = s.place("a"), s.place("b")
    one = s.spawn(a, 21, "a", positionM={"x": 900}, isGlobal=True)["ball"]
    two = s.spawn(b, 21, "b", isFree=False, isGlobal=True)["ball"]
    s.control(a, one, gotoDirection={"x": 1})
    astate, bstate = s.snapshot(a, one), s.snapshot(b, two)
    assert set(astate.records) == {refkey(one)} and set(bstate.records) == {refkey(two)}
    assert vector(astate.upserts[0]["positionM"])[0] >= 900
    assert vector(bstate.upserts[0]["positionM"]) == (0, 0, 0)


def test_identical_affinity_keys_in_different_solar_systems_resolve_to_distinct_matches(s):
    a, b = s.place("fleet"), s.place("fleet", system=int(s.system) + 1)
    assert a["authority"]["matchId"] != b["authority"]["matchId"]
    assert s.resolve("fleet") == a and s.resolve("fleet", system=int(s.system) + 1) == b


def test_case_distinct_and_unicode_distinct_affinity_keys_can_be_placed_and_resolved_independently(s):
    keys = ["Fleet", "fleet", "caf\u00e9", "cafe\u0301"]
    routes = [s.place(k) for k in keys]
    assert len({p["authority"]["matchId"] for p in routes}) == len(keys)
    assert [s.resolve(k) for k in keys] == routes


def test_an_empty_key_among_valid_keys_rejects_the_whole_placement_and_leaves_those_keys_unbound(s):
    expect("INVALID_ARGUMENT", s.place, "a", "", "b")
    absent(s, ["a", "b"])


def test_placing_no_keys_or_a_nonpositive_solar_system_returns_invalid_argument_without_creating_a_route(s):
    expect("INVALID_ARGUMENT", s.place)
    for system in (0, -1):
        expect("INVALID_ARGUMENT", s.place, "bad", system=system)
    absent(s, ["bad"])


def test_an_affinity_at_the_supported_byte_limit_resolves_and_one_byte_over_it_leaves_no_binding(s):
    limit = int(s.profile.get("affinity_byte_limit", 1024))
    key = "é" * (limit // 2) + "a" * (limit % 2)
    assert len(key.encode()) == limit
    assert s.place(key) == s.resolve(key)
    expect("INVALID_ARGUMENT", s.place, key + "x", "companion")
    absent(s, ["companion"])


def test_resolving_an_unknown_key_returns_not_found_without_consuming_the_last_available_match(s):
    with s.settings(available_workers=1):
        absent(s, ["unknown"])
        joined(s, s.place("last"), ["last"])
        expect("RESOURCE_EXHAUSTED", s.place, "extra")


def test_with_one_place_left_concurrent_disjoint_groups_get_at_most_one_new_match_and_the_loser_keeps_no_partial_binding(
    s,
):
    with s.settings(available_workers=1):
        groups = [("a", "aa"), ("b", "bb")]
        outcomes = parallel(*(lambda g=g: s.place(*g) for g in groups), errors=True)
        assert sum(isinstance(o, RpcError) for o in outcomes) == 1
        for g, o in zip(groups, outcomes):
            if isinstance(o, RpcError):
                assert o.code == "RESOURCE_EXHAUSTED"
                absent(s, g)
            else:
                joined(s, o, g)


def test_with_no_eligible_capacity_a_new_group_gets_resource_exhausted_while_existing_members_can_still_join_their_match(
    s,
):
    p = s.place("fleet")
    with s.settings(available_workers=0):
        expect("RESOURCE_EXHAUSTED", s.place, "new", "other")
        absent(s, ["new", "other"])
        assert s.place("fleet", "new") == p


def test_capacity_returning_after_failed_placement_allows_all_requested_keys_to_be_placed_together(s):
    with s.settings(available_workers=0):
        expect("RESOURCE_EXHAUSTED", s.place, "a", "b")
        absent(s, ["a", "b"])
    joined(s, s.place("a", "b"), ["a", "b"])


def test_retrying_a_placement_after_its_reply_is_lost_resolves_to_the_same_authority_and_keeps_remaining_capacity_available(
    s,
):
    with s.settings(available_workers=2):
        uri = s.fixture(
            "one_shot_proxy",
            method="PlaceTogether",
            fault="drop_reply",
            upstream=s.profile["matchmaker"][s.binding],
            binding=s.binding,
        )["uri"]
        try:
            s.place("a", uri=uri)
        except (ConnectionError, OSError, RpcError):
            pass
        else:
            raise AssertionError("fault proxy returned a placement reply")
        observed = s.resolve("a")
        assert s.place("a") == observed
        assert s.place("b") != observed


def test_a_match_does_not_accept_interactions_between_groups_after_their_joint_placement_was_rejected(s):
    a, b = s.place("a"), s.place("b")
    one, two = s.spawn(a, 1, "a")["ball"], s.spawn(b, 2, "b")["ball"]
    expect("FAILED_PRECONDITION", s.place, "a", "b")
    expect("NOT_FOUND", s.control, a, one, follow={"target": two})
    assert refkey(two) not in s.snapshot(a, one).records


def test_draining_and_retiring_an_isolated_encounter_allows_its_released_key_to_join_the_live_public_match(s):
    public, isolated = s.place("public"), s.place("encounter")
    ship = s.spawn(isolated, 9, "encounter")["ball"]
    expect("FAILED_PRECONDITION", s.place, "encounter", "public")
    s.control(isolated, ship, remove={})
    s.retire(isolated)
    assert s.place("encounter", "public") == public
    assert s.spawn(public, 9, "encounter")["committedBy"] == public["authority"]


def test_a_fleet_and_its_reinforcements_remain_on_one_authority_after_crossing_visibility_bubbles_far_from_their_spawn(
    s,
):
    p = s.place("public", "fleet")
    ball = s.spawn(p, 12, "fleet", isGlobal=True, massKg=1000, maxSpeedMps=8e8, speedFraction=1)["ball"]
    before = s.snapshot(p).records[refkey(ball)]
    s.control(p, ball, gotoDirection={"x": 1})
    with s.watch(p) as feed:
        for _ in range(int(s.profile.get("movement_ticks", 120))):
            records = feed.frame().records
            if refkey(ball) in records:
                record = records[refkey(ball)]
                if (
                    record.get("bubbleId") != before.get("bubbleId")
                    and abs(vector(record["state"]["positionM"])[0]) > 1e6
                ):
                    break
        else:
            raise AssertionError("fleet never crossed a distant bubble")
    assert s.place("fleet", "reinforcements") == p
    assert s.spawn(p, 13, "reinforcements")["committedBy"] == p["authority"]


def test_a_ship_cannot_enter_an_encounter_that_would_make_two_active_authorities_responsible_for_its_immediate_interactions(
    s,
):
    a, b = s.place("public"), s.place("isolated")
    ball = s.spawn(a, 7)["ball"]
    s.spawn(b, 8, "isolated")
    expect("FAILED_PRECONDITION", s.place, "public", "isolated")
    expect("FAILED_PRECONDITION", s.spawn, b, 7, "public")
    assert refkey(ball) not in s.snapshot(b).records and refkey(ball) in s.snapshot(a).records


def test_a_new_encounter_whose_scout_can_immediately_affect_a_public_ship_is_placed_with_the_public_ship_before_admission(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 1)["ball"]
    expect("FAILED_PRECONDITION", s.spawn, p, 2, "scout")
    assert s.place("scout", "public") == p
    scout = s.spawn(p, 2, "scout", positionM={"x": 10})["ball"]
    s.control(p, scout, follow={"target": ship})
    assert s.snapshot(p, scout).records[refkey(scout)]["mode"] == "BALL_MODE_FOLLOW"


CASES = suite(list(globals().values()))
