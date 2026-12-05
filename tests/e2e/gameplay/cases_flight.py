"""Flight controls observed at the public tick boundary."""

import math
from .world import World, catalog, near


def flight(ctx, **props):
    p = World(ctx)
    p.ship(**props)
    return p


def endpoints(p, n=8):
    return [t[0] for t in p.trace(n)]


def speed_curve(t, max_speed=100, tau=1):
    return max_speed * (1 - math.exp(-t / tau))


def steady_path(p, direction, n=8):
    p.goto(direction=direction)
    return endpoints(p, n)


def test_a_stopped_free_ball_without_applied_force_remains_at_the_same_position_for_one_thousand_ticks(
    ctx,
):
    p = flight(ctx, pos=(7, -13, 29))
    p.step(1000)
    near(p.motion(), (7, -13, 29, 0, 0, 0))


def test_a_ship_accelerates_from_rest_toward_a_fixed_destination_with_positions_and_velocities_matching_the_reference_flight(
    ctx,
):
    p = flight(ctx)
    p.call("GotoPoint", 1, 1e9, 0, 0)
    for t, row in enumerate(endpoints(p), 1):
        near(row, (100 * t - speed_curve(t), 0, 0, speed_curve(t), 0, 0))


def test_giving_scaled_versions_of_the_same_nonzero_direction_to_identical_ships_produces_the_same_trajectory(
    ctx,
):
    a = steady_path(flight(ctx), (1, 2, -3))
    b = steady_path(flight(ctx), (7, 14, -21))
    near(a, b)
    assert a[-1][1] > 100 and a[-1][2] < -100


def test_directing_a_ship_diagonally_uses_the_same_cruise_speed_as_directing_it_along_one_axis(ctx):
    a = steady_path(flight(ctx), (1, 0, 0), 25)[-1]
    b = steady_path(flight(ctx), (1, 1, 1), 25)[-1]
    near(math.hypot(*a[3:]), 100)
    near(math.hypot(*b[3:]), 100)
    near(b[3:], [100 / math.sqrt(3)] * 3)


def test_reversing_course_at_cruise_speed_brakes_the_ship_before_its_velocity_reverses(ctx):
    p = flight(ctx, mass=4e6)
    p.goto()
    p.step(60)
    p.goto(direction=(-1, 0, 0))
    vx = [r[3] for r in endpoints(p)]
    assert 100 > vx[0] > vx[1] > 0 > vx[2] > vx[-1]


def test_stopping_a_moving_ship_reduces_speed_over_successive_ticks_and_preserves_its_braking_distance(
    ctx,
):
    p = flight(ctx, vel=(80, 0, 0), mass=3e6)
    p.call("Stop", 1)
    for t, row in enumerate(endpoints(p), 1):
        near(row, (240 * (1 - math.exp(-t / 3)), 0, 0, 80 * math.exp(-t / 3), 0, 0))


def test_repeated_stop_commands_during_braking_produce_the_same_stopping_path_as_one_stop(ctx):
    def brake(repeated):
        p = flight(ctx, vel=(80, 20, -8), mass=3e6)
        p.call("Stop", 1)
        rows = []
        for _ in range(8):
            if repeated:
                p.call("Stop", 1)
            p.step()
            rows.append(p.motion())
        return rows

    single = brake(False)
    near(single, brake(True))
    assert 0 < single[-1][3] < single[0][3]


def test_replacing_a_destination_while_in_flight_redirects_the_ship_from_its_current_position_and_velocity(
    ctx,
):
    p = flight(ctx, mass=3e6)
    p.call("GotoPoint", 1, 1e7, 0, 0)
    p.step(4)
    old = p.motion()
    p.call("GotoPoint", 1, old[0], 1e7, 0)
    near(p.motion(), old)
    after = endpoints(p)
    assert old[3] > after[0][3] > 0 and after[0][4] > 0
    assert after[-1][4] > after[-1][3] and after[-1][1] > after[0][1]


def test_setting_a_zero_cruise_fraction_while_moving_allows_inertia_to_decay_without_reversing_the_ship(
    ctx,
):
    p = flight(ctx, vel=(45, 0, 0))
    p.goto()
    p.call("SetSpeedFraction", 1, 0)
    for t, row in enumerate(endpoints(p), 1):
        near(row[3:], (45 * math.exp(-t), 0, 0))


def test_cruising_at_half_speed_in_unobstructed_space_converges_to_half_the_configured_maximum_speed(
    ctx,
):
    p = flight(ctx)
    p.call("SetSpeedFraction", 1, 0.5)
    r = steady_path(p, (1, 0, 0), 30)
    near(r[-1][3:], (50, 0, 0))
    assert 0 < r[0][3] < r[-1][3]


def test_increasing_mass_at_fixed_agility_and_thrust_delays_acceleration_in_the_reference_flight(
    ctx,
):
    a = steady_path(flight(ctx, mass=1e6), (1, 0, 0))
    b = steady_path(flight(ctx, mass=4e6), (1, 0, 0))
    for i, (light, heavy) in enumerate(zip(a, b), 1):
        near(heavy[3], speed_curve(i, tau=4))
        assert 0 < heavy[3] < light[3]


def test_changing_agility_midflight_reproduces_the_reference_speed_curve_on_subsequent_ticks(ctx):
    p = flight(ctx)
    p.goto()
    p.step(2)
    v0 = p.motion()[3]
    p.call("SetBallAgility", 1, 4)
    for t, row in enumerate(endpoints(p), 1):
        near(row[3], 100 - (100 - v0) * math.exp(-t / 4))


def test_legacy_speed_fractions_above_one_and_below_zero_produce_the_same_flights_as_one_and_zero_respectively(
    ctx,
):
    def run(fraction):
        p = flight(ctx, vel=(12, 0, 0))
        p.call("SetSpeedFraction", 1, fraction)
        return steady_path(p, (1, 0, 0))

    near(run(1.7), run(1.0))
    near(run(-0.2), run(0.0))


def test_legacy_negative_mass_radius_agility_and_speed_updates_preserve_the_last_valid_flight_properties(
    ctx,
):
    p = flight(ctx)
    fields = ("mass", "radius", "Agility", "maxVelocity")
    before = p.get(1, *fields)
    for op in ("SetBallMass", "SetBallRadius", "SetBallAgility", "SetMaxSpeed"):
        p.call(op, 1, -3)
    near(p.get(1, *fields), before)
    near(steady_path(p, (1, 0, 0))[0][3], speed_curve(1))


def test_a_stationary_fixed_ball_keeps_its_position_while_a_free_ball_with_the_same_flight_command_accelerates(
    ctx,
):
    p = flight(ctx, free=False)
    p.ship(2, pos=(0, 50, 0))
    p.goto(1)
    p.goto(2)
    p.step(4)
    near(p.motion(1), [0] * 6)
    assert p.motion(2)[0] > 100 and p.motion(2)[3] > 90


def test_rotating_an_unobstructed_flight_and_its_destination_by_ninety_degrees_rotates_the_observed_path_by_ninety_degrees(
    ctx,
):
    def rotated(x, y):
        p = flight(ctx)
        p.call("GotoPoint", 1, x, y, 3000)
        return endpoints(p)

    for a, b in zip(rotated(9000, 8000), rotated(-8000, 9000)):
        near(b, (-a[1], a[0], a[2], -a[4], a[3], a[5]))


def test_small_steering_changes_at_astronomical_coordinates_remain_visible_within_the_declared_position_tolerance(
    ctx,
):
    def run(x):
        p = flight(ctx, pos=(x, x, x))
        p.call("GotoPoint", 1, x + 100000, x + 100, x)
        return endpoints(p)[-1]

    small, large = run(0), run(1e12)
    near([x - 1e12 for x in large[:3]], small[:3], abs_tol=0.001, rel_tol=0)
    assert large[1] - 1e12 > 0.5


def test_two_observers_of_the_same_ship_agree_on_its_position_and_velocity_after_retargeting_during_braking(
    ctx,
):
    p = flight(ctx)
    p.goto()
    p.step(5)
    p.call("Stop", 1)
    p.step()
    p.call("GotoPoint", 1, 100, 8000, 20)
    p.step()
    observed = p.motion()
    snapshot = p.request("save")
    other = World(ctx, "second")
    other.request("load", bytes=snapshot)
    near(other.motion(), observed, abs_tol=2e-5)
    assert observed[4] > 0 and observed[3] > 0


CASES = catalog(globals())
