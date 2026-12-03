"""Flight probes intersect the actual public child colliders."""

import math
from .contacts import arena, body
from .world import World, catalog, finite, near, rejected


CAP = (0, 20, -10, 0, 20, 10, 3)
BOX = (0, 20, 0, 6, 0, 0, 0, 7, 0, 0, 0, 8)


def setup(ctx, pos, vel, shapes):
    p = arena(ctx, {1: body(pos, vel), 2: body((0, 0, 0), free=False, radius=0.1, massive=False)})
    for kind, args in shapes:
        p.call("AddMini" + kind, *args, ball=2)
    return p


def sweep(ctx, kind, args, pos, vel, ticks=2):
    return [r[0] for r in setup(ctx, pos, vel, [(kind, args)]).trace(ticks)]


def box(corner, axes):
    return (*corner, *axes[0], *axes[1], *axes[2])


def test_a_ship_approaching_the_side_of_a_capsule_rebounds_along_the_local_surface_normal(ctx):
    r = sweep(ctx, "Capsule", CAP, (-20, 20, 0), (50, 0, 0))[0]
    near(r[3:], [-50 * math.exp(-0.1), 0, 0])
    assert r[0] < -5


def test_a_ship_striking_each_rounded_end_of_a_capsule_rebounds_away_from_that_end(ctx):
    for sign in (-1, 1):
        r = sweep(ctx, "Capsule", CAP, (0, 20, sign * 30), (0, 0, -sign * 50))[0]
        assert sign * r[2] > 15 and sign * r[5] > 40
        near(r[:2], [0, 20])


def test_reversing_the_endpoints_of_a_static_capsule_preserves_its_observed_collision_surface(ctx):
    a = sweep(ctx, "Capsule", CAP, (-20, 20, 8), (50, 0, 3))
    b = sweep(ctx, "Capsule", CAP[3:6] + CAP[:3] + CAP[6:], (-20, 20, 8), (50, 0, 3))
    near(a, b)
    assert a[0][3] < 0


def test_a_capsule_with_coincident_endpoints_deflects_an_incoming_ship_like_a_sphere_of_the_same_radius(
    ctx,
):
    spec = ((-20, 20, 0), (50, 0, 0))
    capsule = sweep(ctx, "Capsule", (0, 20, 0, 0, 20, 0, 3), *spec)
    sphere = sweep(ctx, "Ball", (0, 20, 0, 3), *spec)
    near(capsule, sphere)
    assert capsule[0][3] < 0


def test_a_ship_starting_inside_a_capsule_can_exit_without_repeatedly_sticking_to_its_cylindrical_side(
    ctx,
):
    p = setup(ctx, (1, 20, 0), (20, 0, 0), [("Capsule", CAP)])
    p.goto()
    rows = p.trace(5)
    finite(rows)
    assert rows[-1][0][0] > 20 and rows[-1][0][3] > 0


def test_an_oblique_pass_at_the_seam_between_capsule_side_and_cap_reproduces_the_reference_exit_velocity(
    ctx,
):
    r = sweep(ctx, "Capsule", CAP, (-20, 20, 10), (50, 0, 6))
    near(r[0][3:], [-29.23962975, 0, 34.94775017])
    assert r[-1][2] > 40


def test_adding_a_capsule_with_an_invalid_radius_never_creates_a_phantom_barrier_on_the_next_flight(
    ctx,
):
    p = setup(ctx, (-20, 20, 0), (50, 0, 0), [])
    rejected(lambda: p.call("AddMiniCapsule", *CAP[:-1], -1, ball=2))
    assert p.get(2, "miniCapsules") == [[]]
    p.step()
    near(p.motion()[3:], [50 * math.exp(-0.1), 0, 0])
    assert p.motion()[0] > 0


def test_a_ship_hits_the_expected_face_from_each_of_six_directions_around_an_oriented_box(ctx):
    # Local axes turn the box 45 degrees about Z.
    c = math.sqrt(0.5)
    axes = ((c, c, 0), (-c, c, 0), (0, 0, 1))
    center = (6, 30, 4)
    corner = tuple(center[j] - sum(axes[k][j] * (k + 2) for k in range(3)) for j in range(3))
    args = box(corner, [tuple(x * 2 * (k + 2) for x in a) for k, a in enumerate(axes)])
    for axis in axes:
        for side in (-1, 1):
            start = [x + side * 20 * a for x, a in zip(center, axis)]
            r = sweep(ctx, "Box", args, start, [-side * 50 * a for a in axis])[0]
            # Compare the three reported velocity components as well as the outgoing normal.
            reference = (
                [
                    27.80511715 * math.copysign(1, axis[0]),
                    31.99083371 * math.copysign(1, axis[1]),
                    0,
                ]
                if axis[2] == 0
                else [0, 0, 45.24187090]
            )
            near(r[3:], [side * x for x in reference], abs_tol=0.0001)
            assert side * sum(v * n for v, n in zip(r[3:], axis)) > 40


def test_rotating_a_thin_box_rotates_the_blocked_flight_corridor_while_a_parallel_clear_corridor_remains_open(
    ctx,
):
    along_x = (-10, 19, -2, 20, 0, 0, 0, 2, 0, 0, 0, 4)
    along_y = (1, 10, -2, 0, 20, 0, -2, 0, 0, 0, 0, 4)

    def vx(shape, y):
        return sweep(ctx, "Box", shape, (-30, y, 0), (80, 0, 0))[0][3]

    assert vx(along_x, 27) > 0 > vx(along_y, 27)
    assert vx(along_x, 36) > 0 and vx(along_y, 36) > 0


def test_a_ship_beginning_inside_a_box_emerges_on_the_reference_side_and_can_continue_flying(ctx):
    path = sweep(ctx, "Box", BOX, (1, 22, 3), (20, 0, 0), 3)
    near(path[0][0], -22.86993443)
    assert path[-1][0] < path[1][0] < path[0][0] and path[-1][3] < 0


def test_a_ship_skimming_the_edge_where_two_box_faces_meet_remains_finite_and_can_leave_the_surface(
    ctx,
):
    path = sweep(ctx, "Box", BOX, (-15, 19, -1), (50, 0, 0), 3)
    finite([[r] for r in path])
    assert path[-1][1] < 0 and path[-1][2] < -25


def test_a_ship_crossing_the_shared_edge_of_two_adjacent_boxes_does_not_fall_through_the_join(ctx):
    boxes = [
        ("Box", (-3, 10, -5, 6, 0, 0, 0, 10, 0, 0, 0, 10)),
        ("Box", (-3, 20, -5, 6, 0, 0, 0, 10, 0, 0, 0, 10)),
    ]
    p = setup(ctx, (-20, 20, 0), (50, 0, 0), boxes)
    p.step()
    assert p.motion()[0] < -3 and p.motion()[3] < 0


def test_a_child_sphere_outside_its_parents_hull_can_deflect_a_passing_ship(ctx):
    r = sweep(ctx, "Ball", (0, 25, 0, 5), (-25, 25, 0), (60, 0, 0))[0]
    assert r[0] < -7 and r[3] < 0
    near(r[1:3], [25, 0])


def test_a_ship_can_fly_through_a_gap_between_disjoint_child_colliders_without_hitting_their_combined_bounds(
    ctx,
):
    shapes = [("Ball", (0, 10, 0, 3)), ("Ball", (0, 30, 0, 3))]
    p = setup(ctx, (-25, 20, 0), (60, 0, 0), shapes)
    p.step()
    near(p.motion()[3:], [60 * math.exp(-0.1), 0, 0])
    assert p.motion()[0] > 20


def test_a_child_collider_moves_with_its_parent_and_stops_blocking_the_parents_old_position(ctx):
    def probe(y):
        p = setup(ctx, (-20, y, 0), (50, 0, 0), [("Ball", (0, 20, 0, 3))])
        p.place(2, 0, 100, 0)
        p.step()
        return p.motion()[3]

    old_velocity, new_velocity = probe(20), probe(120)
    assert old_velocity > 0 and new_velocity < 0, (
        f"outgoing X velocities at old and new child centers: {old_velocity}, {new_velocity}"
    )


def test_removing_a_parent_with_attached_spheres_capsules_and_boxes_clears_all_its_old_collision_surfaces(
    ctx,
):
    shapes = [("Ball", (0, 40, 0, 4)), ("Capsule", CAP), ("Box", BOX)]
    for y, z in ((40, 0), (20, -7), (23, 4)):
        p = setup(ctx, (-20, y, z), (50, 0, 0), shapes)
        p.call("RemoveBall", 2, 0)
        p.step(2)
        near(p.motion()[3:], [50 * math.exp(-0.2), 0, 0])
        assert p.motion()[0] > 60


def test_a_long_collider_straddling_a_spatial_boundary_is_hittable_from_both_sides(ctx):
    shape = (0, 450, 0, 0, 510, 0, 3)
    for y in (470, 490):
        r = sweep(ctx, "Capsule", shape, (-20, y, 0), (50, 0, 0))[0]
        assert r[0] < -5 and r[3] < 0


def test_repeatedly_adding_and_removing_static_shapes_in_a_fixed_memory_budget_keeps_fresh_flights_playable(
    ctx,
):
    p = World(ctx)
    p.settings(useIterativeCollision=True)
    budget = 32 * 1024 * 1024
    assert 0 < p.request("memory_budget", additional_bytes=budget) <= budget
    for i in range(96):
        p.ship(2, free=False, massive=False)
        for name, args in [("Ball", (0, 40, 0, 4)), ("Capsule", CAP), ("Box", BOX)]:
            p.call("AddMini" + name, *args, ball=2)
        p.call("RemoveBall", 2, 0)
        p.step()
    p.ship(1, pos=(-20, 20, 0), vel=(50, 0, 0), mass=1e7, massive=True)
    p.step()
    near(p.motion()[3:], [50 * math.exp(-0.1), 0, 0])
    assert p.motion()[0] > 20 and p.request("ids") == [1]


CASES = catalog(globals())
