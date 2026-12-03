from .client import expect, refkey, suite, vector


def ship(s, p, i, x=0, **flags):
    return s.spawn(p, i, positionM={"x": x}, **flags)["ball"]


def visible(world, ego):
    eye = world[refkey(ego)]
    bubble = eye.get("bubbleId")
    return {
        key: rec["state"]
        for key, rec in world.items()
        if key == refkey(ego)
        or (
            not rec.get("isCloaked", False)
            and (rec.get("isGlobal", False) or (bubble is not None and bubble == rec.get("bubbleId")))
        )
    }


def scene(s, p):
    ego = ship(s, p, 1)
    near = ship(s, p, 2, 20)
    far = ship(s, p, 3, 5e8)
    beacon = ship(s, p, 4, 6e8, isGlobal=True)
    hidden = ship(s, p, 5, 40, isGlobal=True)
    s.control(p, hidden, cloak={"mode": "CLOAK_MODE_GM"})
    return ego, near, far, beacon, hidden


def changes(s, feed, find):
    for _ in range(int(s.profile.get("movement_ticks", 120))):
        frame = feed.frame()
        if find(frame):
            return frame
    raise AssertionError("expected visibility transition did not arrive within the movement tick limit")


def crossing(s, move_eye):
    p = s.place("public")
    fast = {"massKg": 1000, "maxSpeedMps": 8e8, "speedFraction": 1}
    ego = ship(s, p, 1, **(fast if move_eye else {}))
    neighbor = ship(s, p, 2, 100, **({} if move_eye else fast))
    mover = ego if move_eye else neighbor
    with s.watch(p, ego) as feed:
        assert refkey(neighbor) in feed.frame().records
        s.control(p, mover, gotoDirection={"x": 1})
        vanished = changes(s, feed, lambda f: neighbor in f.removals)
        assert vanished.removals.count(neighbor) == 1
        s.control(p, mover, gotoDirection={"x": -1})

        def reentered(f):
            assert neighbor not in f.removals
            return refkey(neighbor) in f.records

        added = changes(s, feed, reentered)
        assert added.tick > vanished.tick and added.records[refkey(neighbor)]["ball"] == neighbor
    return vanished, added, neighbor


def test_a_new_observer_snapshot_contains_its_own_live_ego_even_when_cloaked_or_outside_any_assigned_bubble(
    s,
):
    p = s.place("public")
    ego = ship(s, p, 1, isInteractive=False)
    s.control(p, ego, cloak={"mode": "CLOAK_MODE_GM"})
    assert set(s.snapshot(p, ego).records) == {refkey(ego)}


def test_a_new_observer_snapshot_contains_all_and_only_uncloaked_neighbors_in_the_egos_assigned_bubble_and_uncloaked_global_balls(
    s,
):
    p = s.place("public")
    ego, near, far, beacon, hidden = scene(s, p)
    assert set(s.snapshot(p, ego).records) == {refkey(x) for x in (ego, near, beacon)}


def test_two_egos_with_no_assigned_bubble_do_not_see_each_other_merely_because_both_bubble_ids_are_absent(s):
    p = s.place("public")
    a, b = [ship(s, p, i, i * 1e10, isInteractive=False) for i in (1, 2)]
    trusted = s.snapshot(p)
    assert all("bubbleId" not in trusted.records[refkey(x)] for x in (a, b)), (
        "fixture needs two unassigned egos"
    )
    for ego in (a, b):
        assert set(s.snapshot(p, ego).records) == {refkey(ego)}


def test_a_global_neighbor_in_the_same_bubble_appears_once_even_when_it_qualifies_by_both_rules(s):
    p = s.place("public")
    a, b = ship(s, p, 1), ship(s, p, 2, 10, isGlobal=True)
    trusted = s.snapshot(p).records
    assert trusted[refkey(a)]["bubbleId"] == trusted[refkey(b)]["bubbleId"]
    assert [r["ball"] for r in s.snapshot(p, a).upserts].count(b) == 1


def test_a_cloaked_global_neighbor_disappears_from_every_other_view_while_remaining_in_the_trusted_feed(s):
    p = s.place("public")
    a, b, marker = ship(s, p, 1), ship(s, p, 2, 4e8), ship(s, p, 3, 10, isGlobal=True)
    for ego in (a, b):
        assert refkey(marker) in s.snapshot(p, ego).records
    receipt = s.control(p, marker, cloak={"mode": "CLOAK_MODE_GM"})
    for ego in (a, b):
        assert s.at(p, receipt["committedTick"], ego).removals == [marker]
    assert s.snapshot(p).records[refkey(marker)]["isCloaked"]


def test_uncloaking_a_global_ball_outside_the_egos_bubble_adds_it_back_at_its_current_position(s):
    p = s.place("public")
    a, beacon = ship(s, p, 1), ship(s, p, 2, 4e8, isGlobal=True, velocityMps={"x": 200})
    s.control(p, beacon, cloak={"mode": "CLOAK_MODE_GM"})
    assert refkey(beacon) not in s.snapshot(p, a).records
    r = s.control(p, beacon, uncloak={})
    key = refkey(beacon)
    observed = s.at(p, r["committedTick"], a).records[key]
    assert observed == s.at(p, r["committedTick"]).records[key]["state"]


def test_turning_off_global_visibility_for_a_same_bubble_neighbor_keeps_it_visible_without_a_removal(s):
    p = s.place("public")
    ego, neighbor = ship(s, p, 1), ship(s, p, 2, 10, isGlobal=True)
    r = s.control(p, neighbor, setGlobal=False)
    assert neighbor not in s.at(p, r["committedTick"], ego).removals
    assert refkey(neighbor) in s.snapshot(p, ego).records


def test_a_stationary_local_ball_enters_and_leaves_the_view_as_the_ego_crosses_bubbles(s):
    _, added, neighbor = crossing(s, True)
    assert vector(added.records[refkey(neighbor)]["positionM"]) == (100, 0, 0)


def test_a_local_ball_crossing_the_egos_bubble_boundary_emits_one_removal_then_a_complete_upsert_on_reentry(
    s,
):
    _, added, neighbor = crossing(s, False)
    assert {"ball", "positionM", "velocityMps", "mode"} <= added.records[refkey(neighbor)].keys()


def test_a_ship_leaving_and_reentering_view_without_being_destroyed_keeps_its_generation(s):
    lost, found, ball = crossing(s, False)
    assert lost.removals == [ball] and found.records[refkey(ball)]["ball"] == ball


def test_an_unobserved_ball_spawned_and_removed_outside_the_egos_view_emits_no_identifying_record_or_removal(
    s,
):
    p = s.place("public")
    ego = ship(s, p, 1)
    with s.watch(p, ego) as feed:
        feed.frame()
        remote = ship(s, p, 2, 1e10)
        end = s.control(p, remote, remove={})
        while feed.last < int(end["committedTick"]):
            f = feed.frame()
            assert refkey(remote) not in f.records and remote not in f.removals


def test_a_visible_neighbor_removed_while_the_ego_moves_generates_one_removal_for_the_correct_lifetime(s):
    p = s.place("public")
    ego, neighbor = ship(s, p, 1, velocityMps={"x": 5}), ship(s, p, 2, 20)
    assert refkey(neighbor) in s.snapshot(p, ego).records
    r = s.control(p, neighbor, remove={})
    f = s.at(p, r["committedTick"], ego)
    assert f.removals == [neighbor] and vector(f.records[refkey(ego)]["velocityMps"])[0] > 0


def test_a_removed_neighbor_respawned_with_the_same_id_in_one_tick_yields_an_old_generation_removal_and_new_generation_upsert(
    s,
):
    p = s.place("public")
    ego, before = ship(s, p, 1), ship(s, p, 2, 20)
    _, born = s.batch(
        p,
        [
            s.request(p, "control", {"subject": before, "remove": {}}),
            s.spawn_request(p, 2, positionM={"x": 30}),
        ],
    )
    f = s.at(p, born["committedTick"], ego)
    assert f.removals == [before] and born["ball"] != before and refkey(born["ball"]) in f.records


def test_simultaneous_ego_and_neighbor_movement_uses_both_post_tick_positions_for_the_visibility_decision(s):
    p = s.place("public")
    ego, near = [ship(s, p, i, 100 * i, maxSpeedMps=850000, massKg=1000, speedFraction=1) for i in (1, 2)]
    with s.watch(p) as trusted, s.watch(p, ego) as view:
        t, v = trusted.frame(), view.frame()
        all_state, local = t.install(), v.install()
        while trusted.last < view.last:
            all_state = trusted.frame().install(all_state)
        s.batch(
            p,
            [
                s.request(p, "control", {"subject": ref, "gotoDirection": {"x": sign}})
                for ref, sign in ((ego, 1), (near, -1))
            ],
        )
        initial = [vector(all_state[refkey(ref)]["state"]["positionM"]) for ref in (ego, near)]
        for _ in range(int(s.profile.get("movement_ticks", 120))):
            all_state = trusted.frame().install(all_state)
            local = view.frame().install(local)
            assert local == visible(all_state, ego)
            if refkey(near) not in local:
                assert all(
                    vector(all_state[refkey(x)]["state"]["positionM"]) != start
                    for x, start in zip((ego, near), initial)
                )
                break
        else:
            raise AssertionError("moving pair never crossed a visibility boundary")


def test_a_same_tick_cloak_and_global_change_never_exposes_an_intermediate_hidden_position_to_a_player(s):
    p = s.place("public")
    ego, far = ship(s, p, 1), ship(s, p, 2, 1e10)
    assert refkey(far) not in s.snapshot(p, ego).records
    a, b = s.batch(
        p,
        [
            s.request(p, "control", {"subject": far, "setGlobal": True}),
            s.request(p, "control", {"subject": far, "cloak": {"mode": "CLOAK_MODE_GM"}}),
        ],
    )
    f = s.at(p, a["committedTick"], ego)
    assert refkey(far) not in f.records and far not in f.removals
    record = s.at(p, b["committedTick"]).records[refkey(far)]
    assert record["isCloaked"] and record["isGlobal"]


def test_a_trusted_ballpark_snapshot_includes_cloaked_and_out_of_view_replicated_balls_but_excludes_private_lifetimes(
    s,
):
    p = s.place("public")
    group = scene(s, p)
    private = ship(s, p, -1, 0, isGlobal=True)
    f = s.snapshot(p)
    assert set(f.records) == {refkey(x) for x in group} and refkey(private) not in f.records
    assert f.records[refkey(group[-1])]["isCloaked"]


def test_an_observer_view_exposes_neither_the_trusted_bubble_membership_nor_cloak_flags_for_other_balls(s):
    p = s.place("public")
    ego, near, _, _, _ = scene(s, p)
    assert "bubbleId" in s.snapshot(p).records[refkey(near)]
    states = s.snapshot(p, ego).upserts
    assert any(r["ball"] == near for r in states)
    assert all(not {"bubbleId", "isCloaked", "isGlobal", "state"}.intersection(r) for r in states)


def test_destroying_the_ego_ends_its_watch_with_not_found_even_if_a_new_ball_immediately_reuses_the_item_id(
    s,
):
    p = s.place("public")
    ego = ship(s, p, 1)
    with s.watch(p, ego) as feed:
        feed.frame()
        _, born = s.batch(p, [s.request(p, "control", {"subject": ego, "remove": {}}), s.spawn_request(p, 1)])
        expect("NOT_FOUND", feed.through, born["committedTick"])
        assert born["ball"] != ego and refkey(born["ball"]) in s.snapshot(p, born["ball"]).records


def test_two_authorized_observers_of_the_same_tick_receive_distinct_views_according_to_their_own_egos(s):
    p = s.place("public")
    a, near, b, _, _ = scene(s, p)
    r = s.control(p, near, gotoDirection={"x": 1})
    left, right = [s.at(p, r["committedTick"], ego) for ego in (a, b)]
    assert left.tick == right.tick and refkey(near) in left.records and refkey(near) not in right.records


def test_a_global_ball_in_another_match_never_appears_in_an_observers_snapshot_even_with_equal_bubble_and_ball_ids(
    s,
):
    a, b = s.place("public"), s.place("other")
    ego = ship(s, a, 1)
    mine = ship(s, a, 2, 20)
    s.spawn(b, 1, "other")
    theirs = s.spawn(b, 2, "other", isGlobal=True, positionM={"x": 90})["ball"]
    assert mine == theirs
    assert (
        s.snapshot(a).records[refkey(mine)]["bubbleId"] == s.snapshot(b).records[refkey(theirs)]["bubbleId"]
    )
    assert vector(s.snapshot(a, ego).records[refkey(mine)]["positionM"]) == (20, 0, 0)


def test_reconstructing_each_players_view_from_the_trusted_tick_and_visibility_rules_matches_its_public_feed(
    s,
):
    p = s.place("public")
    a, near, b, beacon, hidden = scene(s, p)
    for ego in (a, b):
        with s.watch(p) as trusted, s.watch(p, ego) as feed:
            all_state, local = trusted.frame().install(), feed.frame().install()
            while trusted.last < feed.last:
                all_state = trusted.frame().install(all_state)
            assert local == visible(all_state, ego)
            r = s.control(p, beacon, setGlobal=(ego == b))
            while feed.last < int(r["committedTick"]):
                local = feed.frame().install(local)
                all_state = trusted.frame().install(all_state)
                assert local == visible(all_state, ego)


CASES = suite(list(globals().values()))
