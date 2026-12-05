from .classic import Park, event, same_balls


def setup(ctx, *, shared=True):
    p = Park(ctx, "authority", role="server")
    for ball, x in [(11, 0), (12, 20), (21, 1e9)]:
        p.spawn(ball, position=[x, 0, 0], massive=True)
        p.call("subscribe", ball=str(ball), character=ball + 100, client=ball + 1000)
    if shared:
        p.call("subscribe", ball="11", character=311, client=1011)
    p.tick()
    p.call("packets")
    return p


def client(ctx, p, ego=11, name="client"):
    c = Park(ctx, name, role="client")
    stamp = p.call("state")["tick"]
    c.deliver(event(stamp, "SetState", p.call("export", ego=str(ego)), ego))
    c.call("flush")
    current = c.call("state")["tick"]
    if current < stamp:
        c.tick(stamp - current)
        c.call("flush")
    assert str(ego) in c.balls() and c.call("state")["ego"] == str(ego)
    c.call("events")
    return c


def personal(p, method="GotoPoint", args=(11, 500, 40, 0), char=111):
    p.call("announce", character=char, method=method, args=list(args))


def regional(p, method="GotoDirection", args=(12, 0, 0, 1), source=11):
    p.call("announce", source=str(source), method=method, args=list(args))


def publish(p):
    p.call("publish")
    return p.call("packets")


def to(packets, client_id):
    return [v for v in packets if client_id in v["clients"]]


def send(c, packets):
    for msg in packets:
        c.deliver(*msg["events"], wait=msg["wait"])
        c.call("flush")


def actions(packets, method):
    return [
        (v, stamp, args)
        for v in packets
        for stamp, (name, args) in v["events"]
        if name == method
    ]


def drive(p, method, *args):
    p.call("action", method=method, args=list(args))
    p.tick()
    return p.call("packets")


def test_a_character_only_update_announces_one_delivery_and_releases_dependent_gameplay_after_it_arrives(
    ctx,
):
    p = setup(ctx)
    c = client(ctx, p)
    personal(p)
    frames = publish(p)
    assert (
        len(frames) == 1 and frames[0]["clients"] == [1011] and frames[0]["count"] == 1
    )
    assert not frames[0]["wait"] and c.balls()["11"]["mode"] == "STOP"
    send(c, frames)
    assert c.balls()["11"]["mode"] == "GOTO"


def test_a_bubble_only_update_announces_one_delivery_to_each_interested_connected_client(
    ctx,
):
    p = setup(ctx)
    regional(p)
    frames = publish(p)
    assert sorted(k for f in frames for k in f["clients"]) == [1011, 1012]
    assert all(f["count"] == 1 and not f["wait"] for f in frames)
    assert len(actions(frames, "GotoDirection")) == 1


def test_a_client_receiving_both_character_and_bubble_updates_is_told_to_expect_two_and_applies_both_before_dependent_gameplay(
    ctx,
):
    p = setup(ctx)
    c = client(ctx, p)
    regional(p)
    personal(p)
    frames = to(publish(p), 1011)
    assert sorted(f["wait"] for f in frames) == [False, True] and [
        f["count"] for f in frames
    ] == [2, 2]
    personal_update = next(f for f in frames if f["wait"])
    send(c, [personal_update])
    assert c.balls()["11"]["mode"] == "STOP"
    send(c, [next(f for f in frames if not f["wait"])])
    assert [c.balls()[key]["mode"] for key in ("11", "12")] == ["GOTO", "GOTO"]


def test_delivering_the_two_parts_of_one_tick_in_reverse_order_produces_the_same_visible_gameplay_state(
    ctx,
):
    p = setup(ctx)
    direct, reverse = client(ctx, p, name="a"), client(ctx, p, name="b")
    personal(p)
    regional(p)
    parts = to(publish(p), 1011)
    assert len(parts) == 2
    for c, ordered in ((direct, parts), (reverse, reversed(parts))):
        for packet in ordered:
            c.deliver(*packet["events"], wait=packet["wait"])
        c.tick(2)
    same_balls(direct.balls(), reverse.balls())
    assert all(direct.balls()[key]["mode"] == "GOTO" for key in ("11", "12"))


def test_two_characters_interested_in_one_ship_receive_their_own_updates_and_one_shared_bubble_notice_per_client(
    ctx,
):
    p = setup(ctx)
    p.call("subscribe", character=311, ball="11", client=1311)
    personal(p, char=111)
    personal(p, "Stop", (12,), char=311)
    regional(p)
    out = publish(p)
    for cid, own, other in ((1011, "GotoPoint", "Stop"), (1311, "Stop", "GotoPoint")):
        delivered = to(out, cid)
        assert (
            len(actions(delivered, "GotoDirection"))
            == len(actions(delivered, own))
            == 1
        )
        assert not actions(delivered, other)


def test_a_character_changing_bubbles_receives_removals_for_departed_ships_and_additions_for_newly_visible_ships(
    ctx,
):
    p = setup(ctx)
    c = client(ctx, p)
    assert set(c.balls()) == {"11", "12"}
    p.cmd("SetBallPosition", 11, 1e9 + 20, 0, 0)
    for _ in range(3):
        p.tick()
        send(c, to(p.call("packets"), 1011))
        c.tick()
    assert set(c.balls()) == {"11", "21"}


def test_several_transitions_in_one_tick_produce_the_final_visible_membership_without_duplicate_additions(
    ctx,
):
    p = setup(ctx)
    c = client(ctx, p)
    for x in (1e9 + 10, 100, 1e9 + 5):
        p.cmd("SetBallPosition", 11, x, 0, 0)
    p.tick()
    packets = to(p.call("packets"), 1011)
    send(c, packets)
    c.tick()
    assert set(c.balls()) == {"11", "21"}
    additions = []
    for index, (_, _, args) in enumerate(actions(packets, "AddBallsToPark")):
        selection = Park(ctx, f"selection-{index}")
        selection.load(args[0], partial=True)
        additions.extend(selection.balls())
    assert additions.count("21") == 1 and len(additions) == len(set(additions)), (
        additions
    )


def test_a_newly_visible_ship_is_added_before_a_same_tick_control_that_refers_to_it(
    ctx,
):
    p = setup(ctx, shared=False)
    c = client(ctx, p)
    p.spawn(76, position=[10, 20, 0])
    p.call("action", method="go_to_point", args=[76, 145, 5, 0])
    p.tick()
    packets = to(p.call("packets"), 1011)
    assert actions(packets, "AddBallsToPark") and actions(packets, "GotoPoint")
    for packet in packets:
        c.deliver(*packet["events"], wait=packet["wait"])
    c.tick(2)
    assert c.balls()["76"]["mode"] == "GOTO"


def test_an_empty_bubble_without_interactive_subscribers_does_not_receive_legacy_local_updates(
    ctx,
):
    p = setup(ctx)
    p.spawn(411, position=[-1e9, 0, 0], interactive=False)
    p.tick()
    p.call("packets")
    out = drive(p, "go_to_point", 411, -1e9, 100, 0)
    assert not actions(out, "GotoPoint")
    assert actions(drive(p, "go_to_point", 11, 510, 0, 0), "GotoPoint")


def test_a_cloaked_ships_motion_reaches_its_own_client_and_is_absent_from_another_client_in_the_same_bubble(
    ctx,
):
    p = setup(ctx, shared=False)
    drive(p, "cloak_ball", 11, 3, 0)
    out = drive(p, "go_to_point", 11, 541, 40, 0)
    assert actions(to(out, 1011), "GotoPoint") and not actions(
        to(out, 1012), "GotoPoint"
    )


def test_cloaking_and_requesting_uncloak_in_the_same_legacy_tick_leaves_the_ship_cloaked_at_publication(
    ctx,
):
    p = setup(ctx, shared=False)
    p.call("action", method="cloak_ball", args=[11, 1, 0])
    out = drive(p, "uncloak_ball", 11)
    assert p.balls()["11"]["cloaked"] and not actions(to(out, 1012), "UncloakBall")


def test_when_a_ship_uncloaks_its_owner_receives_the_uncloak_and_local_peers_can_add_its_current_state(
    ctx,
):
    p = setup(ctx, shared=False)
    drive(p, "cloak_ball", 11, 3, 0)
    peer = client(ctx, p, ego=12)
    assert "11" not in peer.balls()
    out = drive(p, "uncloak_ball", 11)
    assert actions(to(out, 1011), "UncloakBall")
    assert actions(to(out, 1012), "AddBallsToPark")
    send(peer, to(out, 1012))
    assert "11" in peer.balls()


def test_a_ship_made_global_is_visible_to_remote_bubbles_and_removing_it_clears_all_of_them(
    ctx,
):
    p = setup(ctx, shared=False)
    remote = client(ctx, p, ego=21)
    assert "12" not in remote.balls()
    send(remote, to(drive(p, "make_ball_global", 12), 1021))
    assert "12" in remote.balls()
    remote.tick()
    send(remote, to(drive(p, "remove_ball", 12), 1021))
    remote.tick()
    assert "12" not in remote.balls()


def test_making_a_global_ship_local_removes_it_from_remote_bubbles_while_preserving_it_for_local_observers(
    ctx,
):
    p = setup(ctx, shared=False)
    drive(p, "make_ball_global", 12)
    remote, local = client(ctx, p, 21, "far"), client(ctx, p, 11, "near")
    assert "12" in remote.balls() and "12" in local.balls()
    out = drive(p, "make_ball_local", 12)
    send(remote, to(out, 1021))
    send(local, to(out, 1011))
    remote.tick()
    local.tick()
    assert "12" not in remote.balls() and "12" in local.balls()


def test_correcting_the_position_of_a_private_local_ball_does_not_send_its_location_to_other_observers(
    ctx,
):
    p = setup(ctx)
    private = int(p.spawn(-1, position=[1, 2, 3]))
    p.tick()
    p.call("packets")
    out = drive(p, "set_ball_position", private, 31, 43, 59, True)
    assert p.balls()[str(private)]["position"] == [31, 43, 59]
    assert not actions(out, "SetBallPosition")


def test_a_disconnected_character_with_pending_updates_does_not_block_delivery_to_other_characters(
    ctx,
):
    p = setup(ctx, shared=False)
    personal(p)
    personal(p, "Stop", (12,), char=112)
    p.call("subscribe", ball="11", character=111, client=None)
    out = publish(p)
    assert not to(out, 1011) and len(actions(to(out, 1012), "Stop")) == 1


def test_two_identical_consecutive_controls_at_one_legacy_stamp_have_one_effect_but_the_same_control_after_an_intervening_turn_takes_effect_again(
    ctx,
):
    p = setup(ctx)
    for x, y in ((1, 0), (1, 0), (0, 1), (1, 0)):
        p.call("action", method="go_to_direction", args=[11, x, y, 0])
    p.tick()
    delivered = actions(to(p.call("packets"), 1011), "GotoDirection")
    assert [a[2][1:] for a in delivered] == [[1, 0, 0], [0, 1, 0], [1, 0, 0]]
    assert len({stamp for _, stamp, _ in delivered}) == 1


def test_the_same_legacy_control_issued_again_at_a_new_stamp_is_delivered_with_that_new_stamp(
    ctx,
):
    p = setup(ctx)
    times = []
    for _ in range(2):
        out = drive(p, "go_to_point", 11, 23, 41, 0)
        copies = actions(to(out, 1011), "GotoPoint")
        assert len(copies) == 1
        times.append(copies[0][1])
    assert times[1] == times[0] + 1


def test_cancelling_one_pending_cloak_preserves_other_ships_cloaks_and_unrelated_pending_controls(
    ctx,
):
    p = setup(ctx)
    for key in (11, 12):
        p.call("action", method="cloak_ball", args=[key, 1, 1])
    p.call("action", method="go_to_point", args=[11, 200, 30, 0])
    drive(p, "undo_pending_cloak", 11)
    b = p.balls()
    assert not b["11"]["cloaked"] and b["12"]["cloaked"] and b["11"]["mode"] == "GOTO"


def test_dependent_gameplay_resumes_from_a_fresh_full_state_after_the_second_part_of_a_legacy_update_is_lost(
    ctx,
):
    p = setup(ctx, shared=False)
    c = client(ctx, p)
    personal(p)
    regional(p)
    parts = to(publish(p), 1011)
    send(c, [next(f for f in parts if f["wait"])])
    assert c.balls()["11"]["mode"] == "STOP"
    p.cmd("GotoDirection", 11, 0, 0, 1)
    p.tick(5)
    stamp = p.call("state")["tick"]
    c.deliver(event(stamp, "SetState", p.call("export", ego="11"), 11))
    c.call("flush")
    c.tick()
    ship = c.balls()["11"]
    assert ship["mode"] == "GOTO" and ship["velocity"][2] > 0


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
