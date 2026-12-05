"""Public launch kinematics, expanding effects and server forcefield actions."""

from .world import MISSILE, MUSHROOM, STOP, World, catalog, near


def launch(ctx, aimed=True, massive=False, owner_velocity=(0, 0, 0), target=(1e6, 0, 0)):
    p = World(ctx)
    p.ship(1, pos=target, radius=20)
    p.ship(2, vel=owner_velocity, radius=2)
    p.ship(3, speed=300, agility=0.01, mass=1e4)
    p.ship(4, pos=(2000, 0, 0), radius=1900, massive=True)
    p.call("LaunchMissile", 3, 1, 2, aimed, massive)
    return p


def effect(ctx, free):
    p = World(ctx, master=True)
    p.ship(51, pos=(200, 30, -5))
    p.call("AddMushroom", 51, 100, 4)
    ids = set(p.request("ids")) - {51}
    assert len(ids) == 1
    i = ids.pop()
    p.call("SetBallFree", i, free)
    return p, i


def field(p, value):
    p.request("action", method="set_ball_harmonic", args=[1, value, -1, -1, True])


def test_an_aimed_missile_launched_from_rest_starts_toward_the_target_and_tracks_it_as_it_moves(
    ctx,
):
    p = launch(ctx)
    near(p.motion(3), [0, 0, 0, 1, 0, 0])
    p.step(10)
    p.place(1, 1e5, 1e5)
    p.step(8)
    assert p.motion(3)[4] > 100 and p.get(3, "followId", "mode") == [1, MISSILE]


def test_an_unaimed_missile_launched_from_rest_matches_the_reference_launch_direction_before_turning_toward_its_target(
    ctx,
):
    p = launch(ctx, aimed=False)
    near(p.motion(3)[3:], [0, 0, -150])
    p.step(20)
    near(p.motion(3)[3:], [300, 0, 0], abs_tol=0.5)


def test_an_unaimed_missile_launched_from_a_moving_owner_inherits_the_reference_contribution_of_owner_velocity(
    ctx,
):
    p = launch(ctx, aimed=False, owner_velocity=(3, 4, 0))
    near(p.motion(3)[3:], [93, 124, 0])


def test_a_missile_launched_toward_a_target_with_nonzero_radii_seeks_the_target_center(ctx):
    p = launch(ctx, target=(3000, 4000, 0))
    near(p.motion(3)[3:], [0.6, 0.8, 0])
    near(p.get(3, "followRange"), [-22])
    p.step(15)
    r = p.motion(3)
    near(r[1] / r[0], 4 / 3)
    assert r[0] > 2000


def test_a_nonmassive_missile_crosses_an_intervening_ship_without_displacing_that_ship(ctx):
    p = launch(ctx)
    p.step(20)
    near(p.motion(4), [2000, 0, 0, 0, 0, 0])
    assert p.motion(3)[0] > 3900


def test_a_massive_missile_and_an_intervening_ship_reproduce_the_reference_paths_through_closest_approach(
    ctx,
):
    p = launch(ctx, massive=True)
    assert p.get(3, "isMassive") == [True]
    rows = p.trace(20, (3, 4), ("x", "vx"))
    assert min(abs(r[0][0] - 2000) for r in rows) < 160
    near([r[1] for r in rows], [[2000, 0]] * 20)
    near(rows[-1][0][1], 300)
    assert rows[-1][0][0] > 3900


def test_a_missile_cannot_acquire_a_moribund_target_and_target_id_reuse_does_not_redirect_it(ctx):
    p = launch(ctx)
    p.call("Stop", 3)
    p.call("RemoveBall", 1, 3)
    p.call("MissileFollow", 3, 1, 2)
    assert p.get(3, "mode", "followId") == [STOP, 0]
    p.call("RemoveBall", 1, 0)
    p.ship(1, pos=(-1e6, 0, 0))
    p.step(5)
    assert p.get(3, "mode", "followId") == [STOP, 0]


def test_removing_a_missile_target_clears_its_pursuit_and_leaves_an_unrelated_missile_flying(ctx):
    p = launch(ctx)
    p.ship(5, pos=(0, 1e6, 0))
    p.ship(6, speed=300)
    p.call("LaunchMissile", 6, 5, 2, True, False)
    p.call("RemoveBall", 1, 0)
    p.step(5)
    assert p.get(3, "followId") == [0] and p.get(6, "followId", "mode") == [5, MISSILE]
    assert p.motion(6)[1] > 0


def test_a_free_expanding_ball_grows_from_its_owner_at_the_reference_rate_and_disappears_on_completion(
    ctx,
):
    p, i = effect(ctx, True)
    near(p.get(i, "x", "y", "z"), [200, 30, -5])
    assert p.get(i, "mode") == [MUSHROOM]
    for tick in range(4):
        p.step()
        near(p.get(i, "radius"), [100 * (tick / 4) ** 0.25], abs_tol=1e-5)
    p.step(2)
    assert i not in p.request("ids")


def test_an_expanding_ball_neither_displaces_its_owner_nor_survives_beyond_its_reference_lifetime(
    ctx,
):
    p, i = effect(ctx, True)
    rows = p.trace(7, (51, i), ("x", "y", "z"))
    near([r[0] for r in rows], [[200, 30, -5]] * 7)
    assert rows[3][1] is not None and rows[5][1] is None


def test_an_expanding_ball_that_is_not_free_keeps_its_radius_across_ticks(ctx):
    p, i = effect(ctx, False)
    before = p.get(i, "radius")
    p.step(8)
    assert p.get(i, "radius") == before and p.get(i, "isFree") == [False]


def test_an_expanding_effect_requested_for_an_absent_owner_creates_no_ball_and_another_owner_can_still_start_one(
    ctx,
):
    p = World(ctx, master=True)
    p.call("AddMushroom", 99, 100, 4)
    assert p.request("ids") == []
    p.ship(13)
    p.call("AddMushroom", 13, 30, 2)
    ids = set(p.request("ids")) - {13}
    assert len(ids) == 1 and p.get(ids.pop(), "mode", "ownerId") == [MUSHROOM, 13]


def test_a_legacy_forcefield_with_no_harmonic_corporation_or_alliance_is_nonmassive(ctx):
    p = World(ctx)
    p.ship(1, massive=True)
    field(p, -1)
    assert p.get(1, "mode", "harmonic", "corporationID", "allianceID", "isMassive") == [
        10,
        -1,
        -1,
        -1,
        False,
    ]


def test_assigning_a_harmonic_to_a_legacy_forcefield_makes_it_massive_and_clearing_all_selectors_restores_passage(
    ctx,
):
    p = World(ctx)
    p.ship(1, free=False, radius=12)
    p.ship(2, pos=(-30, 0, 0), vel=(90, 0, 0), massive=True, mass=1e7)
    field(p, 42)
    assert p.get(1, "isMassive") == [True]
    field(p, -1)
    assert p.get(1, "isMassive") == [False]
    p.step()
    assert p.motion(2)[0] > 12 and p.motion(2)[3] > 0


CASES = catalog(globals())
