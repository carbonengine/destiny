"""Sphere contacts, continuous motion and independent free-flight controls."""

import itertools
import math
from .contacts import arena, body, pair, three
from .world import catalog, finite, near


def test_equal_mass_spheres_in_a_head_on_collision_rebound_symmetrically_without_sideways_acceleration(
    ctx,
):
    a, b = pair(ctx).trace(1, (1, 2))[0]
    near(a, [-n for n in b])
    near(a[3:], [-40 * math.exp(-0.1), 0, 0])
    assert a[0] < -10


def test_a_lighter_ship_rebounds_more_than_a_heavier_ship_in_the_reference_head_on_encounter(ctx):
    p = arena(
        ctx,
        {1: body((-10, 0, 0), (40, 0, 0), mass=1e6), 2: body((10, 0, 0), (-40, 0, 0), mass=2e7)},
    )
    a, b = p.trace(1, (1, 2))[0]
    near([a[3], b[3]], [-48.81696178, -31.56460094])
    assert abs(a[3] - 40) > abs(b[3] + 40)


def test_two_coincident_massive_balls_separate_to_finite_distinct_positions_without_choosing_an_invalid_velocity(
    ctx,
):
    p = arena(ctx, {1: body((0, 0, 0)), 2: body((0, 0, 0))})
    rows = p.trace(4, (1, 2))
    finite(rows)
    a, b = rows[-1]
    assert math.dist(a[:3], b[:3]) > 4
    near(a[3:], [-v for v in b[3:]])


def test_a_stationary_cluster_of_overlapping_free_balls_separates_without_displacing_a_distant_bystander(
    ctx,
):
    positions = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (500, 200, 0)]
    p = arena(ctx, {i: body(pos, mass=1e6) for i, pos in enumerate(positions, 1)})
    rows = p.trace(4, (1, 2, 3, 4, 5))
    finite(rows)
    balls = rows[-1]
    assert all(math.dist(a[:3], b[:3]) >= 4 for a, b in itertools.combinations(balls[:4], 2))
    near(balls[4], [500, 200, 0, 0, 0, 0])


def test_a_ball_starting_inside_a_fixed_sphere_emerges_and_can_fly_away_without_sticking(ctx):
    p = arena(ctx, {1: body((0.5, 0, 0)), 2: body((0, 0, 0), free=False, radius=10)})
    p.step(2)
    assert p.motion()[0] > 12
    p.goto()
    prior = p.motion()[0]
    p.step(3)
    assert p.motion()[0] > prior + 20 and p.motion()[3] > 0


def test_a_fast_ball_hits_a_thin_obstacle_even_when_both_sampled_tick_endpoints_lie_beyond_its_surface(
    ctx,
):
    p = arena(ctx, {1: body((-40, 0, 0), (100, 0, 0)), 2: body((0, 0, 0), free=False, radius=0.25)})
    p.step()
    assert -40 + 1000 * (1 - math.exp(-0.1)) > 2.25
    assert p.motion()[0] < -2.25 and p.motion()[3] < -80


def test_two_fast_ships_crossing_between_tick_boundaries_collide_on_the_reference_tick(ctx):
    p = arena(ctx, {1: body((-20, 0, 0), (60, 0, 0)), 2: body((0, -20, 0), (0, 60, 0))})
    a, b = p.trace(1, (1, 2))[0]
    near(a, [28.61114871, 39.19601389, 0, 42.10018833, 56.30203710, 0])
    near(b, [8.48640047, -9.56917208, 0, 12.19005676, -9.11518857, 0])


def test_an_oblique_contact_changes_normal_velocity_and_preserves_the_reference_tangential_component(
    ctx,
):
    p = arena(ctx, {1: body((-20, 0, 0), (50, 0, 0)), 2: body((0, 2, 0), free=False)})
    p.step()
    v = p.motion()[3:]
    normal = (-math.sqrt(3) / 2, -0.5, 0)
    tangent = (0.5, -math.sqrt(3) / 2, 0)
    assert sum(x * y for x, y in zip(v, normal)) > 0
    near(sum(x * y for x, y in zip(v, tangent)), 25 * math.exp(-0.1))


def test_two_balls_on_a_clear_near_miss_keep_their_free_flight_paths(ctx):
    p = arena(ctx, {1: body((-12, 2.1, 0), (50, 0, 0)), 2: body((12, -2.1, 0), (-50, 0, 0))})
    a, b = p.trace(1, (1, 2))[0]
    near(a, [-12 + 500 * (1 - math.exp(-0.1)), 2.1, 0, 50 * math.exp(-0.1), 0, 0])
    near(b, [-x for x in a])


def test_three_balls_with_distinct_contact_times_resolve_the_first_contact_before_the_later_one_in_the_same_tick(
    ctx,
):
    early = three(ctx, interval=200)
    a, b, c = early.trace(1, (1, 2, 3))[0]
    assert abs(a[3]) < 1e-6 and b[3] > 80 and abs(c[3]) < 1e-6
    a, b, c = three(ctx).trace(1, (1, 2, 3))[0]
    near([a[3], b[3], c[3]], [0, 0, 100 * math.exp(-0.1)])
    assert a[0] < b[0] < c[0]


def test_reversing_creation_order_for_three_distinct_contact_times_preserves_the_order_and_final_velocities(
    ctx,
):
    for interval in (200, 1000):
        a = three(ctx, interval=interval).trace(1, (1, 2, 3))
        b = three(ctx, interval=interval, order=(3, 2, 1)).trace(1, (1, 2, 3))
        near(a, b)
        assert a[0][1 if interval == 200 else 2][3] > 80


def test_a_ship_sliding_between_two_nearby_surfaces_finishes_each_tick_and_matches_the_reference_escape_path(
    ctx,
):
    p = arena(
        ctx,
        {
            1: body((-20, 0.2, 0), (50, 0.6, 0)),
            2: body((0, 4.4, 0), free=False, radius=3),
            3: body((4, -4.4, 0), free=False, radius=3),
        },
    )
    rows = p.trace(3)
    finite(rows)
    near(
        [r[0][:2] for r in rows],
        [[-7.975721, -28.399025], [-20.117041, -64.302541], [-31.102961, -92.538770]],
    )
    assert p.get(None, "currentTime") == [3]


def test_a_nonmassive_ship_crossing_another_nonmassive_ship_preserves_both_free_flight_paths(ctx):
    p = arena(
        ctx,
        {
            1: body((-10, 0, 0), (40, 0, 0), massive=False),
            2: body((10, 0, 0), (-40, 0, 0), massive=False),
        },
    )
    a, b = p.trace(1, (1, 2))[0]
    near(a, [-10 + 400 * (1 - math.exp(-0.1)), 0, 0, 40 * math.exp(-0.1), 0, 0])
    near(b, [-x for x in a])


def test_a_ship_repeatedly_driven_against_a_fixed_massive_obstacle_cannot_push_the_obstacle_out_of_position(
    ctx,
):
    p = arena(ctx, {1: body((-30, 0, 0)), 2: body((0, 0, 0), free=False, radius=8)})
    for _ in range(10):
        p.goto()
        p.step()
        near(p.motion(2), [0] * 6)
        assert p.motion()[0] < -8


def test_increasing_a_stationary_obstacles_radius_can_turn_a_previously_clear_course_into_a_collision(
    ctx,
):
    def pass_obstacle(radius):
        p = arena(ctx, {1: body((-20, 6, 0), (50, 0, 0)), 2: body((0, 0, 0), free=False, radius=1)})
        p.call("SetBallRadius", 2, radius)
        p.step()
        return p.motion()

    clear, hit = pass_obstacle(1), pass_obstacle(9)
    assert clear[0] > 20 and clear[4] == 0 and hit[4] > 0 and hit[3] < clear[3]


def test_removing_an_obstacle_before_contact_allows_the_ship_to_cross_its_old_position_without_an_impulse(
    ctx,
):
    p = arena(ctx, {1: body((-20, 0, 0), (50, 0, 0)), 2: body((0, 0, 0), free=False, radius=4)})
    p.call("RemoveBall", 2, 0)
    p.step()
    near(p.motion()[3:], [50 * math.exp(-0.1), 0, 0])
    assert p.motion()[0] > 4


def test_mirroring_a_nontied_collision_scene_mirrors_contact_positions_and_post_contact_velocities(
    ctx,
):
    def run(sign):
        p = arena(
            ctx, {1: body((-20 * sign, 0, 0), (50 * sign, 0, 0)), 2: body((0, 2, 0), free=False)}
        )
        return [r[0] for r in p.trace(4)]

    a, b = run(1), run(-1)
    for l, r in zip(a, b):
        near(r, [-l[0], l[1], l[2], -l[3], l[4], l[5]])
    assert abs(a[0][4]) > 20


def test_simultaneous_impacts_in_a_dense_scene_produce_finite_positions_and_the_same_results_on_replay(
    ctx,
):
    def run():
        positions = ((-8, 0, 0), (8, 0, 0), (0, -8, 0), (0, 8, 0), (0, 0, 0))
        p = arena(ctx, {i: body(pos, [-4 * x for x in pos]) for i, pos in enumerate(positions, 1)})
        return p.trace(6, (1, 2, 3, 4, 5))

    a, b = run(), run()
    finite(a)
    near(a, b)
    assert a[0][0][3] < 32 and a[-1] != a[0]


def test_changing_collision_settings_back_to_defaults_restores_the_original_reference_encounter(
    ctx,
):
    p = pair(ctx, iterative=False)
    baseline = p.trace(4, (1, 2))
    p.request("release")
    p = pair(ctx)
    changed = p.trace(4, (1, 2))
    assert changed != baseline
    p.request("release")
    ctx.call("gameplay", "settings", reset=True)
    from .world import World

    p = World(ctx)
    for i, s in ((1, 1), (2, -1)):
        p.ship(i, pos=(-10 * s, 0, 0), vel=(40 * s, 0, 0), mass=1e7, massive=True)
    near(p.trace(4, (1, 2)), baseline)


CASES = catalog(globals())
