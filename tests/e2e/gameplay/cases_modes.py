"""Formation allocation, scheduled mode changes and client impact responses."""

import math
from .world import BOID, FORMATION, GOTO, RIGID, STOP, TROLL, World, catalog, near


def formation(p, size):
    p.call("LoadFormations", [["row", [[10 * i, 0, 0] for i in range(size)]]])
    p.call("SetBallFormation", 1, 0)


def reserve(p, i=1):
    return p.call("ReserveFormationSlot", ball=i)


def troll(ctx, delay):
    p = World(ctx, master=True)
    p.ship(1, free=False, interactive=False)
    p.call("SetBallTroll", 1, delay)
    return p


def impact(ctx, lever, force, repeats=1):
    p = World(ctx)
    p.ship(1, mass=1, radius=2, speed=50)
    p.set(ego=1)
    p.set(1, minimumAngularVelocity=0.01, maxAngularVelocity=0.7, maxAngle=0.4)
    p.step(2)
    result = []
    for i in range(45):
        if i < repeats:
            p.call("ApplyImpulsiveForceAtPosition", (0, force, 0), (lever, 0, 0), ball=1)
        n = p.step()
        q = p.request("sample", ball=1, timestamp=(n + 1) * 10000000)[1]
        near(math.hypot(*q), 1, abs_tol=1e-5)
        result.append(2 * math.atan2(q[2], q[3]))
    return result


def test_reserving_the_slots_of_a_sixteen_slot_formation_returns_zero_through_fifteen_once_then_reports_no_free_slot(
    ctx,
):
    p = World(ctx)
    p.ship(1)
    formation(p, 16)
    assert [reserve(p) for _ in range(17)] == list(range(16)) + [-1]


def test_freeing_a_middle_formation_slot_makes_that_slot_available_without_displacing_a_neighboring_follower(
    ctx,
):
    p = World(ctx)
    p.ship()
    p.ship(2)
    p.ship(3)
    formation(p, 4)
    assert [reserve(p) for _ in range(4)] == [0, 1, 2, 3]
    p.call("FormationFollow", 2, 1, 0)
    p.call("FormationFollow", 3, 1, 2)
    p.call("FreeFormationSlot", 1, ball=1)
    assert reserve(p) == 1 and reserve(p) == -1
    assert [p.get(i, "mode", "effectStamp") for i in (2, 3)] == [[FORMATION, 0], [FORMATION, 2]]


def test_a_leader_with_no_formation_or_an_empty_formation_grants_no_slot(ctx):
    p = World(ctx)
    p.ship()
    assert reserve(p) == -1
    formation(p, 0)
    assert reserve(p) == -1


def test_an_overlarge_or_out_of_range_formation_cannot_grant_a_slot_beyond_the_supported_sixteen(
    ctx,
):
    p = World(ctx)
    p.ship()
    formation(p, 17)
    assert reserve(p) == -1
    p.call("SetBallFormation", 1, 100)
    assert reserve(p) == -1


def test_a_follower_leaving_formation_frees_its_slot_for_another_follower(ctx):
    p = World(ctx, master=True)
    p.ship()
    p.ship(2)
    p.ship(3)
    formation(p, 1)
    assert reserve(p) == 0
    p.call("FormationFollow", 2, 1, 0)
    assert reserve(p) == -1
    p.call("Stop", 2)
    assert reserve(p) == 0
    p.call("FormationFollow", 3, 1, 0)
    assert p.get(3, "mode", "followId", "effectStamp") == [FORMATION, 1, 0]


def test_two_leaders_reserving_the_same_slot_number_accept_independent_followers(ctx):
    p = World(ctx)
    for i in range(1, 5):
        p.ship(i, pos=(i * 100, 0, 0))
    formation(p, 1)
    p.call("SetBallFormation", 2, 0)
    assert [reserve(p, 1), reserve(p, 2)] == [0, 0]
    for leader, follower in ((1, 3), (2, 4)):
        p.call("FormationFollow", follower, leader, 0)
        assert p.call("GetFollowers", leader) == [follower]


def test_marking_a_legacy_ship_as_a_troll_makes_it_free_and_interactive_until_its_scheduled_petrification(
    ctx,
):
    p = troll(ctx, 3)
    for _ in range(3):
        assert p.get(1, "mode", "isFree", "isInteractive") == [TROLL, True, True]
        p.step()
    p.step()
    assert p.get(1, "mode", "isFree", "isInteractive") == [RIGID, False, False]


def test_a_zero_delay_troll_stays_live_until_at_least_the_next_tick_and_then_becomes_rigid_and_noninteractive(
    ctx,
):
    p = troll(ctx, 0)
    assert p.get(1, "mode", "isFree") == [TROLL, True]
    p.step()
    assert p.get(1, "mode") == [TROLL]
    p.step()
    assert p.get(1, "mode", "isInteractive") == [RIGID, False]


def test_cancelling_troll_mode_before_the_delay_expires_prevents_the_later_petrification_of_the_ship(
    ctx,
):
    p = troll(ctx, 3)
    p.step()
    p.goto()
    p.step(5)
    assert p.get(1, "mode", "isFree", "isInteractive") == [GOTO, True, True] and p.motion()[0] > 0


def test_removing_and_reusing_an_item_id_before_petrification_does_not_turn_the_replacement_ship_rigid(
    ctx,
):
    p = troll(ctx, 2)
    p.call("RemoveBall", 1, 0)
    p.ship(1, pos=(100, 0, 0))
    p.goto()
    p.step(6)
    assert p.get(1, "mode", "isFree") == [GOTO, True] and p.motion()[0] > 100


def test_switching_a_following_ship_to_rigid_mode_ends_its_pursuit_of_the_old_leader(ctx):
    p = World(ctx)
    p.ship()
    p.ship(2, pos=(200, 0, 0))
    p.call("FollowBall", 1, 2, 3)
    assert p.call("GetFollowers", 2) == [1]
    p.call("SetBallRigid", 1)
    assert p.get(1, "mode", "followId") == [RIGID, 0] and p.call("GetFollowers", 2) == []


def test_enabling_and_then_disabling_boid_flight_reports_boid_then_stop_and_allows_ordinary_navigation_again(
    ctx,
):
    p = World(ctx)
    p.ship()
    p.call("SetBoid", 1, True)
    assert p.get(1, "mode") == [BOID]
    p.call("SetBoid", 1, False)
    assert p.get(1, "mode") == [STOP]
    p.goto()
    p.step()
    assert p.get(1, "mode") == [GOTO] and p.motion()[3] > 0


def test_a_client_applying_an_impulse_at_a_ships_center_observes_no_rotational_deflection(ctx):
    near(impact(ctx, 0, 200), [0] * 45)


def test_equal_off_center_impulses_on_opposite_sides_produce_opposite_rotational_deflections(ctx):
    left, right = impact(ctx, -1, 200), impact(ctx, 1, 200)
    assert max(right) > 0.1 and min(left) < -0.1
    near(left, [-x for x in right])


def test_a_deflection_below_the_configured_angular_threshold_is_invisible_and_a_larger_one_relaxes_after_impact(
    ctx,
):
    small, large = impact(ctx, 1, 0.001), impact(ctx, 1, 200)
    near(small, [0] * 45)
    assert max(large) > 0.1 and abs(large[-1]) < 0.005


def test_repeated_impacts_respect_the_configured_angular_limit_and_leave_the_observed_orientation_finite(
    ctx,
):
    angles = impact(ctx, 1, 400, repeats=12)
    assert 0.1 < max(map(abs, angles)) <= 0.401


CASES = catalog(globals())
