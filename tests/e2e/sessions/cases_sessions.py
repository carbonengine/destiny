from contextlib import ExitStack

from serving.client import GRPC, HTTP, Serving, expect, refkey
from serving.cases_auth import open_session, private_frame
from operations.control import Operator
from .observations import (
    World,
    align,
    flight,
    same_motion,
    shadow_frames,
    state,
    states,
    unique_ids,
    vec,
)


def aim(s, p, a, direction):
    return s.control(p, a, gotoDirection={"x": direction})


def spawn_pair(s, p, keys=("public", "public")):
    refs = []
    for key, x, i in zip(keys, (-20, 20), (71, 72)):
        refs.append(
            s.spawn(
                p,
                i,
                key,
                positionM={"x": x},
                isMassive=True,
                radiusM=5,
                massKg=13_000_000,
                maxSpeedMps=35,
                speedFraction=1,
            )["ball"]
        )
    return refs


def collision(s, p, a, b, worlds):
    start = align(*worlds)
    aim(s, p, a, 1)
    aim(s, p, b, -1)
    closest = float("inf")
    for tick in range(start + 1, start + 101):
        readings = [w.through(tick) for w in worlds]
        x, y = (state(readings[0], r) for r in (a, b))
        distance = abs(vec(y)[0] - vec(x)[0])
        for obs in readings[1:]:
            same_motion(x, state(obs, a))
            same_motion(y, state(obs, b))
        if (
            distance > closest
            and vec(x, "velocityMps")[0] < 0
            and vec(y, "velocityMps")[0] > 0
        ):
            assert closest < 40
            return tick
        closest = min(distance, closest)
    raise AssertionError("no post-contact separation observed")


def test_two_fleets_matched_into_open_space_approach_collide_and_observe_the_same_post_contact_positions_on_the_same_tick(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public", "fleet-a")
        same = s.place("public", "fleet-b")
        assert p["authority"] == same["authority"]
        a, b = spawn_pair(s, p, ("fleet-a", "fleet-b"))
        with World(s, p, a) as left, World(s, same, b) as right:
            collision(s, p, a, b, [left, right])


def lethal(ctx, s, p):
    a, b = spawn_pair(s, p)
    ctx.call(
        "ops",
        "set_rule",
        system=s.system,
        authority=p["authority"],
        rule="destroy_on_contact",
        ball=b,
    )
    return a, b


def destroyed_tick(world, victim):
    for _ in range(120):
        frame = world.advance()
        if victim in frame.removals:
            assert refkey(victim) not in world.balls
            return frame.tick
    raise AssertionError("contact failed to remove the designated ship")


def test_a_match_configured_for_lethal_collision_damage_removes_the_destroyed_ship_and_ends_its_ego_watch_on_the_impact_tick(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        a, b = lethal(ctx, s, p)
        with World(s, p) as all_balls, World(s, p, b) as victim:
            align(all_balls, victim)
            aim(s, p, a, 1)
            aim(s, p, b, -1)
            ended = destroyed_tick(all_balls, b)
            victim.through(ended - 1)
            expect("NOT_FOUND", victim.advance)
            assert refkey(a) in all_balls.balls
            s.balls.pop((p["authority"]["matchId"], refkey(b)), None)


def test_two_isolated_encounters_using_identical_item_ids_evolve_independently_while_a_third_client_resolves_each_route(
    ctx,
):
    with Serving(ctx) as s:
        p, q = s.place("encounter-a"), s.place("encounter-b")
        a = s.spawn(p, 73, "encounter-a", speedFraction=1)["ball"]
        b = s.spawn(q, 73, "encounter-b", speedFraction=1)["ball"]
        aim(s, p, a, 1)
        aim(s, q, b, -1)
        assert s.resolve("encounter-a", binding=HTTP)["authority"] == p["authority"]
        assert (
            s.resolve("encounter-b", binding=GRPC)["authority"]
            == q["authority"]
            != p["authority"]
        )
        assert (
            vec(state(s.snapshot(p, a).records, a))[0]
            > 0
            > vec(state(s.snapshot(q, b).records, b))[0]
        )


def test_an_escort_joining_a_moving_fleet_can_acquire_a_live_target_in_its_bubble_and_follow_it_after_reconnect(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("fleet")
        leader = s.spawn(p, 71, "fleet", speedFraction=1)["ball"]
        aim(s, p, leader, 1)
        q = s.place("fleet", "escort")
        assert p["authority"] == q["authority"]
        escort = s.spawn(q, 72, "escort", positionM={"x": -350}, speedFraction=1)[
            "ball"
        ]
        s.control(q, escort, follow={"target": leader, "surfaceRangeM": 12})
        seen = s.snapshot(q, escort)
        with s.watch(s.resolve("escort"), ego=escort, after=seen.tick) as back:
            world = back.frame().install(seen.records)
            record = state(world, escort)
            assert (
                record["mode"] == "BALL_MODE_FOLLOW"
                and vec(record, "velocityMps")[0] > 0
            )
            assert refkey(leader) in world


def test_a_pursuer_losing_a_target_to_cloak_can_reacquire_it_after_uncloaking_in_the_same_bubble(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        target = s.spawn(p, 71)["ball"]
        chaser = s.spawn(p, 72, positionM={"x": 90}, speedFraction=1)["ball"]
        chase = lambda: s.control(p, chaser, follow={"target": target})
        chase()
        s.control(p, target, cloak={"mode": "CLOAK_MODE_GM"})
        expect("FAILED_PRECONDITION", chase)
        assert refkey(target) not in s.snapshot(p, chaser).records
        s.control(p, target, uncloak={})
        chase()
        world = s.snapshot(p, chaser).records
        assert (
            refkey(target) in world
            and state(world, chaser)["mode"] == "BALL_MODE_FOLLOW"
        )


def test_a_pilot_reconnecting_while_its_ship_is_in_warp_rejoins_the_same_lifetime_and_observes_one_arrival(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        ego = s.spawn(p, 71, velocityMps={"x": 1000}, speedFraction=1)["ball"]
        s.control(
            p,
            ego,
            warpTo={"destinationM": {"x": 4e8}, "minRangeM": 100, "warpFactor": 1000},
        )
        start = s.snapshot(p, ego)
        assert state(start.records, ego)["mode"] == "BALL_MODE_WARP"
        with s.watch(s.resolve("public"), ego=ego, after=start.tick) as back:
            balls = start.records
            arrivals = stable = 0
            mode = "BALL_MODE_WARP"
            for _ in range(int(s.profile.get("warpObservationTicks", 2000))):
                balls = back.frame().install(balls)
                now = state(balls, ego)["mode"]
                arrivals += int(mode == "BALL_MODE_WARP" and now != "BALL_MODE_WARP")
                mode = now
                stable = stable + 1 if now != "BALL_MODE_WARP" else 0
                if stable == 3:
                    break
            assert arrivals == 1 and stable == 3


def test_a_disconnected_player_rejoining_after_destruction_cannot_control_or_observe_the_replacement_ship_via_the_old_session(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        old = s.spawn(p, 88)["ball"]
        player = open_session(s,p,old)
        assert refkey(old) in private_frame(s,p,player,old).records
        route=player.get("simulation_endpoints",{}).get(HTTP)
        def steer(ball):
            cmd=s.request(p,"control",{"subject":ball,"gotoDirection":{"x":1}})
            return s.call(p,"ApplyCommand",cmd,HTTP,player["metadata"],uri=route)
        assert steer(old)["ball"]==old
        s.control(p, old, remove={})
        new = s.spawn(p, 88)["ball"]
        assert refkey(old) != refkey(new)
        for ref in (old, new):
            expect(
                {"PERMISSION_DENIED", "NOT_FOUND", "UNAUTHENTICATED"},
                private_frame,s,p,player,ref,
            )
        expect(
            {"PERMISSION_DENIED", "UNAUTHENTICATED"},
            steer,new,
        )


def test_a_ball_created_controlled_and_removed_during_an_observer_disconnect_is_absent_after_resumption_without_a_ghost_lifetime(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        eye = s.spawn(p, 71)["ball"]
        before = s.snapshot(p, eye)
        ephemeral = s.spawn(p, 19, speedFraction=1)["ball"]
        aim(s, p, ephemeral, 1)
        end = s.control(p, ephemeral, remove={})
        world = before.records
        seen = False
        with s.watch(p, ego=eye, after=before.tick) as stream:
            while True:
                frame = stream.frame()
                world = frame.install(world)
                seen |= refkey(ephemeral) in world
                if frame.tick >= int(end["committedTick"]):
                    break
        assert (
            seen
            and refkey(ephemeral) not in world
            and world.keys() == s.snapshot(p, eye).records.keys()
        )


def test_two_clients_on_different_bindings_rejoin_after_a_handoff_and_agree_on_ball_generations_tick_and_positions(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        eye = s.spawn(p, 72, speedFraction=1)["ball"]
        aim(s, p, eye, 1)
        before = s.snapshot(p, eye)
        new = s.move(p)
        with (
            World(s, new, eye, binding=HTTP) as http,
            World(s, new, eye, binding=GRPC) as grpc,
        ):
            assert align(http, grpc) >= before.tick
            assert http.balls.keys() == grpc.balls.keys() == before.records.keys()
            same_motion(state(http.balls, eye), state(grpc.balls, eye))


def test_a_disjoint_encounter_joins_public_space_only_after_draining_and_retiring_and_its_old_commands_cannot_change_the_new_match(
    ctx,
):
    with Serving(ctx) as s:
        old, space = s.place("pocket"), s.place("public")
        local = s.spawn(old, 11, "pocket")["ball"]
        expect("FAILED_PRECONDITION", s.place, "pocket", "public")
        s.control(old, local, remove={})
        s.retire(old)
        combined = s.place("pocket", "public")
        assert combined["authority"] == space["authority"]
        reborn = s.spawn(combined, 11, "pocket")["ball"]
        expect(
            {"FAILED_PRECONDITION", "NOT_FOUND", "UNAVAILABLE"}, aim, s, old, local, 1
        )
        assert (
            state(s.snapshot(space, reborn).records, reborn)["mode"] == "BALL_MODE_STOP"
        )


def test_a_returning_fleet_after_a_rolling_upgrade_keeps_its_match_and_sees_every_admitted_command_take_effect_once(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("fleet")
        req = s.spawn_request(p, 45, "fleet")
        receipt = s.apply(p, req)
        ops=Operator(ctx,s)
        image=ops.setting("releases")["next"]
        with ops.policy(image=image):
            ops.eventually(lambda:ops.run("rollout_status")["ready"])
            new = s.resolve("fleet")
            assert new["authority"]["matchId"] == p["authority"]["matchId"]
            assert s.apply(new, {**req, "authority": new["authority"]}) == receipt
            assert set(s.snapshot(new).records) == {refkey(receipt["ball"])}


def test_replaying_a_session_with_all_ball_ids_consistently_renamed_preserves_observable_trajectories_and_visibility_for_a_nontied_scene(
    ctx,
):
    ids = unique_ids()
    a, b = shadow_frames(ctx, flight()), shadow_frames(ctx, flight(ids))
    for left, right in zip(a, b):
        ls, rs = states(left), states(right)
        assert set(ls) == {71, 72} and set(rs) == set(ids)
        for i, j in zip((71, 72), ids):
            same_motion(ls[i], rs[j])
        assert [
            (r.get("isCloaked", False), r.get("isGlobal", False))
            for r in left["records"]
        ] == [
            (r.get("isCloaked", False), r.get("isGlobal", False))
            for r in right["records"]
        ]


def test_simulating_two_noninteracting_groups_together_or_apart_produces_equivalent_motion_for_each_group(
    ctx,
):
    inputs = flight()
    combined = shadow_frames(ctx, inputs)
    for key, index in ((71, 0), (72, 1)):
        separate = shadow_frames(
            ctx, [[inputs[0][index], inputs[0][index + 2]]] + inputs[1:]
        )
        for a, b in zip(combined, separate):
            assert set(states(b)) == {key}
            same_motion(states(a)[key], states(b)[key])


def test_translating_an_isolated_scene_and_all_command_destinations_by_the_same_exact_offset_translates_the_observed_path_without_changing_velocity(
    ctx,
):
    offset = (65536, -4096, 1024)
    a, b = shadow_frames(ctx, flight()), shadow_frames(ctx, flight(offset=offset))
    for left, right in zip(a, b):
        for key in (71, 72):
            same_motion(states(left)[key], states(right)[key], offset)


def test_a_configured_contact_effect_that_removes_a_leader_stops_its_followers_and_publishes_all_three_results_in_one_tick(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        hitter, leader = lethal(ctx, s, p)
        escort = s.spawn(p, 19, positionM={"x": 85}, speedFraction=1)["ball"]
        s.control(p, escort, follow={"target": leader})
        with World(s, p) as world:
            assert state(world.balls, escort)["mode"] == "BALL_MODE_FOLLOW"
            aim(s, p, hitter, 1)
            aim(s, p, leader, -1)
            hit = destroyed_tick(world, leader)
            assert state(world.balls, escort)["mode"] == "BALL_MODE_STOP"
            assert refkey(hitter) in world.balls and world.tick == hit
            s.balls.pop((p["authority"]["matchId"], refkey(leader)), None)


def test_pausing_all_observer_connections_during_an_encounter_does_not_change_its_contact_tick_or_configured_destruction_outcome(
    ctx,
):
    with Serving(ctx) as s, ExitStack() as stack:
        rounds = []
        for key, observe in (("visible", True), ("unwatched", False)):
            p = s.place(key, "public-" + key)
            a, b = spawn_pair(s, p, (key, key))
            clock=s.spawn(p,-1,key,positionM={"z":1e9},isInteractive=False)["ball"]
            ctx.call(
                "ops",
                "set_rule",
                system=s.system,
                authority=p["authority"],
                rule="destroy_on_contact",
                ball=b,
            )
            before = s.snapshot(p)
            observer = (
                stack.enter_context(s.watch(p, after=before.tick)) if observe else None
            )
            requests = [
                s.request(
                    p, "control", {"subject": ball, "gotoDirection": {"x": direction}}
                )
                for ball, direction in ((a, 1), (b, -1))
            ]
            receipts = s.batch(p, requests)
            start = int(receipts[0]["committedTick"])
            if not observe:
                assert rounds, "the connected trial never observed the impact"
                for _ in range(rounds[0]+2):
                    stamp=s.control(p,clock,stop={})
                    if int(stamp["committedTick"])>start+rounds[0]:
                        break
                assert int(stamp["committedTick"])>start+rounds[0]
                observer = stack.enter_context(s.watch(p, after=before.tick))
            for _ in range(120):
                frame = observer.frame()
                if b in frame.removals:
                    rounds.append(frame.tick - start)
                    s.balls.pop((p["authority"]["matchId"], refkey(b)), None)
                    break
        assert len(rounds) == 2 and rounds[0] == rounds[1]


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
