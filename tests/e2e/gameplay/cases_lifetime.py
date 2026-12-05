"""Legacy host clock, public lifetime handles and session separation."""

from .world import STOP, World, catalog, near


def primed(ctx, master=False):
    p = World(ctx, master=master)
    p.ship()
    p.goto()
    p.call("Start")
    assert clock(p, 0) == 1
    return p


def clock(p, ms):
    return p.request("clock", milliseconds=ms)


def encounter(p):
    p.ship(1, pos=(-8, 0, 0), vel=(20, 0, 0), massive=True)
    p.ship(2, pos=(8, 0, 0), vel=(-20, 0, 0), massive=True)
    p.ship(3, pos=(400, 0, 0))
    p.call("Orbit", 3, 2, 60)
    return p.trace(8, (1, 2, 3))


def test_a_newly_created_legacy_park_is_paused_at_time_zero_and_contains_no_leftover_ships(ctx):
    p = World(ctx)
    assert p.get(None, "isRunning", "time", "currentTime") == [False, 0, 0]
    assert p.request("ids") == []


def test_starting_a_primed_park_twice_does_not_double_its_tick_rate(ctx):
    p = primed(ctx)
    p.call("Start")
    assert [clock(p, 1000) for _ in range(3)] == [2, 3, 4]
    assert [r[3] for r in p.events("DoPostTick")] == [[2], [3], [4]]


def test_elapsed_time_below_one_legacy_tick_advances_neither_the_tick_count_nor_the_ships_position(
    ctx,
):
    p = primed(ctx)
    old = p.motion()
    assert clock(p, 700) == 1
    near(p.motion(), old)


def test_one_full_tick_after_a_partial_interval_advances_flight_once_and_preserves_the_remaining_fraction(
    ctx,
):
    p = primed(ctx)
    assert [clock(p, n) for n in (600, 650, 400, 450)] == [1, 2, 2, 3]
    assert [r[3] for r in p.events("DoPostTick")] == [[2], [3]]


def test_a_legacy_master_delayed_by_more_than_five_intervals_resynchronizes_without_publishing_a_burst_of_phantom_ticks(
    ctx,
):
    p = primed(ctx, master=True)
    assert clock(p, 8200) == 2
    assert [r[3] for r in p.events("DoPostTick")] == [[2]]
    assert clock(p, 500) == 2


def test_pausing_a_running_park_freezes_observed_ship_positions_and_resuming_restarts_from_the_same_state(
    ctx,
):
    p = primed(ctx)
    p.call("Pause")
    old = p.motion()
    assert clock(p, 5000) == 1
    near(p.motion(), old)
    p.call("Start")
    clock(p, 1000)
    assert p.motion()[0] > old[0] and p.get(None, "isRunning") == [True]


def test_adjusting_the_legacy_clock_offset_preserves_the_relative_motion_of_two_ships_on_the_next_step(
    ctx,
):
    def pair(offset):
        p = World(ctx)
        p.ship(1, pos=(100, 2, 3))
        p.ship(2, pos=(122, 8, 4), vel=(4, 2, -1))
        p.goto()
        p.step(3)
        p.call("AdjustTimes", offset)
        p.step()
        return [b - a for a, b in zip(p.motion(1), p.motion(2))]

    near(pair(0), pair(987650000))


def test_successive_pre_and_post_tick_notifications_bracket_the_flight_and_share_the_expected_adjacent_tick_numbers(
    ctx,
):
    p = primed(ctx)
    p.request("events")
    for name in ("DoPreTick", "DoPostTick"):
        p.request("watch", event=name, action={"op": "get", "ball": 1, "fields": ["x"]})
    initial = p.motion()[0]
    clock(p, 1000)
    rows = p.request("events")
    assert [(r[2], r[3]) for r in rows if r[2] != "callback_result"] == [
        ("DoPreTick", [1]),
        ("DoPostTick", [2]),
    ]
    x = [r[3][1][0] for r in rows if r[2] == "callback_result"]
    near(x, [initial, p.motion()[0]])
    assert x[1] > x[0]


def test_new_legacy_private_balls_and_child_shapes_receive_distinct_descending_ids_starting_at_negative_1073741825(
    ctx,
):
    p = World(ctx, master=True)
    first = p.ship(-1)
    p.ship(44, free=False)
    p.call("AddMiniBall", 2, 1, 0, 1, ball=44)
    p.call("AddMiniCapsule", -4, 0, 0, 4, 0, 0, 2, ball=44)
    p.call("AddMiniBox", 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, ball=44)
    parts = p.get(44, "miniBalls", "miniCapsules", "miniBoxes")
    assert [first] + [group[0] for group in parts] + [p.ship(-1)] == list(
        range(-1073741825, -1073741830, -1)
    )


def test_a_trusted_full_state_round_trip_preserves_distinct_positive_item_ids_and_replicated_negative_nonitem_ids(
    ctx,
):
    p = World(ctx, master=True)
    ids = [p.ship(i, pos=(j * 20, 0, 0)) for j, i in enumerate((90, 91, 0, 0))]
    assert ids[:2] == [90, 91] and len(set(ids)) == 4 and max(ids[2:]) < 0
    saved = p.request("save")
    other = World(ctx, "reader")
    other.request("load", bytes=saved)
    assert sorted(ids) == other.request("ids")
    for i in ids:
        near(other.motion(i), p.motion(i))


def test_removing_a_ship_immediately_marks_it_moribund_and_makes_it_unavailable_to_new_pursuers(
    ctx,
):
    p = World(ctx)
    p.ship(1)
    p.ship(2, pos=(200, 0, 0))
    p.call("RemoveBall", 1, 5)
    assert p.get(1, "isMoribund") == [True]
    p.call("FollowBall", 2, 1, 10)
    assert p.get(2, "mode", "followId") == [STOP, 0]


def test_a_terminal_effect_with_a_removal_delay_finishes_without_deleting_a_replacement_ship_using_the_same_id(
    ctx,
):
    p = World(ctx)
    p.ship(1)
    p.call("SetBallTroll", 1, 2)
    p.call("RemoveBall", 1, 3)
    p.call("RemoveBall", 1, 0)
    p.ship(1, pos=(200, 0, 0))
    p.goto()
    p.step(8)
    assert p.get(1, "isMoribund", "isFree") == [False, True] and p.motion()[0] > 300


def test_clearing_a_populated_park_removes_its_ships_bubbles_and_collision_geometry_before_a_new_session(
    ctx,
):
    p = World(ctx, master=True)
    p.ship(1, free=False)
    p.call("AddMiniBall", 50, 0, 0, 10, ball=1)
    p.ship(2, pos=(30, 0, 0))
    assert p.get(None, "bubbles")[0]
    p.call("ClearAll")
    assert p.request("ids") == [] and p.get(None, "bubbles") == [{}]
    p.ship(3, pos=(25, 0, 0), vel=(100, 0, 0), massive=True)
    p.step()
    assert p.motion(3)[0] > 80 and p.motion(3)[3] > 0


def test_repeated_clear_and_repopulate_cycles_leave_no_old_sensor_notifications_or_visible_followers(
    ctx,
):
    p = World(ctx)
    for n in range(3):
        i = 10 * n + 1
        p.ship(i)
        p.ship(i + 1, pos=(4, 0, 0))
        p.call("FollowBall", i + 1, i, 5)
        p.call("AddProximitySensor", i, 10, 1)
        p.step()
        assert [r[3] for r in p.events("DoProximity")] == [[i + 1, 1]]
        assert p.call("GetFollowers", i) == [i + 1]
        p.call("ClearAll")
        p.step(2)
        assert p.events("DoProximity") == [] and p.request("ids") == []


def test_a_ball_detached_from_its_park_reports_attempts_to_add_child_geometry_without_affecting_a_live_ball(
    ctx,
):
    p = World(ctx)
    p.ship(1, free=False)
    p.request("detached", handle="orphan")
    p.call("AddMiniBall", 1, 2, 3, 1, handle="orphan")
    assert [r[1] for r in p.events("BallNotInPark")] == [0]
    p.call("AddMiniBall", 4, 5, 6, 2, ball=1)
    assert len(p.get(1, "miniBalls")[0]) == 1 and p.events("BallNotInPark") == []


def test_releasing_one_of_two_parks_with_identical_item_ids_leaves_the_other_park_flying_and_queryable(
    ctx,
):
    a, b = World(ctx, "one"), World(ctx, "two")
    a.ship(4)
    b.ship(4, pos=(90, 8, 5))
    a.request("release")
    b.goto(4)
    b.step(3)
    near(b.motion(4)[1:3], (8, 5))
    assert b.motion(4)[0] > 200 and b.request("ids") == [4]


def test_an_empty_running_park_can_accept_its_first_ship_after_a_long_idle_period(ctx):
    p = World(ctx, master=True)
    p.call("Start")
    clock(p, 0)
    clock(p, 120000)
    p.ship(1)
    p.goto()
    clock(p, 1000)
    assert p.motion()[0] > 0 and p.motion()[3] > 0


def test_resetting_gameplay_settings_restores_default_orbit_and_collision_trajectories_in_a_fresh_park(
    ctx,
):
    a = World(ctx)
    baseline = encounter(a)
    a.request("release")
    p = World(ctx)
    p.settings(useNewOrbit=True, useIterativeCollision=True)
    changed = encounter(p)
    assert changed != baseline
    p.request("release")
    ctx.call("gameplay", "settings", reset=True)
    near(encounter(World(ctx)), baseline)


CASES = catalog(globals())
