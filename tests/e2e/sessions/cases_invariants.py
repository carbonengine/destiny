"""Cross-session relations checked at public command, physics and stream boundaries."""

import json
import math
import ssl
import urllib.request
import secrets
from copy import deepcopy
from datetime import datetime, timezone

from gameplay.world import World as NativeWorld, near
from legacy.classic import Park
from migration.support import cli, pinned, require_success
from runtime import Unavailable
from serving.transport import PACKAGE, SERVICES
from serving.client import GRPC, HTTP, Serving, endpoint, receipt_order, refkey
from .cases_sessions import collision
from .observations import (
    World,
    control,
    same_motion,
    shadow_frames,
    spawn,
    state,
    states,
    unique_ids,
    vec,
)


def named(prefix):
    return prefix + "-" + secrets.token_hex(7)


def contact_inputs(ids, extra=False, mirrored=False, third=False):
    a, b = ids
    sign = -1 if mirrored else 1
    shift = 35 + a % 13
    inputs = [
        spawn(1, a, (sign * (shift - 20), 0, 0), (sign * 15, 0, 0), True),
        spawn(2, b, (sign * (shift + 20), 0, 0), (-sign * 15, 0, 0), True),
        control(3, a, gotoDirection={"x": sign}),
        control(4, b, gotoDirection={"x": -sign}),
    ]
    if third:
        inputs.append(spawn(5, b + 1, (sign * (shift + 43), 0, 0), (-sign * 8, 0, 0), True))
    if extra:
        inputs.append(spawn(6, b + 900, (3e9, -4e9, 0), (0, 11, 0), True))
    return [inputs] + [[] for _ in range(10)]


def first_contact(frames, a, b):
    for frame in frames:
        balls = states(frame)
        if vec(balls[a], "velocityMps")[0] < 0 and vec(balls[b], "velocityMps")[0] > 0:
            return int(frame["tick"])
    raise AssertionError("both ships must rebound before the end of the contact encounter")


def order_frame(s, p, requests):
    results = s.batch(p, requests)
    assert all(isinstance(r, dict) for r in results), results
    ranks = list(map(receipt_order, results))
    assert len({tick for tick, _ in ranks}) == 1 and [i for _, i in ranks] == list(
        range(ranks[0][1], ranks[0][1] + len(requests))
    )
    return results, ranks[0][0]


def body_for_shadow(request, system):
    return {
        **request,
        "authority": {"solarSystemId": str(system), "epoch": "1", "matchId": "shadow"},
    }


def play_turns(s, p, key, ids, *, binding=None, split=None):
    """Record actual admission ticks, allowing idle ticks while a worker changes owner."""
    a, b = ids
    requests = [
        s.spawn_request(p, a, key, speedFraction=1, positionM={"x": -80}, radiusM=3),
        s.spawn_request(p, b, key, positionM={"x": 80}, radiusM=3),
    ]
    receipts = []
    for req in requests:
        receipts.append(s.apply(p, req, binding=binding))
    self_ref, other = (r["ball"] for r in receipts)
    commands = [
        (self_ref, {"gotoDirection": {"x": 1}}),
        (other, {"cloak": {"mode": "CLOAK_MODE_NORMAL"}}),
        (self_ref, {"gotoDirection": {"y": 1}}),
        (self_ref, {"stop": {}}),
    ]
    after_move = None
    for i, (ref, action) in enumerate(commands):
        if i == split:
            old = p
            p = s.move(p)
            assert p["authority"]["matchId"] == old["authority"]["matchId"] and int(
                p["authority"]["epoch"]
            ) > int(old["authority"]["epoch"])
            after_move = s.snapshot(p, self_ref, binding=binding)
        req = s.request(p, "control", {"subject": ref, **action})
        requests.append(req)
        receipts.append(s.apply(p, req, binding=binding))
    observed = s.snapshot(p, self_ref, binding=binding)
    if split == len(commands):
        p = s.move(p)
        after_move = observed = s.snapshot(p, self_ref, binding=binding)
    assert set(observed.records) == {refkey(self_ref)}
    return requests, receipts, observed, after_move


def replay_admissions(ctx, key, requests, receipts, frame):
    first = int(receipts[0]["committedTick"])
    batches = [[] for _ in range(frame.tick - first + 1)]
    for req, receipt in zip(requests, receipts):
        batches[int(receipt["committedTick"]) - first].append(body_for_shadow(req, 43))
    results = shadow_frames(
        ctx, batches, interval=int(frame.header["tickIntervalMs"]), affinities=[key]
    )
    for result, commands in zip(results, batches):
        for command, outcome in zip(commands, result["outcomes"]):
            expected = next(r for r in receipts if r["commandId"] == command["commandId"])
            assert outcome["ball"] == expected["ball"]
    balls = states(results[-1])
    ego = int(receipts[0]["ball"]["ballId"])
    same_motion(balls[ego], state(frame.records, receipts[0]["ball"]))
    hidden = receipts[1]["ball"]
    assert any(r["state"]["ball"] == hidden and r["isCloaked"] for r in results[-1]["records"])
    return results


def test_for_fresh_item_ids_outside_the_published_examples_a_complete_place_spawn_steer_watch_remove_session_returns_the_requested_lifetimes(
    ctx,
):
    with Serving(ctx) as s:
        key = named("fleet")
        p = s.place(key)
        with World(s, p) as view:
            for i in unique_ids():
                born = s.spawn(p, i, key, speedFraction=1)
                ref = born["ball"]
                assert refkey(ref) == (i, 1)
                assert refkey(ref) in view.through(int(born["committedTick"]))
                move = s.control(p, ref, gotoDirection={"z": 1})
                assert (
                    vec(state(view.through(int(move["committedTick"])), ref), "velocityMps")[2] > 0
                )
                end = s.control(p, ref, remove={})
                assert end["ball"] == ref and refkey(ref) not in view.through(
                    int(end["committedTick"])
                )


def test_randomly_selected_disjoint_affinity_groups_stay_isolated_while_every_overlapping_group_can_observe_local_contact(
    ctx,
):
    with Serving(ctx) as s:
        keys = [named("group") for _ in range(4)]
        places = [s.place(k) for k in keys[::2]]
        assert places[0]["authority"] != places[1]["authority"]
        ids = unique_ids()
        for i, p in enumerate(places):
            main, ally = keys[2 * i : 2 * i + 2]
            shared = s.place(main, ally)
            assert p["authority"] == shared["authority"] == s.resolve(ally)["authority"]
            a, b = [
                s.spawn(
                    p,
                    ids[n] + i * 10,
                    k,
                    positionM={"x": x},
                    radiusM=5,
                    massKg=13e6,
                    maxSpeedMps=35,
                    speedFraction=1,
                    isMassive=True,
                )["ball"]
                for n, (k, x) in enumerate(((main, -20), (ally, 20)))
            ]
            with World(s, p, a) as eye, World(s, shared, b) as neighbor:
                collision(s, p, a, b, [eye, neighbor])
            assert {refkey(a), refkey(b)}.isdisjoint(s.snapshot(places[1 - i]).records)


def test_permuting_independent_same_tick_commands_for_distant_ships_changes_receipt_order_but_preserves_each_ships_final_motion(
    ctx,
):
    with Serving(ctx) as s:
        observations = []
        for reverse in (False, True):
            key = named("ordering")
            p = s.place(key)
            refs = [
                s.spawn(p, i, key, positionM={"x": 800000 * i}, speedFraction=1)["ball"]
                for i in (1, 2)
            ]
            cmds = [
                s.request(p, "control", {"subject": r, "gotoDirection": v})
                for r, v in zip(refs, ({"z": 1}, {"y": 1}))
            ]
            if reverse:
                cmds.reverse()
            with World(s, p) as watch:
                receipts, t = order_frame(s, p, cmds)
                assert [r["ball"] for r in receipts] == (refs[::-1] if reverse else refs)
                states_at = watch.through(t + 2)
                observations.append([state(states_at, r) for r in refs])
        for a, b in zip(*observations):
            same_motion(a, b)


def test_reversing_two_noncommuting_steering_commands_for_the_same_ship_changes_its_final_heading_to_the_last_command(
    ctx,
):
    key = unique_ids()[0]
    for first, last, axis in (({"x": 1}, {"y": 1}, 1), ({"y": 1}, {"x": 1}, 0)):
        trace = [
            [
                spawn(1, key),
                control(2, key, gotoDirection=first),
                control(3, key, gotoDirection=last),
            ],
            [],
        ]
        frame = shadow_frames(ctx, trace)[-1]
        velocity = vec(states(frame)[key], "velocityMps")
        assert velocity[axis] > 1 and velocity[1 - axis] == 0


def test_inserting_an_identical_retried_command_at_each_tick_of_a_flight_preserves_all_positions_velocities_and_live_ball_counts(
    ctx,
):
    key = unique_ids()[0]
    seed = spawn(1, key)
    controls = [control(i + 2, key, gotoDirection={"xyz"[i % 3]: 1}) for i in range(8)]
    inputs = [[seed]] + [[c] for c in controls]
    retries = [batch + [deepcopy(batch[-1])] for batch in inputs]
    for before, after in zip(shadow_frames(ctx, inputs), shadow_frames(ctx, retries)):
        assert before["live_ball_count"] == after["live_ball_count"] == "1"
        assert after["outcomes"] == before["outcomes"] * 2
        same_motion(states(before)[key], states(after)[key])


def test_interleaving_invalid_commands_with_known_valid_flight_inputs_preserves_the_original_motion_and_other_players_results(
    ctx,
):
    a, b = unique_ids()
    valid = contact_inputs((a, b))
    mixed = []
    for i, row in enumerate(valid):
        wrong = control(880 + i, b + 20, gotoDirection={"z": 1})
        mixed.append(row[:1] + [wrong] + row[1:])
    for baseline, test, row in zip(shadow_frames(ctx, valid), shadow_frames(ctx, mixed), valid):
        idx = min(1, len(row))
        outcomes = list(test["outcomes"])
        assert outcomes.pop(idx)["code"] == "NOT_FOUND" and outcomes == baseline["outcomes"]
        for key in (a, b):
            same_motion(states(baseline)[key], states(test)[key])


def test_mirroring_a_three_body_collision_in_a_coordinate_plane_reflects_its_observed_flight_paths_for_fresh_untied_start_positions(
    ctx,
):
    a, b = unique_ids()
    normal = shadow_frames(ctx, contact_inputs((a, b), third=True))
    reflected = shadow_frames(ctx, contact_inputs((a, b), third=True, mirrored=True))
    contact = first_contact(normal, a, b)
    assert vec(states(normal[contact - 1])[b + 1], "velocityMps")[0] < 0
    assert any(vec(states(f)[b + 1], "velocityMps")[0] > 0 for f in normal[contact:])
    for left, right in zip(normal, reflected):
        for key in (a, b, b + 1):
            for field in ("positionM", "velocityMps"):
                x, y, z = vec(states(left)[key], field)
                near(vec(states(right)[key], field), [-x, y, z])


def test_rotating_and_translating_a_compound_collision_scene_preserves_its_contact_tick_and_transforms_the_outgoing_velocity(
    ctx,
):
    def run(rotated):
        p = NativeWorld(ctx)
        p.settings(useIterativeCollision=True)
        a, b = unique_ids()
        offset = (240, -180, 70) if rotated else (0, 0, 0)

        def rotate(v):
            return [-v[2], v[1], v[0]] if rotated else list(v)

        def point(v):
            return [x + y for x, y in zip(rotate(v), offset)]

        p.ship(a, pos=point((-100, 16, 0)), vel=rotate((40, 0, 0)), mass=1e7, massive=True)
        p.ship(b, pos=point((0, 0, 0)), free=False, massive=False)
        p.call("AddMiniCapsule", *rotate((0, 16, -10)), *rotate((0, 16, 10)), 4, ball=b)
        p.call("AddMiniBall", *rotate((0, 45, 0)), 3, ball=b)
        return [r[0] for r in p.trace(7, (a,))]

    a, b = run(False), run(True)
    contact = lambda rows, i: next(t for t, r in enumerate(rows, 1) if r[i] < 0)
    assert contact(a, 3) == contact(b, 5) > 1
    for r, s in zip(a, b):
        near(s, [240 - r[2], r[1] - 180, 70 + r[0], -r[5], r[4], r[3]])


def test_adding_disconnected_distant_traffic_to_a_flight_does_not_change_its_contact_tick_or_relative_motion(
    ctx,
):
    a, b = unique_ids()
    left = shadow_frames(ctx, contact_inputs((a, b)))
    right = shadow_frames(ctx, contact_inputs((a, b), extra=True))
    assert first_contact(left, a, b) == first_contact(right, a, b)
    for x, y in zip(left, right):
        assert len(states(x)) == 2 and len(states(y)) == 3
        for key in (a, b):
            same_motion(states(x)[key], states(y)[key])


def test_fresh_equivalent_traces_over_each_advertised_binding_reproduce_the_same_command_effects_and_ego_views(
    ctx,
):
    with Serving(ctx) as s:
        discovery = s.place(named("bindings"))
        bindings = {e["binding"] for e in discovery["simulationEndpoints"]} & {
            e["binding"] for e in discovery["replicationEndpoints"]
        }
        assert bindings and bindings <= {HTTP, GRPC}, bindings
    traces = []
    for binding in sorted(bindings):
        with Serving(ctx) as s:
            key = named("trace")
            p = s.place(key, binding=binding)
            a, b = unique_ids()
            ship = s.spawn(p, a, key, binding=binding, speedFraction=1)["ball"]
            neighbor = s.spawn(p, b, key, binding=binding, positionM={"x": 500})["ball"]
            with World(s, p, ship, binding=binding) as eye:
                assert set(eye.balls) == {refkey(ship), refkey(neighbor)}
                hidden = s.control(
                    p, neighbor, binding=binding, cloak={"mode": "CLOAK_MODE_NORMAL"}
                )
                assert set(eye.through(int(hidden["committedTick"]))) == {refkey(ship)}
                turn = s.control(p, ship, binding=binding, gotoDirection={"x": 0.6, "z": 0.8})
                data = [state(eye.through(int(turn["committedTick"]) + i), ship) for i in range(3)]
                assert all(
                    vec(r, "velocityMps")[2] > 0 and r["mode"] == "BALL_MODE_GOTO" for r in data
                )
                traces.append(data)
    for trace in traces[1:]:
        for left, right in zip(traces[0], trace):
            same_motion(left, right)


def test_random_disconnects_after_complete_or_partial_frames_reconstruct_the_same_final_world_as_a_continuously_connected_observer(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        ego = s.spawn(p, unique_ids()[0], speedFraction=1)["ball"]
        with s.watch(p, ego) as continuous:
            base = continuous.frame()
            expected, actual = base.install(), base.install()
            order = [True, False, True, False]
            secrets.SystemRandom().shuffle(order)
            for direction, partial in zip(("x", "z", "y", "x"), order):
                cursor = continuous.last
                turn = s.control(p, ego, gotoDirection={direction: 1})
                committed = int(turn["committedTick"])
                received = []
                while continuous.last < committed:
                    frame = continuous.frame()
                    received.append(frame)
                    expected = frame.install(expected)
                if partial:
                    origin = endpoint(p, "replication", HTTP)
                    url = origin.rstrip("/") + f"/rpc/{PACKAGE}{SERVICES['WatchView']}/WatchView"
                    request = urllib.request.Request(
                        url,
                        data=json.dumps(
                            {"authority": p["authority"], "ego": ego, "afterTick": str(cursor)}
                        ).encode(),
                        headers={"Content-Type": "application/json", **s.identity("gateway")},
                    )
                    tls = ssl.create_default_context(cafile=s.profile.get("ca_file"))
                    with urllib.request.urlopen(request, context=tls, timeout=s.timeout) as wire:
                        prefix = wire.read(1 + secrets.randbelow(16))
                        assert prefix.startswith(b"{") and b"\n" not in prefix
                with s.watch(p, ego, after=cursor) as resumed:
                    for original in received:
                        frame = resumed.frame()
                        assert frame == original
                        actual = frame.install(actual)
                assert actual == expected and set(actual) == {refkey(ego)}


def test_for_every_split_point_in_a_short_gameplay_trace_relocating_at_that_tick_matches_the_uninterrupted_outcomes_afterwards(
    ctx,
):
    for split in (None, 0, 1, 2, 3, 4):
        with Serving(ctx) as s:
            key = named("split")
            p = s.place(key)
            reqs, receipts, final, at_move = play_turns(s, p, key, unique_ids(), split=split)
            replay_admissions(ctx, key, reqs, receipts, final)
            assert len({r["commandId"] for r in receipts}) == 6
            assert (
                at_move is None if split is None else refkey(receipts[0]["ball"]) in at_move.records
            )
            active = s.resolve(key)
            for req, receipt in zip(reqs, receipts):
                assert s.apply(active, {**req, "authority": active["authority"]}) == receipt


def test_a_session_with_new_affinity_and_command_ids_exercises_the_same_steering_and_visibility_in_shadow_and_in_an_isolated_serving_deployment(
    ctx,
):
    with Serving(ctx) as s:
        key = named("flight")
        p = s.place(key)
        reqs, receipts, final, _ = play_turns(s, p, key, unique_ids())
        frames = replay_admissions(ctx, key, reqs, receipts, final)
        assert len({q["commandId"] for q in reqs}) == len(reqs)
        first = int(receipts[0]["committedTick"])
        for r in receipts[2:]:
            tick = int(r["committedTick"])
            shadow = frames[tick - first]
            observed = s.at(p, tick, receipts[0]["ball"])
            for record in observed.records.values():
                same_motion(record, states(shadow)[int(record["ball"]["ballId"])])
        assert vec(state(final.records, receipts[0]["ball"]), "velocityMps")[1] > 0


def test_the_same_session_executed_across_a_day_boundary_and_a_daylight_saving_transition_preserves_tick_order_and_travel_times(
    ctx,
):
    starts = [(2025, 1, 1, 4, 0, 0), (2025, 1, 1, 12, 59, 58), (2025, 4, 5, 15, 59, 58)]
    runs = []
    for index, start in enumerate(starts):
        p = NativeWorld(ctx, "clock-" + str(index))
        beginning = p.request(
            "host_time",
            timezone="Australia/Melbourne",
            unix_seconds=int(datetime(*start, tzinfo=timezone.utc).timestamp()),
        )
        p.ship()
        p.goto()
        p.call("Start")
        elapsed = [p.request("clock", milliseconds=0)]
        motions = [p.motion()]
        for _ in range(5):
            elapsed.append(p.request("clock", milliseconds=1000))
            motions.append(p.motion())
        end = p.request("host_time")
        p.call("Pause")
        if index == 1:
            assert end[0] != beginning[0], (beginning, end)
        if index == 2:
            assert beginning[1] - end[1] == 3600, (beginning, end)
        assert elapsed == list(range(1, 7)) and motions[-1][0] > motions[0][0]
        runs.append(motions)
    for trace in runs[1:]:
        for before, after in zip(runs[0], trace):
            near(before, after)


def test_different_supported_host_locales_preserve_numeric_values_case_sensitive_keys_and_motion_in_the_same_replay(
    ctx,
):
    locales = ctx.config.get("session_locale_endpoints", {})
    if len(locales) < 2 or len(set(locales.values())) < 2:
        raise Unavailable(
            "session_locale_endpoints requires two isolated public shadow endpoints launched under different host locales"
        )
    a, b = unique_ids()
    key = named("Fleet")
    wrong = key.swapcase()
    trace = [
        [spawn(1, a, (1234.125, 7.25, -0.5)), spawn(2, b)],
        [control(3, a, gotoDirection={"x": 0.6, "y": 0.8})],
        [],
        [],
    ]
    trace[0][0]["spawn"]["affinityKey"] = key
    trace[0][1]["spawn"]["affinityKey"] = wrong
    runs = []
    for url in locales.values():
        frames = shadow_frames(ctx, trace, endpoint=url, affinities=[key])
        assert frames[0]["outcomes"][1].get("code") and all(set(states(f)) == {a} for f in frames)
        assert vec(states(frames[0])[a]) == (1234.125, 7.25, -0.5)
        assert vec(states(frames[-1])[a])[0] > 1234.125
        runs.append(frames)
    assert all(run == runs[0] for run in runs)


def test_fresh_held_out_collision_and_handoff_sessions_still_match_the_approved_reference_after_the_published_release_examples_pass(
    ctx,
):
    endpoint = ctx.config.get("shadow_candidate_http")
    if not endpoint:
        raise Unavailable("shadow_candidate_http is required for held-out release comparison")
    for example in ("ordered", "collision"):
        require_success(
            cli(ctx, "replay", pinned(example), "--candidate-http", endpoint, "--repeat", "1")
        )
    a, b = unique_ids()
    inputs = contact_inputs((a, b))
    observed = shadow_frames(ctx, inputs)
    first_contact(observed, a, b)
    oracle = Park(ctx, "heldout", "park", channel="legacy_reference")
    for i, req in zip((a, b), inputs[0][:2]):
        body = req["spawn"]
        oracle.spawn(
            i,
            position=[body["positionM"][axis] for axis in "xyz"],
            velocity=[body["velocityMps"][axis] for axis in "xyz"],
            mass=13e6,
            radius=5,
            speed=100,
            agility=0.9,
            fraction=0.8,
            massive=True,
        )
    oracle.cmd("GotoDirection", a, 1, 0, 0)
    oracle.cmd("GotoDirection", b, -1, 0, 0)
    for frame in observed:
        oracle.tick()
        baseline = oracle.balls()
        for i in (a, b):
            near(vec(states(frame)[i]), baseline[str(i)]["position"])
            near(vec(states(frame)[i], "velocityMps"), baseline[str(i)]["velocity"])
    with Serving(ctx) as s:
        key = named("handoff")
        p = s.place(key)
        ship = s.spawn(
            p,
            a,
            key,
            positionM={"x": 17, "y": 21},
            radiusM=2,
            massKg=1e6,
            maxSpeedMps=50,
            agility=1,
            speedFraction=1,
        )["ball"]
        baseline = Park(ctx, "fixed", "park", channel="legacy_reference")
        baseline.spawn(a, position=[17, 21, 0], radius=2)
        moved = s.move(p)
        with World(s, moved, ship) as watch:
            near(vec(state(watch.balls, ship)), baseline.balls()[str(a)]["position"])
            applied = s.control(moved, ship, gotoDirection={"y": 1})
            step_ms = int(s.at(moved, applied["committedTick"], ship).header["tickIntervalMs"])
            duration = math.lcm(1000, step_ms)
            baseline.cmd("GotoDirection", a, 0, 1, 0)
            baseline.tick(duration // 1000)
            final = state(
                watch.through(int(applied["committedTick"]) + duration // step_ms - 1), ship
            )
            near(vec(final), baseline.balls()[str(a)]["position"])
            near(vec(final, "velocityMps"), baseline.balls()[str(a)]["velocity"])


CASES = {name: f for name, f in globals().items() if name.startswith("test_")}
