"""Externally clocked physics and actual rendered client curves."""

import math
from .world import World, catalog, near, rejected


def contact(ctx):
    p = World(ctx, interval=250)
    p.settings(useIterativeCollision=True)
    for i, sign in ((1, 1), (2, -1)):
        p.ship(i, pos=(-10 * sign, 0, 0), vel=(60 * sign, 0, 0), mass=1e7, massive=True)
    return p


def display(ctx):
    p = World(ctx)
    p.ship(1, pos=(100, 8, 1), free=False)
    p.ship(2, pos=(112, 5, 6))
    p.set(ego=1)
    return p


def sample(p, t, i=2):
    return p.request("sample", ball=i, timestamp=round(t * 10_000_000))


def display_run(ctx, fps):
    p = display(ctx)
    p.goto(2, (0.6, 0.8, 0))
    states = []
    for tick in range(1, 6):
        p.step()
        for frame in range(fps):
            position, rotation = sample(p, tick + 1 + frame / fps)
            assert all(math.isfinite(x) for x in position + rotation)
        states.append(p.motion(2))
    return states


def test_two_externally_clocked_runs_with_the_same_commands_and_tick_interval_produce_the_same_motion_and_contact_ticks(
    ctx,
):
    a = contact(ctx).trace(5, (1, 2))
    b = contact(ctx).trace(5, (1, 2))
    near(a, b)
    assert a[0][0][3] < 0 < a[0][1][3]


def test_a_manually_clocked_empty_park_remains_at_tick_zero_until_the_first_step_and_advances_exactly_once_per_step(
    ctx,
):
    p = World(ctx, interval=125)
    assert p.get(None, "currentTime", "time") == [0, 0]
    assert [p.step() for _ in range(3)] == [1, 2, 3]
    assert p.get(None, "time") == [3750000]


def test_a_quarter_second_manual_tick_advances_simulation_time_by_250_milliseconds_and_publishes_one_completed_tick(
    ctx,
):
    p = World(ctx, interval=250)
    assert p.step() == 1
    assert p.get(None, "currentTime", "time", "tickInterval") == [1, 2500000, 250]


def test_one_second_manual_steps_reproduce_the_legacy_scheduler_after_priming_for_an_uninterrupted_flight(
    ctx,
):
    m = World(ctx, "manual", interval=1000)
    legacy = World(ctx, "legacy")
    for p in (m, legacy):
        p.ship()
        p.goto()
    legacy.call("Start")
    for i in range(1, 8):
        assert legacy.request("clock", milliseconds=0 if i == 1 else 1000) == i
        assert m.step() == i
        near(m.motion(), legacy.motion())


def test_changing_the_fixed_interval_after_a_ship_is_admitted_is_refused_and_the_original_clock_continues(
    ctx,
):
    p = World(ctx, interval=250)
    p.ship()
    rejected(lambda: p.call("ConfigureFixedTicks", 100))
    assert p.step() == 1 and p.get(None, "time", "tickInterval") == [2500000, 250]


def test_a_zero_negative_or_unrepresentable_fixed_interval_is_refused_before_any_ship_or_clock_is_changed(
    ctx,
):
    p = World(ctx)
    for interval in (0, -1, 214749, 2**40):
        rejected(lambda: p.call("ConfigureFixedTicks", interval))
        assert (
            p.get(None, "time", "currentTime", "tickInterval") == [0, 0, 1000]
            and p.request("ids") == []
        )
    p.call("ConfigureFixedTicks", 500)
    assert p.step() == 1


def test_a_manual_step_while_the_legacy_scheduler_is_running_cannot_advance_physics_a_second_time(
    ctx,
):
    p = World(ctx)
    p.ship()
    p.goto()
    p.call("Start")
    assert p.request("clock", milliseconds=0) == 1
    before = p.motion()
    rejected(lambda: p.step())
    near(p.motion(), before)
    assert p.request("clock", milliseconds=1000) == 2


def test_a_ship_stepped_at_a_supported_subsecond_interval_moves_the_reference_distance_for_that_interval(
    ctx,
):
    p = World(ctx, interval=250)
    p.ship()
    p.goto()
    p.step()
    v = 100 * (1 - math.exp(-0.25))
    near(p.motion(), [25 - v, 0, 0, v, 0, 0])


def test_a_collision_at_a_subsecond_interval_advances_positions_and_velocities_in_the_same_tick_as_the_contact(
    ctx,
):
    p = contact(ctx)
    p.step()
    near(p.motion(1), [-8.722090214, 0, 0, -58.51859472, 0, 0])
    near(p.motion(2), [8.722090214, 0, 0, 58.51859472, 0, 0])
    assert p.get(None, "currentTime") == [1]


def test_an_empty_ego_reports_the_origin_and_selecting_a_live_ego_moves_the_reference_position_to_that_ship(
    ctx,
):
    p = World(ctx)
    near(p.call("GetCurrentEgoPos"), [0, 0, 0])
    p.ship(1, pos=(34, -11, 52), free=False)
    p.set(ego=1)
    near(p.call("GetCurrentEgoPos"), [34, -11, 52])


def test_two_clients_sampling_the_same_flight_at_different_display_rates_receive_the_same_authoritative_tick_endpoints(
    ctx,
):
    slow = display_run(ctx, 12)
    fast = display_run(ctx, 60)
    near(slow, fast)
    assert fast[-1][1] > fast[0][1] and fast[-1][4] > 50


def test_interpolating_the_same_position_and_heading_many_times_between_ticks_never_changes_the_following_authoritative_state(
    ctx,
):
    untouched = display_run(ctx, 0)
    frequent = display_run(ctx, 41)
    near(frequent, untouched)
    assert frequent[-1][0] > frequent[0][0]


def test_a_render_sample_between_adjacent_stationary_ticks_keeps_the_same_relative_position_and_orientation(
    ctx,
):
    p = display(ctx)
    p.step(3)
    samples = [sample(p, t) for t in (4.1, 4.35, 4.8, 4.99)]
    for position, rotation in samples:
        near(position, [12, -3, 5])
        near(abs(sum(a * b for a, b in zip(rotation, samples[0][1]))), 1)


def test_interpolating_a_heading_across_a_full_turn_takes_the_reference_short_arc_without_a_spurious_flip(
    ctx,
):
    p = World(ctx)
    p.settings(useDynamicalOrientation=True)
    p.ship(1, free=False)
    p.ship(2, pos=(8, 0, 0), mass=1e8)
    p.set(ego=1)
    p.step(2)
    half = math.radians(359 / 2)
    p.call("SetBallRotation", 2, 0, math.sin(half), 0, math.cos(half))
    p.call("SetBallAngularVelocity", 2, 0, math.radians(2), 0)
    p.step()
    angles = []
    for fraction in (0, 0.25, 0.5, 0.75, 1):
        q = sample(p, 4 + fraction)[1]
        near(math.hypot(*q), 1)
        angles.append(math.degrees(math.atan2(2 * q[3] * q[1], 1 - 2 * q[1] ** 2)))
    near(angles, [-1, -0.5, 0, 0.5, 1], abs_tol=0.011)


def test_a_client_sampling_after_a_teleport_uses_the_corrected_reference_frame_on_the_next_tick(
    ctx,
):
    p = display(ctx)
    p.step(2)
    near(sample(p, 3.8)[0], [12, -3, 5])
    p.place(1, 750, 30, -2)
    p.step()
    near(sample(p, 4.8)[0], [-638, -25, 8])


def test_a_lost_ego_during_interpolation_does_not_move_a_reconnected_client_relative_to_the_previous_ship(
    ctx,
):
    p = display(ctx)
    p.step(2)
    near(sample(p, 3.8)[0], [12, -3, 5])
    p.call("RemoveBall", 1, 0)
    p.step(2)
    p.ship(3, pos=(-200, 90, 4), free=False)
    p.set(ego=3)
    p.step()
    near(sample(p, 6.8)[0], [312, -85, 2])


CASES = catalog(globals())
