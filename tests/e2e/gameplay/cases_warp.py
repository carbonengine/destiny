"""Warp phases, public host notifications and angular motion."""

import math
from .world import GOTO, ROT, STOP, WARP, World, catalog, near, rejected


def warped(ctx, distance=1e8, factor=3000, offset=0, **ship):
    p = World(ctx)
    p.ship(1, **{"vel": (100, 0, 0), "massive": True, **ship})
    p.call("WarpTo", 1, distance, 0, 0, offset, factor)
    return p


def until_exit(p, count=100):
    for n in range(1, count + 1):
        p.step()
        if p.get(1, "mode") == [STOP]:
            return n
    raise AssertionError("ship remained in warp beyond the reference window")


def dynamic(ctx, **props):
    p = World(ctx)
    p.settings(useDynamicalOrientation=True)
    p.ship(1, **props)
    return p


def test_a_short_warp_order_falls_back_to_ordinary_approach_to_the_requested_coordinates(ctx):
    p = warped(ctx, 40000, vel=(0, 0, 0))
    assert p.get(1, "mode", "gotoX", "gotoY", "gotoZ") == [GOTO, 40000, 0, 0]
    p.step(2)
    assert 0 < p.motion()[0] < 40000


def test_warp_orders_just_below_at_and_above_the_minimum_distance_match_the_reference_mode_and_exit_notification(
    ctx,
):
    for d in (99999, 100000, 100001):
        p = warped(ctx, d)
        assert p.get(1, "mode") == [GOTO if d < 100000 else WARP]
        if d >= 100000:
            until_exit(p)
        events = p.events("OnExitWarp")
        assert [r[3] for r in events] == [[1, 1 if d < 100000 else 0]]


def test_a_misaligned_ship_turns_toward_the_warp_destination_before_entering_high_speed_travel(ctx):
    p = warped(ctx, 1e9, vel=(0, 100, 0))
    rows = [r[0] for r in p.trace(12, fields=("effectStamp", "vx", "vy"))]
    align = [r for r in rows if r[0] < 0]
    assert len(align) >= 2 and align[-1][1] > align[0][1] and abs(align[-1][2]) < abs(align[0][2])
    assert any(r[0] >= 0 and r[1] > 10000 for r in rows)


def test_an_aligned_ship_crosses_the_reference_speed_threshold_before_warp_activation_is_reported(
    ctx,
):
    p = warped(ctx, 1e9, vel=(10, 0, 0))
    history = [p.motion()[3]]
    p.step()
    history.append(p.motion()[3])
    assert p.events("OnActivatingWarp") == []
    while p.get(1, "effectStamp")[0] < 0 and len(history) < 20:
        p.step()
        history.append(p.motion()[3])
    events = p.events("OnActivatingWarp")
    assert len(events) == 1
    tick = events[0][3][1]
    assert 0 < tick < len(history) and history[tick] >= 75 and history[tick - 1] < 75


def test_resubmitting_the_same_destination_during_alignment_preserves_the_original_warp_activation_tick(
    ctx,
):
    def activation(repeat):
        p = warped(ctx, 1e9, vel=(0, 100, 0))
        p.step()
        if repeat:
            p.call("WarpTo", 1, 1e9, 0, 0, 0, 3000)
        p.step(10)
        return [r[3] for r in p.events("OnActivatingWarp")]

    single = activation(False)
    assert len(single) == 1 and single[0][1] > 1 and activation(True) == single


def test_a_long_warp_matches_the_reference_acceleration_cruise_deceleration_and_exit_positions(ctx):
    p = warped(ctx, 2e12)
    rows = [r[0] for r in p.trace(36, fields=("mode", "x", "vx"))]
    for tick, x, vx in (
        (4, 8103.08374, 24309.25178),
        (8, 1318815734.48, 3956447203.45),
        (11, 788198767482.78, 448793612100),
        (14, 1877673533536.87, 122326466464.13),
        (24, 1999994446388.01, 5553612.99),
        (36, 1999999999988.447, 12.552995),
    ):
        near(rows[tick - 1][1], x, abs_tol=0.1, rel_tol=1e-11)
        near(rows[tick - 1][2], vx, abs_tol=0.01)
    assert rows[-2][0] == WARP and rows[-1][0] == STOP


def test_a_warp_with_a_nonzero_arrival_range_finishes_at_the_reference_offset_instead_of_the_destination_center(
    ctx,
):
    p = warped(ctx, 1e8, offset=12000)
    assert until_exit(p) == 21
    p.step(25)
    near(p.motion()[0], 1e8 - 12000, abs_tol=2, rel_tol=0)


def test_changing_the_permitted_warp_factor_changes_travel_time_while_preserving_the_destination(
    ctx,
):
    a = warped(ctx, 2e12, factor=3000)
    first = until_exit(a)
    a.step(20)
    first_pos = a.motion()[0]
    b = warped(ctx, 2e12, factor=6000)
    second = until_exit(b)
    b.step(20)
    assert (first, second) == (36, 19)
    near([first_pos, b.motion()[0]], [2e12, 2e12], abs_tol=20, rel_tol=0)


def test_a_ship_in_active_warp_passes_through_a_massive_obstacle_without_deflecting_it(ctx):
    p = warped(ctx, 1e8)
    p.ship(2, pos=(40000, 0, 0), radius=10000, massive=True)
    p.step()
    assert p.get(1, "isMassive") == [False]
    until_exit(p)
    near(p.motion(2), [40000, 0, 0, 0, 0, 0])
    assert p.motion()[0] > 9e7


def test_uncloaking_a_ship_in_active_warp_leaves_it_noncolliding_until_the_reference_warp_exit(ctx):
    p = warped(ctx)
    p.step()
    p.call("CloakBall", 1, 1)
    p.call("UncloakBall", 1)
    assert p.get(1, "isCloaked", "isMassive") == [False, False]
    until_exit(p)
    assert p.get(1, "isMassive") == [True]


def test_ordinary_collisions_resume_when_a_ship_finishes_warp_and_reenters_normal_flight(ctx):
    p = warped(ctx)
    until_exit(p)
    x = p.motion()[0]
    p.settings(useIterativeCollision=True)
    p.ship(2, pos=(x + 30, 0, 0), radius=5, free=False, massive=True)
    p.call("SetBallMass", 1, 1e7)
    p.call("SetBallVelocity", 1, 80, 0, 0)
    p.step()
    assert p.motion()[3] < 0 and p.motion()[0] < x + 25
    near(p.motion(2)[0], x + 30, abs_tol=0.001)


def test_an_entity_warp_in_from_rest_starts_at_warp_speed_along_the_arrival_vector(ctx):
    p = World(ctx)
    p.ship()
    p.call("EntityWarpIn", 1, 3e8, 4e8, 0, 3000)
    assert p.get(1, "mode", "isMassive") == [WARP, False]
    near(p.motion()[3:], [0.6 * 149597870700, 0.8 * 149597870700, 0])


def test_an_entity_warp_in_request_during_ordinary_goto_preserves_the_existing_approach(ctx):
    p = World(ctx)
    p.ship()
    p.call("GotoPoint", 1, 50000, 30000, 0)
    p.step()
    before = p.get(1, "mode", "gotoX", "gotoY", "gotoZ")
    p.call("EntityWarpIn", 1, 1000, 0, 0, 3000)
    after = p.get(1, "mode", "gotoX", "gotoY", "gotoZ")
    assert after == before, f"ordinary approach changed from {before} to {after}"
    p.step()
    assert p.motion()[4] > 0


def test_querying_the_position_of_a_ship_between_ticks_during_warp_leaves_its_subsequent_arrival_tick_unchanged(
    ctx,
):
    def flight(sample):
        p = warped(ctx)
        p.ship(2, free=False)
        p.set(ego=2)
        for n in range(1, 50):
            p.step()
            if sample:
                for fraction in (0.25, 0.5, 0.75):
                    position, _ = p.request(
                        "sample", ball=1, timestamp=round((n + 1 + fraction) * 1e7)
                    )
                    assert all(math.isfinite(x) for x in position)
            if p.get(1, "mode") == [STOP]:
                return n, p.motion()
        raise AssertionError("warp did not finish")

    a, b = flight(False), flight(True)
    assert a[0] == b[0] == 21
    near(a[1], b[1])


def test_with_dynamic_orientation_enabled_a_ship_turning_through_half_a_revolution_has_a_finite_unit_orientation_each_tick(
    ctx,
):
    p = dynamic(ctx)
    p.goto(1, (0, 0, 1))
    p.step(10)
    initial = p.get(1, *ROT)
    p.goto(1, (0, 0, -1))
    rows = [r[0] for r in p.trace(20, fields=ROT)]
    for q in rows:
        near(math.hypot(*q), 1, abs_tol=2e-5)
    assert abs(sum(a * b for a, b in zip(initial, rows[-1]))) < 0.03 and p.motion()[5] < -90


def test_different_quaternion_signs_for_the_same_initial_orientation_give_identical_world_directions_after_a_turn(
    ctx,
):
    def turn(sign):
        p = dynamic(ctx)
        p.call("SetBallRotation", 1, 0, sign * 0.5, 0, sign * math.sqrt(0.75))
        p.goto(1, (0, 1, 0))
        directions = []
        for _ in range(6):
            p.step()
            directions.append(p.call("GetRotatedVector", [0, 0, 1], ball=1))
        return directions

    near(turn(1), turn(-1), abs_tol=1e-5)


def test_with_dynamic_orientation_enabled_a_constant_angular_velocity_is_observed_in_radians_per_second(
    ctx,
):
    p = dynamic(ctx, mass=1e9)
    q0 = p.get(1, *ROT)
    for _ in range(6):
        p.call("SetBallAngularVelocity", 1, 0, 0.4, 0)
        p.step()
        q = p.get(1, *ROT)
        dot = abs(sum(a * b for a, b in zip(q, q0)))
        near(2 * math.acos(min(1, dot)), 0.4, abs_tol=0.001)
        near(p.get(1, "wy"), [0.4], abs_tol=0.001)
        q0 = q


def test_disabling_dynamic_orientation_refuses_angular_controls_while_linear_navigation_continues(
    ctx,
):
    p = World(ctx)
    p.settings(useDynamicalOrientation=False)
    p.ship()
    for method, args in (
        ("set_ball_angular_velocity", [1, 0, 1, 0]),
        ("set_ball_rotation", [1, 0, 0, 0, 1]),
        ("set_ball_angular_agility", [1, 2]),
    ):
        rejected(lambda: p.request("action", method=method, args=args))
    p.goto(1, (0, 0, 1))
    p.step()
    assert p.motion()[5] > 40


def test_a_vertical_change_in_heading_preserves_a_finite_orientation_and_the_commanded_direction_of_travel(
    ctx,
):
    p = dynamic(ctx)
    p.goto(1, (1, 0, 0))
    p.step(10)
    p.goto(1, (0, 1, 0))
    p.step(25)
    q = p.get(1, *ROT)
    near(math.hypot(*q), 1, abs_tol=2e-5)
    near(p.motion()[3:], [0, 100, 0], abs_tol=0.1)


CASES = catalog(globals())
