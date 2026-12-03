import json
import math

from .classic import FIXTURES, Park, altered, close_vector, same_balls, try_load


def pair(ctx, released_writer=False):
    writer, reader = (
        ("legacy_reference", "legacy")
        if released_writer
        else ("legacy", "legacy_reference")
    )
    return Park(ctx, "writer", channel=writer), Park(ctx, "reader", channel=reader)


def fleet(park):
    park.spawn(11, position=[130, -40, 2], velocity=[4, 3, 0], radius=3.25)
    park.spawn(12, position=[-20, 9, 100], radius=7.5)
    park.cmd("GotoPoint", 11, 530, 80, 14)
    park.tick(3)


def test_a_released_client_can_join_from_an_empty_full_state_and_accept_the_first_following_ball_addition(
    ctx,
):
    writer, reader = pair(ctx)
    reader.load(writer.packet())
    assert not reader.balls()
    writer.spawn(71, position=[3, 4, 5])
    reader.load(writer.packet([71]), partial=True)
    assert list(reader.balls()) == ["71"]
    close_vector(reader.balls()["71"]["position"], [3, 4, 5])


def test_a_released_client_loads_a_multi_ball_full_state_with_matching_ids_modes_positions_velocities_and_radii(
    ctx,
):
    writer, reader = pair(ctx)
    fleet(writer)
    reader.load(writer.packet())
    same_balls(writer.balls(), reader.balls())


def test_a_candidate_reader_loads_a_pinned_legacy_full_state_and_continues_the_reference_flight_for_subsequent_ticks(
    ctx,
):
    fixture = json.loads((FIXTURES / "moving_fleet.json").read_text())
    reader = Park(ctx, "reader")
    reader.load(fixture["packet"])
    for expected in fixture["frames"]:
        actual = reader.tick()
        assert actual["tick"] == expected["tick"]
        same_balls(
            {b["id"]: b for b in actual["balls"]},
            {b["id"]: b for b in expected["balls"]},
        )


def test_a_candidate_writer_sends_a_full_state_to_a_released_reader_that_can_continue_the_same_flight(
    ctx,
):
    writer, reader = pair(ctx)
    fleet(writer)
    reader.load(writer.packet())
    for _ in range(12):
        writer.tick()
        reader.tick()
        same_balls(writer.balls(), reader.balls())


def test_a_full_state_replaces_previous_balls_while_a_selected_ball_update_preserves_unmentioned_balls(
    ctx,
):
    writer, reader = pair(ctx, True)
    reader.spawn(99)
    writer.spawn(71)
    reader.load(writer.packet([71]), True)
    assert set(reader.balls()) == {"71", "99"}
    reader.load(writer.packet())
    assert set(reader.balls()) == {"71"}


def test_an_empty_selected_ball_update_preserves_the_existing_ego_and_all_other_visible_ships(
    ctx,
):
    writer = Park(ctx, "writer", channel="legacy_reference")
    fleet(writer)
    client = Park(ctx, "client", role="client")
    client.deliver([3, ["SetState", [writer.packet(), 11]]])
    client.call("flush")
    before = client.call("state")
    client.load(writer.packet([]), partial=True)
    after = client.call("state")
    assert before["ego"] == after["ego"] == "11"
    assert before["balls"] == after["balls"] and len(after["balls"]) == 2


def test_a_server_full_state_excludes_private_local_ids_and_preserves_distinct_item_ids_above_two_to_the_power_of_fifty_three(
    ctx,
):
    writer, reader = pair(ctx)
    public = [2**53 + 1, 2**53 + 2]
    for key in public:
        writer.spawn(key)
    private = writer.spawn(-1)
    assert private in writer.balls()
    reader.load(writer.packet())
    assert set(reader.balls()) == set(map(str, public))


def test_an_in_progress_follow_or_orbit_continues_to_track_the_correct_target_after_loading_the_full_state(
    ctx,
):
    for action in ("FollowBall", "Orbit"):
        writer, reader = pair(ctx, True)
        fleet(writer)
        writer.cmd(action, 12, 11, 45)
        writer.tick(3)
        reader.load(writer.packet())
        assert reader.balls()["12"]["target"] == "11"
        for p in (writer, reader):
            p.cmd("GotoDirection", 11, 0, 1, 0)
            p.tick(12)
        same_balls(writer.balls(), reader.balls())


def test_restoring_a_ship_mid_warp_reproduces_its_remaining_trajectory_and_exit_tick(
    ctx,
):
    writer, reader = pair(ctx, True)
    writer.spawn(19, mass=1, radius=1, speed=1, massive=True)
    writer.cmd("WarpTo", 19, 100000, 200000, 300000)
    writer.tick()
    assert writer.balls()["19"]["mode"] == "WARP"
    reader.load(writer.packet())
    for _ in range(64):
        original = writer.call("trace", count=64)
        restored = reader.call("trace", count=64)
        assert len(original) == len(restored) == 64
        for before, after in zip(original, restored):
            assert before["tick"] == after["tick"]
            a, b = before["balls"][0], after["balls"][0]
            assert a["mode"] == b["mode"]
            close_vector(a["position"], b["position"], 0.001)
            if a["mode"] != "WARP":
                return
    raise AssertionError("ship never exited warp")


def test_a_saved_formation_keeps_its_leader_and_each_follower_in_their_original_slots_after_loading(
    ctx,
):
    writer, reader = pair(ctx, True)
    form = [["wing", [[35, 0, 0], [0, 70, 0]]]]
    for p in (writer, reader):
        p.cmd("LoadFormations", form)
    for key in (11, 12, 13):
        writer.spawn(key, position=[key, 1, 2])
    writer.cmd("SetBallFormation", 11, 0)
    writer.cmd("FormationFollow", 12, 11, 0)
    writer.cmd("FormationFollow", 13, 11, 1)
    writer.tick(2)
    reader.load(writer.packet())
    for p in (writer, reader):
        p.tick(8)
    loaded = reader.balls()
    assert all(
        loaded[str(key)]["mode"] == "FORMATION" and loaded[str(key)]["target"] == "11"
        for key in (12, 13)
    )
    assert loaded["12"]["position"] != loaded["13"]["position"]
    same_balls(writer.balls(), loaded)


def compound(park, shape):
    park.spawn(81, position=[50, 0, 0], massive=True, free=False, radius=1)
    shapes = {
        "sphere": [0, 12, 0, 4],
        "capsule": [0, 6, 0, 0, 19, 0, 3],
        "box": [-3, 8, -3, 6, 6, 0, -6, 6, 0, 0, 0, 6],
    }
    park.call("shape", id="81", kind=shape, args=shapes[shape])
    park.spawn(3, position=[0, 12, 0], velocity=[12, 0, 0], speed=12, massive=True)
    park.cmd("GotoDirection", 3, 1, 0, 0)


def test_a_reloaded_compound_body_collides_at_the_original_sphere_offsets_capsule_endpoints_and_rotated_box_faces(
    ctx,
):
    for shape in ("sphere", "capsule", "box"):
        writer, reader = pair(ctx, True)
        compound(writer, shape)
        reader.load(writer.packet())
        free = Park(ctx, "clear")
        free.spawn(3, position=[0, 12, 0], velocity=[12, 0, 0], speed=12, massive=True)
        free.cmd("GotoDirection", 3, 1, 0, 0)
        touched = False
        for _ in range(14):
            writer.tick()
            reader.tick()
            free.tick()
            a, b = writer.balls()["3"], reader.balls()["3"]
            close_vector(a["position"], b["position"], 0.0001)
            touched |= math.dist(b["position"], free.balls()["3"]["position"]) > 0.1
        assert touched, f"{shape} had no observable contact"


def test_an_old_snapshot_without_optional_orientation_data_gives_a_finite_heading_after_the_next_turn(
    ctx,
):
    fixture = json.loads((FIXTURES / "moving_fleet.json").read_text())
    reader = Park(ctx, "reader")
    reader.load(fixture["packet"])
    reader.cmd("GotoDirection", 11, 0, 0, 1)
    reader.tick(5)
    assert all(math.isfinite(x) for x in reader.balls()["11"]["rotation"])
    assert reader.balls()["11"]["velocity"][2] > 0


def test_a_truncated_full_state_cannot_expose_a_partially_restored_world_to_gameplay_and_a_fresh_full_state_recovers(
    ctx,
):
    writer, reader = pair(ctx, True)
    fleet(writer)
    reader.spawn(92)
    packet = writer.packet()
    try_load(reader, altered(packet, lambda value: value[: 2 * len(value) // 3]))
    assert set(reader.balls()) in ({"92"}, set()), (
        "part of the incoming world became visible"
    )
    reader.load(packet)
    same_balls(writer.balls(), reader.balls())


def test_a_truncated_selected_ball_update_does_not_remove_any_previously_visible_ship(
    ctx,
):
    writer, reader = pair(ctx, True)
    fleet(writer)
    reader.spawn(91)
    reader.spawn(92)
    packet = writer.packet([11, 12])
    try_load(
        reader, altered(packet, lambda value: value[: len(value) // 2]), partial=True
    )
    assert {"91", "92"} <= set(reader.balls())
    reader.load(packet, True)
    assert set(reader.balls()) == {"11", "12", "91", "92"}


def test_an_unsupported_stream_format_is_reported_as_unusable_and_a_subsequent_supported_full_state_restores_play(
    ctx,
):
    writer, reader = pair(ctx, True)
    fleet(writer)
    packet = writer.packet()
    assert not try_load(reader, altered(packet, lambda value: bytes([255]) + value[1:]))
    reader.load(packet)
    for p in (writer, reader):
        p.tick()
    same_balls(writer.balls(), reader.balls())


def test_loading_a_full_state_with_an_incomplete_compound_shape_cannot_leave_an_invisible_obstacle_after_resynchronization(
    ctx,
):
    writer, reader = pair(ctx, True)
    compound(writer, "capsule")
    packet = writer.packet()
    try_load(reader, altered(packet, lambda value: value[:-1]))
    writer.cmd("RemoveBall", 81)
    reader.load(writer.packet())
    for p in (writer, reader):
        p.tick(16)
    assert reader.balls()["3"]["position"][0] > 60
    same_balls(writer.balls(), reader.balls())


def test_a_full_state_and_matching_incremental_updates_from_a_released_server_converge_with_a_new_full_state_at_the_same_tick(
    ctx,
):
    writer, reader = pair(ctx, True)
    fleet(writer)
    reader.load(writer.packet())
    writer.spawn(13, position=[70, 1, 3])
    reader.load(writer.packet([13]), True)
    for p in (writer, reader):
        p.cmd("GotoDirection", 12, 0, 0, -1)
        p.tick(4)
    late = Park(ctx, "late")
    late.load(writer.packet())
    same_balls(reader.balls(), late.balls())


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
