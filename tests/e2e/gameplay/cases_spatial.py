"""Public observer membership, volume queries and spatial partition behavior."""

from .world import FOLLOW, STOP, World, catalog, near


def transitions(p):
    p.request("membership")
    return [change for row in p.events("DoBubbleTransitions") for change in row[3][0]]


def neighborhood(ctx):
    p = World(ctx, master=True)
    for i, x in ((1, 0), (2, 10), (3, 1e9)):
        p.ship(i, pos=(x, 0, 0), radius=0)
    transitions(p)
    return p


def hits(p, x):
    return sorted(p.call("GetBallIdsInRange", x, 0, 0, 30))


def test_initializing_membership_in_an_empty_park_returns_no_transition_and_the_first_later_spawn_can_join_a_bubble(
    ctx,
):
    p = World(ctx, master=True)
    assert transitions(p) == []
    p.ship(7)
    p.step()
    changes = transitions(p)
    assert changes == [[7, -1, p.get(7, "newBubbleId")[0]]] and changes[0][2] >= 0


def test_initializing_one_ship_assigns_it_a_bubble_without_assigning_every_other_uninitialized_ship(
    ctx,
):
    p = World(ctx)
    p.ship(1)
    p.ship(2)
    assert p.get(1, "newBubbleId") == p.get(2, "newBubbleId") == [-1]
    p.members(1)
    assert p.get(1, "newBubbleId")[0] >= 0 and p.get(2, "newBubbleId") == [-1]


def test_a_ship_crossing_a_bubble_boundary_reports_its_own_id_and_the_actual_previous_and_new_bubble_once(
    ctx,
):
    p = neighborhood(ctx)
    old = p.get(1, "newBubbleId")[0]
    p.place(1, 1e9 + 6)
    p.step()
    new = p.get(1, "newBubbleId")[0]
    assert old != new and transitions(p) == [[1, old, new]]
    p.step()
    assert transitions(p) == []


def test_stationary_ships_emit_no_bubble_transitions_on_the_next_membership_update(ctx):
    p = neighborhood(ctx)
    p.step()
    assert transitions(p) == []
    assert hits(p, 0) == [1, 2]


def test_two_ships_entering_an_empty_region_together_share_their_new_bubble_and_can_find_each_other(
    ctx,
):
    p = neighborhood(ctx)
    for i in (1, 2):
        p.place(i, -1e9 + 5 * i)
    p.step()
    changes = transitions(p)
    assert set(r[0] for r in changes) == {1, 2}
    assert p.get(1, "newBubbleId") == p.get(2, "newBubbleId")
    assert p.call("GetBallIdsInRange", 1, 9) == [2]


def test_removing_the_last_member_then_querying_its_old_location_cannot_return_a_stale_live_member(
    ctx,
):
    p = neighborhood(ctx)
    assert hits(p, 1e9) == [3]
    p.call("RemoveBall", 3, 0)
    p.step()
    transitions(p)
    assert hits(p, 1e9) == [] and 3 not in p.request("ids")


def test_clearing_and_reinitializing_bubbles_never_reintroduces_a_ship_that_was_removed_before_the_clear(
    ctx,
):
    p = neighborhood(ctx)
    p.call("RemoveBall", 2, 0)
    p.step()
    transitions(p)
    p.call("ClearAll")
    p.ship(9, pos=(0, 0, 0))
    p.step()
    transitions(p)
    assert hits(p, 0) == [9] and p.request("ids") == [9]


def test_a_ship_with_an_unassigned_bubble_can_be_removed_without_blocking_its_neighbors_next_membership_update(
    ctx,
):
    p = World(ctx)
    p.ship(1)
    p.ship(2, pos=(4, 0, 0))
    assert p.get(1, "newBubbleId") == [-1]
    p.call("RemoveBall", 1, 0)
    p.step()
    p.members()
    assert p.get(2, "newBubbleId")[0] >= 0 and hits(p, 0) == [2]


def test_a_teleport_between_distant_regions_replaces_the_old_range_query_hits_on_the_first_committed_tick(
    ctx,
):
    p = neighborhood(ctx)
    assert hits(p, 0) == [1, 2] and hits(p, 1e9) == [3]
    p.place(2, 1e9 + 4)
    p.step()
    transitions(p)
    assert hits(p, 0) == [1] and hits(p, 1e9) == [2, 3]


def test_a_large_ship_extending_across_a_region_face_edge_or_corner_is_returned_once_by_an_intersecting_volume_query(
    ctx,
):
    for query in ((486, 480, 480), (486, 486, 480), (486, 486, 486)):
        p = World(ctx, master=True)
        p.ship(1, pos=(476, 476, 476), radius=20)
        p.ship(2, pos=(700, 700, 700), radius=1)
        assert p.call("GetBallIdsInRange", *query, 0) == [1]


def test_adjacent_positions_either_side_of_zero_select_the_correct_positive_and_negative_regions(
    ctx,
):
    p = World(ctx)
    negative = p.call("GetBoxKey", 7, -0.01, -0.01, -0.01)
    positive = p.call("GetBoxKey", 7, 0.01, 0.01, 0.01)
    assert [n + 1 for n in negative] == positive
    for pt, expected in [
        ((-0.01, 0.01, -0.01), [negative[0], positive[1], negative[2]]),
        ((0.01, -0.01, 0.01), [positive[0], negative[1], positive[2]]),
    ]:
        assert p.call("GetBoxKey", 7, *pt) == expected


def test_enlarging_or_shrinking_a_compound_shape_updates_the_reported_occupied_regions_and_its_actual_collision_surface_together(
    ctx,
):
    p = World(ctx, master=True)
    p.settings(useIterativeCollision=True)
    p.ship(1, free=False, massive=False)
    p.call("AddMiniBall", 3000, 0, 0, 1, ball=1)
    child = p.get(1, "miniBalls")[0][0]

    def probe(radius, flight):
        p.call("SetBallRadius", child, radius)
        boxes = p.call("GetBallBoxKeys", child)
        p.ship(flight, pos=(2200, 150, 0), vel=(1500, 0, 0), mass=1e7, massive=True)
        p.step()
        velocity = p.motion(flight)[3:]
        p.call("RemoveBall", flight, 0)
        p.step()
        return sorted(boxes), velocity

    small, a = probe(1, 10)
    large, b = probe(600, 11)
    restored, d = probe(1, 12)
    assert small != large and small == restored
    assert a[0] > 1000 and a[1] == 0 and b[0] < a[0] - 50 and b[1] > 15
    near(d, a)


def test_a_leaders_direct_followers_report_includes_current_followers_and_excludes_ships_that_have_switched_targets(
    ctx,
):
    p = World(ctx, master=True)
    for i in range(1, 6):
        p.ship(i, pos=(10 * i, 0, 0))
    for i in (1, 2, 3):
        p.call("FollowBall", i, 4, 10)
    p.call("FollowBall", 2, 5, 10)
    assert sorted(p.call("GetFollowers", 4)) == [1, 3] and p.call("GetFollowers", 5) == [2]


def test_a_remote_followers_query_reports_free_followers_separated_from_their_targets_and_excludes_same_bubble_followers(
    ctx,
):
    p = World(ctx, master=True)
    for i in range(1, 5):
        p.ship(i, pos=(10 * i, 0, 0))
    p.call("FollowBall", 1, 2, 10)
    p.call("FollowBall", 3, 4, 10)
    assert p.call("GetRemoteFollowers") == []
    p.place(2, 1e9)
    assert p.call("GetRemoteFollowers") == [1]


def test_repeated_movement_across_a_bubble_seam_keeps_ego_and_neighbors_in_agreement_about_who_can_acquire_a_target(
    ctx,
):
    p = neighborhood(ctx)
    p.set(ego=1)
    for x, local, remote in ((1e9 + 5, 3, 2), (5, 2, 3), (1e9 + 7, 3, 2), (0, 2, 3)):
        p.call("Stop", 1)
        p.place(1, x)
        p.step()
        transitions(p)
        for subject, target in ((1, local), (local, 1)):
            p.call("FollowBall", subject, target, 4)
            assert p.get(subject, "mode", "followId") == [FOLLOW, target]
            p.call("Stop", subject)
        p.call("FollowBall", 1, remote, 4)
        assert p.get(1, "mode", "followId") == [STOP, 0]


CASES = catalog(globals())
