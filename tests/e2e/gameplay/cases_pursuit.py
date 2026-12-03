"""Public targets, surface ranges, orbital motion and formation offsets."""

import math
from .world import FOLLOW, FORMATION, GOTO, ORBIT, POS, STOP, World, catalog, near


def orbit(ctx, start=104, moving=False):
    p = World(ctx)
    p.ship(1, pos=(start, 0, 0), speed=15)
    p.ship(2, free=moving, speed=2)
    p.call("Orbit", 1, 2, 100)
    return p


def formation(ctx, speed=100):
    p = World(ctx, master=True)
    p.ship(1)
    for i, sign in ((2, 1), (3, -1)):
        p.ship(i, pos=(25 * sign, 0, 0), speed=speed)
    p.call("LoadFormations", [["pair", [[20, 0, 0], [-20, 0, 0]]], ["single", [[20, 0, 0]]]])
    p.call("SetBallFormation", 1, 0)
    for i in (2, 3):
        p.call("FormationFollow", i, 1, i - 2)
    return p


def test_a_follower_closes_on_a_stationary_leader_until_the_requested_surface_separation_is_reached(
    ctx,
):
    p = World(ctx)
    p.ship(1, pos=(32, 0, 0), speed=1)
    p.ship(2, free=False)
    p.call("FollowBall", 1, 2, 25)
    before = p.call("GetSurfaceDist", 1, 2)
    p.step(400)
    after = p.call("GetSurfaceDist", 1, 2)
    assert before > after and abs(after - 25) < 0.1


def test_a_follower_tracks_a_transversely_moving_leader_after_the_leader_turns(ctx):
    p = World(ctx)
    p.ship(1, pos=(-50, 0, 0), speed=35)
    p.ship(2, speed=10)
    p.call("FollowBall", 1, 2, 5)
    p.goto(2)
    p.step(15)
    vx = p.motion()[3]
    p.goto(2, (0, 1, 0))
    p.step(30)
    r = p.motion()
    assert vx > 5 and r[4] > 7 and abs(r[3]) < 3 and abs(r[1] - p.motion(2)[1]) < 60


def test_retargeting_a_follower_toward_a_second_leader_stops_it_from_turning_with_the_original_leader(
    ctx,
):
    p = World(ctx)
    p.ship()
    p.ship(2, pos=(400, 0, 0))
    p.ship(3, pos=(0, 500, 0))
    p.call("FollowBall", 1, 2, 3)
    p.step(2)
    p.call("FollowBall", 1, 3, 3)
    p.goto(2, (0, -1, 0))
    p.step(3)
    assert p.get(1, "followId") == [3] and p.call("GetFollowers", 2) == []
    assert p.motion()[4] > 0 > p.motion(2)[4]


def test_a_ship_cannot_follow_or_orbit_itself_and_subsequent_valid_steering_still_takes_effect(ctx):
    p = World(ctx)
    p.ship()
    for method in ("FollowBall", "Orbit"):
        p.call(method, 1, 1, 3)
        assert p.get(1, "followId", "mode") == [0, STOP]
    p.goto()
    p.step()
    assert p.motion()[3] > 0


def test_a_ship_cannot_acquire_a_cloaked_moribund_or_out_of_bubble_ship_as_an_orbit_target(ctx):
    for problem in ("cloak", "dead", "distant"):
        p = World(ctx, master=True)
        p.ship()
        p.ship(2, pos=(1e10 if problem == "distant" else 10, 0, 0))
        if problem == "cloak":
            p.call("CloakBall", 2, 1)
        if problem == "dead":
            p.call("RemoveBall", 2, 5)
        p.call("Orbit", 1, 2, 25)
        assert p.get(1, "mode", "followId") == [STOP, 0], problem


def test_removing_a_followed_ship_stops_all_its_followers_without_stopping_a_ship_pursuing_another_leader(
    ctx,
):
    p = World(ctx)
    for i in range(1, 6):
        p.ship(i, pos=(i * 100, 0, 0))
    for i, j in ((1, 4), (2, 4), (3, 5)):
        p.call("FollowBall", i, j, 20)
    p.call("RemoveBall", 4, 0)
    assert [p.get(i, "mode", "followId") for i in (1, 2, 3)] == [[STOP, 0], [STOP, 0], [FOLLOW, 5]]
    p.step()
    assert p.motion(3)[3] > 0


def test_a_ship_starting_inside_its_requested_orbit_moves_outward_and_settles_at_the_reference_surface_separation(
    ctx,
):
    p = orbit(ctx, 10)
    p.step(6)
    assert p.call("GetSurfaceDist", 1, 2) > 50
    p.step(194)
    near(p.call("GetSurfaceDist", 1, 2), 167.507, abs_tol=0.03)


def test_a_ship_starting_outside_its_requested_orbit_moves_inward_and_settles_into_tangential_motion(
    ctx,
):
    p = orbit(ctx, 300)
    p.step(20)
    assert p.call("GetSurfaceDist", 1, 2) < 200
    p.step(180)
    r = p.motion()
    near(math.hypot(*r[:3]) - 4, 167.505, abs_tol=0.03)
    assert (
        abs(sum(a * b for a, b in zip(r[:3], r[3:]))) / (math.hypot(*r[:3]) * math.hypot(*r[3:]))
        < 0.06
    )


def test_an_established_orbit_around_a_moving_target_follows_the_target_without_secular_drift_outside_the_reference_band(
    ctx,
):
    p = orbit(ctx, moving=True)
    p.step(160)
    p.goto(2, (0, 1, 0))
    rows = p.trace(200, (1, 2), POS)
    assert all(164 < math.dist(*row) < 190 for row in rows)
    assert rows[-1][1][1] > 390 and rows[-1][0][1] > 200


def test_an_orbiter_at_the_requested_range_stays_within_the_reference_band_through_multiple_revolutions(
    ctx,
):
    p = orbit(ctx)
    p.step(140)
    rows = p.trace(230, (1,), POS)
    positions = [r[0] for r in rows]
    assert all(167.45 < math.hypot(*r) - 4 < 167.56 for r in positions)
    # Count complete revolutions by crossings of the original radial half-plane.
    assert sum(a[0] < 0 <= b[0] for a, b in zip(positions, positions[1:])) >= 3


def test_stopping_an_orbit_leaves_the_ship_braking_freely_when_its_former_target_changes_direction(
    ctx,
):
    def brake(turn):
        p = orbit(ctx, moving=True)
        p.step(50)
        v = p.motion()[3:]
        p.call("Stop", 1)
        if turn:
            p.goto(2, (0, 0, 1))
        rows = [r[0] for r in p.trace(3)]
        assert p.get(1, "mode", "followId") == [STOP, 0]
        if turn:
            assert p.motion(2)[5] > 0
        assert math.hypot(*v) > math.hypot(*rows[0][3:]) > math.hypot(*rows[-1][3:])
        return rows

    near(brake(False), brake(True))


def test_an_invalid_nonfinite_orbit_range_leaves_the_current_legacy_orbit_and_the_next_valid_command_usable(
    ctx,
):
    p = orbit(ctx)
    p.step(5)
    for n in ("nan", "inf", "-inf"):
        p.call("Orbit", 1, 2, {"number": n})
        assert p.get(1, "mode", "followRange") == [ORBIT, 100]
    p.goto(1, (0, 1, 0))
    p.step()
    assert p.get(1, "mode") == [GOTO] and p.motion()[4] > 0


def test_formation_followers_in_distinct_slots_approach_their_assigned_offsets_about_the_same_stationary_leader(
    ctx,
):
    p = formation(ctx, speed=1)
    p.step(400)
    a, b = p.motion(2), p.motion(3)
    near(a[:3], [24, 0, 0], abs_tol=0.12)
    near(b[:3], [-24, 0, 0], abs_tol=0.12)
    assert p.get(2, "effectStamp") == [0] and p.get(3, "effectStamp") == [1]


def test_two_followers_reproduce_the_reference_slot_positions_as_their_formation_leader_turns_in_flight(
    ctx,
):
    p = formation(ctx)
    p.step(30)
    p.goto(1, (0, 1, 0))
    p.step(30)
    leader = p.motion()
    a, b = p.motion(2), p.motion(3)
    near(a[:2], [24, 2701.8288], abs_tol=0.2)
    near(b[:2], [-24, 2701.8288], abs_tol=0.2)
    near(a[4], leader[4], abs_tol=0.01)


def test_selecting_a_smaller_formation_drops_only_followers_whose_slots_disappear(ctx):
    p = formation(ctx)
    p.call("SetBallFormation", 1, 1)
    assert p.get(2, "mode", "followId") == [FORMATION, 1]
    assert p.get(3, "mode", "followId") == [STOP, 0] and p.call("GetFollowers", 1) == [2]


def test_requesting_an_unavailable_formation_slot_leaves_the_ships_previous_flight_command_in_effect(
    ctx,
):
    p = formation(ctx)
    p.goto(3, (0, 1, 0))
    p.call("FormationFollow", 3, 1, 2)
    p.step()
    assert p.get(3, "mode", "followId") == [GOTO, 0] and p.motion(3)[4] > 0


def test_a_negative_formation_slot_cannot_attach_a_ship_to_an_unadvertised_position_or_interrupt_other_ships(
    ctx,
):
    p = formation(ctx)
    p.goto(3, (0, 1, 0))
    p.call("FormationFollow", 3, 1, -1)
    assert p.get(3, "mode", "followId") == [GOTO, 0], "negative slot attached the ship"
    p.step()
    assert p.get(2, "mode", "followId") == [FORMATION, 1] and p.motion(3)[4] > 0


def test_removing_then_reusing_a_leaders_id_does_not_reattach_the_original_formation_to_the_new_ship(
    ctx,
):
    p = formation(ctx)
    p.call("RemoveBall", 1, 0)
    p.ship(1, pos=(500, 0, 0))
    p.goto()
    p.step(3)
    assert p.call("GetFollowers", 1) == []
    assert [p.get(i, "mode", "followId") for i in (2, 3)] == [[STOP, 0], [STOP, 0]]


CASES = catalog(globals())
