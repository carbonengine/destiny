import base64
import math

from .client import OMIT, RpcError, expect, refkey, suite, vector


def state(s, p, ref):
    return s.snapshot(p).records[refkey(ref)]["state"]


def controls(s, p, ship, actions, code="INVALID_ARGUMENT"):
    for action in actions:
        expect(code, s.control, p, ship, **action)


def path(s, key, spawn_flags, action, target=False):
    p = s.place(key)
    if target:
        other = s.spawn(p, 2, key, isFree=False, positionM={"x": 400})["ball"]
        action = {k: {"target": other, **v} for k, v in action.items()}
    ship = s.spawn(p, 1, key, speedFraction=1, **spawn_flags)["ball"]
    before = state(s, p, ship)
    receipt = s.control(p, ship, **action)
    result = []
    with s.watch(p, after=int(receipt["committedTick"]) - 1) as stream:
        for _ in range(4):
            update = stream.frame().records.get(refkey(ship))
            if update:
                before = update["state"]
            result.append(
                (
                    before["mode"],
                    vector(before["positionM"]),
                    vector(before["velocityMps"]),
                    before.get("orientation"),
                    before.get("angularVelocityRadS"),
                )
            )
    return result


def test_a_missing_authority_match_id_or_epoch_is_rejected_without_a_command_receipt_or_observed_effect(s):
    p = s.place("public")
    req = s.spawn_request(p)
    for authority in (
        None,
        {},
        {"solarSystemId": s.system, "epoch": "1"},
        {"solarSystemId": s.system, "matchId": p["authority"]["matchId"]},
    ):
        body = {k: v for k, v in req.items() if k != "authority"}
        if authority is not None:
            body["authority"] = authority
        expect("INVALID_ARGUMENT", s.apply, p, body)
    assert not s.snapshot(p).records
    assert s.apply(p, req)["commandId"] == req["commandId"]


def test_zero_and_negative_solar_system_ids_are_rejected_on_placement_resolution_and_command_submission(s):
    p = s.place("public")
    for n in ("0", "-1"):
        expect("INVALID_ARGUMENT", s.place, "bad", system=n)
        expect("INVALID_ARGUMENT", s.resolve, "public", system=n)
        req = s.spawn_request(p)
        req["authority"] = {**p["authority"], "solarSystemId": n}
        expect("INVALID_ARGUMENT", s.apply, p, req)
    assert not s.snapshot(p).records


def test_a_command_id_one_byte_short_or_long_returns_invalid_argument_and_a_valid_16_byte_id_succeeds(s):
    p = s.place("public")
    for n in (15, 17):
        expect("INVALID_ARGUMENT", s.spawn, p, 1, cid=base64.b64encode(bytes(n)).decode())
    assert not s.snapshot(p).records
    assert refkey(s.spawn(p, 1, cid=base64.b64encode(bytes(16)).decode())["ball"]) == (1, 1)


def test_an_unset_command_or_empty_control_action_returns_invalid_argument_and_the_next_valid_command_commits(
    s,
):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    req = s.spawn_request(p, 2)
    del req["spawn"]
    expect("INVALID_ARGUMENT", s.apply, p, req)
    expect("INVALID_ARGUMENT", s.control, p, ship)
    assert s.control(p, ship, stop={})["ball"] == ship


def test_a_zero_ball_id_or_zero_generation_in_a_control_is_rejected_without_selecting_any_live_ball(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    for ref in ({**ship, "ballId": "0"}, {**ship, "generation": "0"}):
        expect("INVALID_ARGUMENT", s.control, p, ref, remove={})
    assert set(s.snapshot(p).records) == {refkey(ship)}


def test_a_spawn_without_position_is_rejected_and_an_explicit_empty_position_spawns_at_the_origin(s):
    p = s.place("public")
    expect("INVALID_ARGUMENT", s.spawn, p, 1, positionM=OMIT)
    ship = s.spawn(p, 1, positionM={})["ball"]
    assert vector(state(s, p, ship)["positionM"]) == (0, 0, 0)


def test_a_spawn_with_absent_velocity_stays_at_rest_under_the_same_conditions_as_an_explicit_zero_vector(s):
    p = s.place("public")
    ships = [s.spawn(p, i, velocityMps=v, isInteractive=False)["ball"] for i, v in enumerate([OMIT, {}], 1)]
    with s.watch(p) as feed:
        first = feed.frame()
        world = first.install()
        for _ in range(3):
            for ship in ships:
                ball = world[refkey(ship)]["state"]
                assert vector(ball["positionM"]) == vector(ball["velocityMps"]) == (0, 0, 0)
            world = feed.frame().install(world)


def test_an_invalid_free_ball_mass_is_rejected_while_a_zero_mass_fixed_ball_remains_stationary(s):
    p = s.place("public")
    for mass in (0, -1):
        expect("INVALID_ARGUMENT", s.spawn, p, 1, massKg=mass, isFree=True)
    ship = s.spawn(p, 1, massKg=0, isFree=False)["ball"]
    assert vector(state(s, p, ship)["velocityMps"]) == (0, 0, 0)


def test_negative_radius_maximum_speed_and_angular_speed_each_reject_spawn_without_leaving_a_ball(s):
    p = s.place("public")
    for field in ("radiusM", "maxSpeedMps", "maxAngularSpeedRadS"):
        expect("INVALID_ARGUMENT", s.spawn, p, 42, **{field: -1})
        assert not s.snapshot(p).records


def agility(s, field):
    p = s.place("invalid")
    for v in (0, -1):
        expect("INVALID_ARGUMENT", s.spawn, p, 1, "invalid", **{field: v})
    assert not s.snapshot(p).records
    s.retire(p)
    action = {"gotoDirection": {"y": 1}}
    flags = {"maxAngularSpeedRadS": 2}
    a = path(s, "absent", flags, action)
    b = path(s, "one", {**flags, field: 1}, action)
    assert a == b and a[0][0] == "BALL_MODE_GOTO" and a[0][1] != a[-1][1]


def test_omitted_agility_uses_unit_agility_and_an_explicit_zero_or_negative_agility_rejects_spawn(s):
    agility(s, "agility")


def test_omitted_angular_agility_uses_unit_angular_agility_and_a_nonpositive_value_rejects_spawn(s):
    with s.settings(dynamical_orientation=True):
        agility(s, "angularAgility")


def test_speed_fractions_of_zero_and_one_take_effect_and_values_outside_the_closed_interval_leave_speed_unchanged(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 1, speedFraction=1)["ball"]
    s.control(p, ship, gotoDirection={"x": 1})
    s.control(p, ship, setSpeedFraction=1)
    with s.watch(p) as feed:
        moving = feed.frame().records[refkey(ship)]["state"]
        before = vector(moving["velocityMps"])[0]
        assert before > 0
        zero = s.control(p, ship, setSpeedFraction=0)
        feed.through(zero["committedTick"])
        slower = feed.frame().records.get(refkey(ship))
        after = (
            vector(slower["state"]["velocityMps"])[0]
            if slower
            else vector(state(s, p, ship)["velocityMps"])[0]
        )
        assert 0 <= after < before
    s.control(p, ship, setSpeedFraction=1)
    controls(s, p, ship, [{"setSpeedFraction": -0.01}, {"setSpeedFraction": 1.01}])
    assert vector(state(s, p, ship)["velocityMps"])[0] > after


def test_nonfinite_position_velocity_and_mass_values_are_rejected_without_interrupting_a_neighboring_balls_ticks(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 1, velocityMps={"x": 50})["ball"]
    before = s.snapshot(p)
    for val in ("NaN", "Infinity", "-Infinity"):
        for field in ("positionM", "velocityMps", "massKg"):
            expect("INVALID_ARGUMENT", s.spawn, p, 2, **{field: val if field == "massKg" else {"x": val}})
    after = s.snapshot(p)
    assert after.tick > before.tick and set(after.records) == {refkey(ship)}
    assert (
        vector(after.upserts[0]["state"]["positionM"])[0] > vector(before.upserts[0]["state"]["positionM"])[0]
    )


def test_finite_inputs_outside_the_simulators_operating_range_are_rejected_without_publishing_nonfinite_motion(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 1)["ball"]
    for field in ("positionM", "velocityMps"):
        expect("INVALID_ARGUMENT", s.spawn, p, 2, **{field: {"x": 1.7e308, "y": -1.7e308}})
    f = s.snapshot(p)
    assert set(f.records) == {refkey(ship)}
    assert all(map(math.isfinite, vector(f.upserts[0]["state"]["positionM"])))


def test_a_zero_or_nonunit_direction_is_rejected_and_the_previous_course_continues(s):
    p = s.place("public")
    ship = s.spawn(p, 1, speedFraction=1)["ball"]
    s.control(p, ship, gotoDirection={"x": 1})
    controls(s, p, ship, [{"gotoDirection": {}}, {"gotoDirection": {"y": 2}}])
    observation = state(s, p, ship)
    assert vector(observation["velocityMps"])[0] > 0 and vector(observation["positionM"])[1] == 0


def test_a_goto_point_at_the_origin_is_accepted_as_a_destination_even_when_all_components_are_zero(s):
    p = s.place("public")
    ship = s.spawn(p, 1, positionM={"x": 100000}, speedFraction=1)["ball"]
    s.control(p, ship, gotoPointM={})
    obs = state(s, p, ship)
    assert obs["mode"] == "BALL_MODE_GOTO" and vector(obs["velocityMps"])[0] < 0


def test_an_absent_target_is_rejected_and_an_unknown_or_stale_target_reference_cannot_start_an_orbit(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    old = s.spawn(p, 2)["ball"]
    s.control(p, old, remove={})
    s.spawn(p, 2)
    expect("INVALID_ARGUMENT", s.control, p, ship, orbit={})
    for target in (old, {**old, "ballId": "999"}):
        expect("NOT_FOUND", s.control, p, ship, orbit={"target": target})
    assert state(s, p, ship)["mode"] != "BALL_MODE_ORBIT"


def test_self_follow_and_self_orbit_are_rejected_and_the_subject_keeps_its_previous_course(s):
    p = s.place("public")
    ball = s.spawn(p, 1, speedFraction=1)["ball"]
    s.control(p, ball, gotoDirection={"z": 1})
    controls(s, p, ball, [{k: {"target": ball}} for k in ("follow", "orbit")], "FAILED_PRECONDITION")
    assert state(s, p, ball)["mode"] == "BALL_MODE_GOTO" and vector(state(s, p, ball)["velocityMps"])[2] > 0


def test_following_or_orbiting_a_private_cloaked_or_out_of_bubble_target_is_rejected_at_application_time(s):
    p = s.place("public")
    ship, private, cloaked = [s.spawn(p, i, positionM={"x": i * 10})["ball"] for i in (1, -1, 2)]
    distant = s.spawn(p, 3, positionM={"x": 1e10})["ball"]
    s.control(p, cloaked, cloak={"mode": "CLOAK_MODE_GM"})
    for target in (private, cloaked, distant):
        controls(s, p, ship, [{k: {"target": target}} for k in ("follow", "orbit")], "FAILED_PRECONDITION")
    assert state(s, p, ship)["mode"] not in ("BALL_MODE_FOLLOW", "BALL_MODE_ORBIT")


def test_removing_or_cloaking_a_target_earlier_in_the_same_tick_prevents_a_later_follow_from_taking_effect(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    for i, action, code in [
        (2, {"remove": {}}, "NOT_FOUND"),
        (3, {"cloak": {"mode": "CLOAK_MODE_GM"}}, "FAILED_PRECONDITION"),
    ]:
        target = s.spawn(p, i, positionM={"x": 20})["ball"]
        first, denied = s.batch(
            p,
            [
                s.request(p, "control", {"subject": target, **action}),
                s.request(p, "control", {"subject": ship, "follow": {"target": target}}),
            ],
        )
        assert first["ball"] == target and isinstance(denied, RpcError) and denied.code == code
        assert state(s, p, ship)["mode"] != "BALL_MODE_FOLLOW"


def test_a_negative_follow_or_orbit_surface_range_is_rejected_while_zero_requests_contact_distance(s):
    p = s.place("public")
    a, b = [s.spawn(p, i, positionM={"x": i * 100})["ball"] for i in (1, 2)]
    for action in ("follow", "orbit"):
        expect("INVALID_ARGUMENT", s.control, p, a, **{action: {"target": b, "surfaceRangeM": -1}})
        s.control(p, a, **{action: {"target": b, "surfaceRangeM": 0}})
        assert state(s, p, a)["mode"] == "BALL_MODE_" + action.upper()


def test_omitting_follow_or_orbit_range_matches_an_explicit_one_metre_range(s):
    for action in ("follow", "orbit"):
        a = path(s, action, {}, {action: {}}, target=True)
        b = path(s, action + "-one", {}, {action: {"surfaceRangeM": 1}}, target=True)
        assert a == b and a[0][0] == "BALL_MODE_" + action.upper()


def test_warp_without_a_destination_or_with_a_negative_minimum_range_is_rejected_without_entering_warp(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    controls(s, p, ship, [{"warpTo": {}}, {"warpTo": {"destinationM": {"x": 1e12}, "minRangeM": -1}}])
    assert state(s, p, ship)["mode"] != "BALL_MODE_WARP"


def test_a_nonpositive_warp_factor_is_rejected_and_the_ship_retains_its_previous_movement_mode(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    mode = state(s, p, ship)["mode"]
    controls(s, p, ship, [{"warpTo": {"destinationM": {"x": 1e12}, "warpFactor": v}} for v in (0, -1)])
    assert state(s, p, ship)["mode"] == mode


def test_omitting_warp_range_and_factor_matches_an_explicit_20000_metre_range_and_factor_of_20(s):
    warp = {"destinationM": {"x": 9e12}}
    a = path(s, "default", {}, {"warpTo": warp})
    b = path(s, "explicit", {}, {"warpTo": {**warp, "minRangeM": 20000, "warpFactor": 20}})
    assert a == b and a[0][0] == "BALL_MODE_WARP"


def test_an_unspecified_or_unknown_cloak_mode_is_rejected_and_the_ball_remains_visible(s):
    p = s.place("public")
    ego, ship = [s.spawn(p, i, isGlobal=True)["ball"] for i in (1, 2)]
    controls(s, p, ship, [{"cloak": {"mode": mode}} for mode in ("CLOAK_MODE_UNSPECIFIED", 99)])
    assert refkey(ship) in s.snapshot(p, ego).records


def test_a_negative_uncloak_range_is_rejected_without_changing_the_previous_cloak_state(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    expect("INVALID_ARGUMENT", s.control, p, ship, cloak={"mode": "CLOAK_MODE_NORMAL", "uncloakRangeM": -1})
    assert not s.snapshot(p).records[refkey(ship)].get("isCloaked", False)


def test_an_explicit_false_global_control_removes_global_visibility_and_an_unset_action_leaves_it_unchanged(
    s,
):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    remote = s.spawn(p, 2, positionM={"x": 1e10}, isGlobal=True)["ball"]
    expect("INVALID_ARGUMENT", s.control, p, remote)
    assert refkey(remote) in s.snapshot(p, ego).records
    changed = s.control(p, remote, setGlobal=False)
    assert s.at(p, changed["committedTick"], ego).removals == [remote]


CASES = suite(list(globals().values()))
