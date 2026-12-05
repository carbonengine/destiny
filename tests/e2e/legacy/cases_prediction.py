from .classic import Park, close_vector, event, same_balls


def original(ctx):
    p = Park(ctx, "authority", channel="legacy_reference")
    p.spawn(11, position=[0, 0, 0], speed=45)
    p.spawn(12, position=[120, 10, 4], speed=35)
    p.tick(6)
    return p


def install(client, source, ego=11):
    stamp = source.call("state")["tick"]
    client.deliver(event(stamp, "SetState", source.packet(), ego))
    client.call("flush")
    current = client.call("state")["tick"]
    if current < stamp:
        client.tick(stamp - current)
        client.call("flush")
    assert (
        client.call("state")["ego"] == str(ego)
        and client.call("state")["tick"] == stamp
    )


def clients(ctx):
    source = original(ctx)
    a, b = [Park(ctx, key, role="client") for key in ("direct", "delayed")]
    for c in (a, b):
        install(c, source)
        c.call("events")
    return source, a, b


def next_to(c, tick):
    current = c.call("state")["tick"]
    assert current <= tick, (current, tick)
    return c.tick(tick - current)


def action_names(client):
    return [e[1] for e in client.call("events") if e[0] == "action"]


def test_a_future_control_within_two_ticks_takes_effect_at_its_stamped_tick_without_moving_the_ship_early(
    ctx,
):
    _, a, _ = clients(ctx)
    a.deliver(event(8, "GotoDirection", 11, 0, 1, 0))
    a.tick(2)
    assert a.balls()["11"]["position"] == [0, 0, 0]
    assert a.call("state")["tick"] == 8
    a.tick()
    b = a.balls()["11"]
    assert b["mode"] == "GOTO" and b["velocity"][1] > 0


def test_a_late_turn_within_retained_history_corrects_the_client_to_the_same_position_as_on_time_delivery(
    ctx,
):
    _, a, b = clients(ctx)
    turn = event(8, "GotoDirection", 11, 0, 1, 0)
    a.deliver(turn)
    a.tick(7)
    b.tick(5)
    b.deliver(turn)
    b.call("flush")
    next_to(b, 13)
    same_balls(a.balls(), b.balls())
    assert a.balls()["11"]["position"][1] > 0


def test_two_late_changes_to_different_ships_converge_to_the_authoritative_tick_without_losing_either_change(
    ctx,
):
    source, a, _ = clients(ctx)
    changes = [
        event(8, "GotoDirection", 11, 0, 1, 0),
        event(8, "GotoDirection", 12, 0, 0, -1),
    ]
    source.tick(2)
    source.cmd("GotoDirection", 11, 0, 1, 0)
    source.cmd("GotoDirection", 12, 0, 0, -1)
    source.tick(5)
    a.tick(5)
    a.deliver(*changes)
    a.call("flush")
    next_to(a, 13)
    same_balls(source.balls(), a.balls())


def test_a_late_stop_followed_by_a_newer_turn_reconciles_to_the_same_heading_as_in_order_delivery(
    ctx,
):
    _, a, b = clients(ctx)
    course = event(6, "GotoDirection", 11, 1, 0, 0)
    stop, turn = event(8, "Stop", 11), event(10, "GotoDirection", 11, 0, 0, 1)
    for p in (a, b):
        p.deliver(course)
        p.tick(2)
    a.deliver(stop)
    a.tick(2)
    a.deliver(turn)
    a.tick(5)
    b.deliver(turn)
    b.deliver(stop)
    b.call("flush")
    next_to(b, 15)
    same_balls(a.balls(), b.balls())


def test_a_full_state_discards_older_queued_actions_and_preserves_actions_from_its_own_tick_and_later(
    ctx,
):
    source, a, _ = clients(ctx)
    source.tick(3)
    for stamp, direction in [(7, (1, 0, 0)), (9, (0, 1, 0)), (10, (0, 0, 1))]:
        a.deliver(event(stamp, "GotoDirection", 11, *direction))
    install(a, source)
    next_to(a, 12)
    actions = [e for e in a.call("events") if e[:2] == ["action", "GotoDirection"]]
    assert [e[2][1:] for e in actions] == [[0, 1, 0], [0, 0, 1]], actions


def test_an_action_older_than_the_last_full_state_cannot_resurrect_a_removed_ship(ctx):
    source, a, _ = clients(ctx)
    old = source.packet([12])
    source.cmd("RemoveBall", 12)
    source.tick(4)
    install(a, source)
    a.deliver(event(7, "AddBallsToPark", old))
    a.tick()
    assert set(a.balls()) == {"11"}


def test_a_delayed_older_full_state_after_a_newer_full_state_cannot_roll_the_client_back_to_a_departed_bubble(
    ctx,
):
    source, a, _ = clients(ctx)
    old = source.packet()
    source.cmd("RemoveBall", 12)
    source.spawn(14, position=[1e8, 0, 0])
    source.tick(4)
    install(a, source)
    a.deliver(event(6, "SetState", old, 11))
    a.tick()
    assert set(a.balls()) == {"11", "14"} and a.call("state")["tick"] >= 10


def test_a_client_awaiting_bubble_information_resumes_when_the_matching_part_arrives_without_waiting_for_an_unrelated_tick(
    ctx,
):
    _, a, _ = clients(ctx)
    a.deliver(event(6, "GotoPoint", 11, 0, 90, 0), wait=True)
    a.call("flush")
    assert a.balls()["11"]["mode"] == "STOP"
    a.deliver(event(6, "SetSpeedFraction", 11, 0.75))
    a.call("flush")
    assert a.balls()["11"]["mode"] == "GOTO"
    assert a.call("state")["tick"] == 6


def test_an_empty_update_while_waiting_for_a_bubble_cannot_unblock_a_dependent_gameplay_action(
    ctx,
):
    _, a, _ = clients(ctx)
    a.deliver(event(6, "GotoPoint", 11, 50, 0, 0), wait=True)
    a.deliver()
    a.tick()
    assert a.balls()["11"]["mode"] == "STOP"
    assert "GotoPoint" not in action_names(a)


def test_a_mixed_timestamp_legacy_batch_reports_desynchronization_and_a_fresh_full_state_restores_progress(
    ctx,
):
    source, a, _ = clients(ctx)
    a.deliver(event(8, "Stop", 11), event(7, "Stop", 12))
    assert ["fatal_desync"] in a.call("events")
    source.tick(5)
    install(a, source)
    a.deliver(event(11, "GotoDirection", 11, 0, 0, 1))
    assert a.tick()["balls"][0]["velocity"][2] > 0


def test_a_correction_older_than_the_first_retained_snapshot_reports_recoverable_desynchronization_and_recovers_from_full_state(
    ctx,
):
    source = original(ctx)
    a = Park(ctx, "late", role="client")
    a.deliver(event(0, "SetState", source.packet(), 11))
    a.tick()
    a.deliver(event(3, "GotoPoint", 11, 0, 20, 0))
    a.call("flush")
    assert ["recoverable_desync"] in a.call("events")
    source.tick(5)
    install(a, source)
    same_balls(source.balls(), a.balls())


def test_a_correction_on_the_oldest_retained_tick_replays_the_correct_motion_without_requesting_an_unneeded_reset(
    ctx,
):
    source, a, _ = clients(ctx)
    source.cmd("GotoDirection", 11, -1, 0, 0)
    source.tick(14)
    a.tick(12)
    a.deliver(event(6, "GotoDirection", 11, -1, 0, 0))
    a.call("flush")
    next_to(a, 20)
    assert ["recoverable_desync"] not in a.call("events")
    same_balls(source.balls(), a.balls())


def test_a_client_without_valid_state_ignores_incremental_gameplay_until_a_new_full_state_establishes_its_ego(
    ctx,
):
    source, a, _ = clients(ctx)
    a.call("invalidate")
    a.deliver(event(6, "GotoPoint", 11, 80, 90, 0))
    a.tick()
    assert a.balls()["11"]["mode"] == "STOP"
    source.tick(3)
    install(a, source)
    a.deliver(event(9, "GotoPoint", 11, 80, 90, 0))
    assert a.tick()["balls"][0]["mode"] == "GOTO"


def test_recovering_from_packet_loss_during_target_destruction_clears_the_dead_target_and_applies_later_controls(
    ctx,
):
    source = original(ctx)
    source.cmd("FollowBall", 11, 12, 3)
    a = Park(ctx, "client", role="client")
    install(a, source)
    assert a.balls()["11"]["target"] == "12"
    source.cmd("RemoveBall", 12)
    source.tick(3)
    install(a, source)
    a.deliver(event(9, "GotoDirection", 11, 0, -1, 0))
    a.tick(2)
    assert "12" not in a.balls()
    ship = a.balls()["11"]
    assert ship["target"] != "12" and ship["velocity"][1] < 0


def test_rewinding_across_a_bubble_transition_does_not_display_twice_the_same_ship_or_replay_its_terminal_effect_twice(
    ctx,
):
    source, a, _ = clients(ctx)
    source.spawn(44, position=[29, 1, 0])
    packet = source.packet([44])
    a.deliver(event(6, "AddBallsToPark", packet), event(6, "RemoveBall", 12, True))
    a.tick(2)
    a.deliver(event(7, "SetBallPosition", 11, 5e6, 0, 0))
    a.call("flush")
    next_to(a, 10)
    assert [b["id"] for b in a.call("state")["balls"]].count("44") == 1
    assert a.call("events").count(["removed", "12", True]) == 1


def test_releasing_a_park_and_joining_another_with_overlapping_ids_ignores_updates_from_the_old_session(
    ctx,
):
    source, old, _ = clients(ctx)
    old.call("release")
    replacement = Park(ctx, "replacement", role="client")
    source.cmd("SetBallPosition", 11, 600, 0, 0)
    install(replacement, source)
    old.deliver(event(6, "GotoDirection", 11, -1, 0, 0))
    replacement.tick(2)
    close_vector(replacement.balls()["11"]["position"], [600, 0, 0])
    assert replacement.balls()["11"]["mode"] == "STOP"


def test_two_clients_with_different_read_rates_converge_to_the_same_ego_visible_world_after_resynchronization(
    ctx,
):
    source, fast, slow = clients(ctx)
    change = event(6, "GotoDirection", 12, 0, 0, 1)
    fast.deliver(change)
    fast.tick(8)
    slow.tick(3)
    source.cmd("GotoDirection", 12, 0, 0, 1)
    source.tick(8)
    install(slow, source)
    same_balls(fast.balls(), slow.balls())
    assert fast.call("state")["ego"] == slow.call("state")["ego"] == "11"


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
