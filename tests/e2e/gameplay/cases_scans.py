"""Public geometry queries in metres and the turret tracking calculation."""

import math
from .world import World, catalog, near, rejected


def scene(ctx, *points, radii=()):
    p = World(ctx)
    for i, point in enumerate(points, 1):
        p.ship(i, pos=point, radius=radii[i - 1] if i <= len(radii) else 0)
    p.members()
    return p


def hits(p, *args):
    return sorted(p.call("GetBallIdsInRange", *args))


def triangle(p, backwards=False):
    a, b = (10, 0, 0), (0, 10, 0)
    if backwards:
        a, b = b, a
    return sorted(p.call("GetBallIdsInRangeOfTriangle", 1, *a, *b, 1))


def visible(p):
    return p.call("CheckVisibility", 1, 2)


def accuracy(p, target):
    return p.call("GetAccuracy", 1, target, 100, 25, 0.1, 10, 10)


def test_a_range_query_centered_on_a_ball_excludes_its_source_and_includes_another_center_exactly_on_the_radius(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (3, 4, 0))
    assert hits(p, 1, 5) == [2]


def test_a_range_query_centered_on_coordinates_returns_both_coincident_balls_at_zero_range(ctx):
    p = scene(ctx, (12, -3, 4), (12, -3, 4), (12.01, -3, 4))
    assert hits(p, 12, -3, 4, 0) == [1, 2]


def test_a_ball_center_just_outside_the_range_is_absent_and_one_just_inside_is_returned_once(ctx):
    p = scene(ctx, (0, 0, 0), (9.999, 0, 0), (10.001, 0, 0))
    assert hits(p, 1, 10) == [2]


def test_distances_in_range_results_are_squared_center_distances_for_displacements_in_all_three_axes(
    ctx,
):
    p = scene(ctx, (100, 200, -50), (103, 202, -44), (96, 201, -52))
    assert sorted(p.call("GetBallIdsAndDistInRange", 1, 10)) == [[21, 3], [49, 2]]


def test_center_distance_is_euclidean_and_surface_distance_subtracts_both_ship_radii(ctx):
    p = scene(ctx, (0, 0, 0), (2, 3, 6), radii=(2, 3))
    near(p.call("GetCenterDist", 1, 2), 7)
    near(p.call("GetSurfaceDist", 1, 2), 2)


def test_a_spherical_range_crossing_zero_or_a_spatial_boundary_finds_the_same_translated_configuration(
    ctx,
):
    for offset in (0, -1, 480, 7864320):
        p = scene(ctx, (offset - 2, 0, 0), (offset + 2, 0, 0), (offset + 9, 0, 0))
        assert hits(p, offset, 0, 0, 5) == [1, 2]


def test_moving_a_ball_between_queries_removes_it_from_the_old_volume_and_adds_it_to_the_new_one(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (2, 0, 0))
    assert hits(p, 0, 0, 0, 5) == [1, 2]
    p.place(2, 55)
    assert hits(p, 0, 0, 0, 5) == [1]
    assert hits(p, 55, 0, 0, 5) == [2]


def test_a_triangle_range_includes_a_sphere_touching_its_face_edge_or_vertex_and_excludes_a_separated_sphere(
    ctx,
):
    p = scene(
        ctx, (0, 0, 0), (2, 2, 2), (5, -2, 0), (-2, 0, 0), (5, -2.01, 0), radii=(0, 1, 1, 1, 1)
    )
    assert triangle(p) == [2, 3, 4]


def test_swapping_triangle_winding_preserves_the_set_of_hits_at_positive_distance_from_the_plane(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (1, 3, 1), (6, 6, 3), (2, 1, -1))
    assert triangle(p) == triangle(p, backwards=True) == [2, 4]


def test_a_capsule_scan_counts_side_and_endcap_intersections_once_and_excludes_a_sphere_beyond_the_cap(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (6, 0, 4), (0, 0, 16), (0, 0, 16.01), radii=(0, 1, 1, 1))
    assert sorted(p.call("GetBallIdsInCapsule", 1, 0, 0, 10, 5)) == [2, 3]


def test_a_cone_scan_includes_spheres_intersecting_its_side_or_front_even_when_their_centers_are_outside(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (6, 0, 5), (0, 0, 11), (8, 0, 5), radii=(0, 1, 1, 1))
    assert sorted(p.call("GetBallIdsInCone", 1, 0, 0, 10, math.pi / 4)) == [2, 3]


def test_a_directional_scan_finds_the_target_in_front_and_excludes_the_identical_target_behind_the_scanner(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (50, 0, 0), (-50, 0, 0))
    assert p.call("ScanCone", 1, math.pi / 2, 100, 1, 0, 0) == [2]


def test_narrowing_a_cone_removes_an_off_axis_target_while_preserving_the_target_on_its_axis(ctx):
    p = scene(ctx, (0, 0, 0), (0, 0, 8), (4, 0, 8))
    assert sorted(p.call("GetBallIdsInCone", 1, 0, 0, 12, 0.75)) == [2, 3]
    assert p.call("GetBallIdsInCone", 1, 0, 0, 12, 0.2) == [2]


def test_shape_queries_for_a_removed_source_return_an_error_and_leave_other_scanners_usable(ctx):
    p = scene(ctx, (0, 0, 0), (0, 0, 4), (0, 0, 6))
    p.call("RemoveBall", 1, 0)
    p.step(2)
    for method, args in [
        ("GetBallIdsInCone", (0, 0, 10, 0.5)),
        ("GetBallIdsInCapsule", (0, 0, 10, 2)),
        ("GetBallIdsInRangeOfTriangle", (0, 0, 10, 2, 0, 0, 1)),
    ]:
        rejected(lambda: p.call(method, 1, *args))
        assert p.call(method, 2, *args) == [3]


def test_a_clear_line_of_sight_returns_no_occluder_and_a_massive_intervening_sphere_returns_its_item_id(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (100, 0, 0))
    assert visible(p) == 0
    p.ship(3, pos=(50, 0, 0), radius=10, massive=True)
    p.members()
    assert visible(p) == 3


def test_an_occluder_behind_the_target_does_not_block_the_segment_between_observer_and_target(ctx):
    p = scene(ctx, (0, 0, 0), (100, 0, 0))
    p.ship(3, pos=(130, 0, 0), radius=10, massive=True)
    p.members()
    assert visible(p) == 0


def test_cloaking_or_making_the_only_occluder_nonmassive_restores_clear_line_of_sight(ctx):
    p = scene(ctx, (0, 0, 0), (100, 0, 0))
    p.ship(3, pos=(45, 0, 0), radius=10, massive=True)
    p.members()
    assert visible(p) == 3
    p.call("CloakBall", 3, 1)
    assert visible(p) == 0
    p.call("UncloakBall", 3)
    assert visible(p) == 3
    p.call("SetBallMassive", 3, False)
    assert visible(p) == 0


def test_accuracy_against_a_coincident_target_or_oneself_is_zero_and_finite(ctx):
    p = scene(ctx, (4, 5, 6), (4, 5, 6))
    near(accuracy(p, 1)[0], 0)
    near(accuracy(p, 2)[0], 0)


def test_accuracy_against_a_stationary_target_at_optimal_range_is_one_and_declines_with_range_falloff(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (100, 0, 0), (125, 0, 0), (150, 0, 0))
    near([accuracy(p, i)[0] for i in (2, 3, 4)], [1, 0.5, 1 / 16])


def test_a_transverse_target_and_a_radial_target_at_the_same_distance_reproduce_the_reference_tracking_penalty(
    ctx,
):
    p = scene(ctx, (0, 0, 0), (100, 0, 0), (100, 0, 0))
    p.call("SetBallVelocity", 2, 10, 0, 0)
    p.call("SetBallVelocity", 3, 0, 10, 0)
    near(accuracy(p, 2), [1, 100, 0])
    near(accuracy(p, 3), [0.5, 100, 0.1])


CASES = catalog(globals())
