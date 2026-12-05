import base64
import math
import time

from runtime import RemoteError, Unavailable

from .support import check_seal, cli, digest, require_success


SHIP = "9007199254740993"
OTHER = "9007199254740995"


def call(ctx, operation, park="one", **args):
    return ctx.call("live_capture", operation, park=park, **args)


def open_park(ctx, park="one"):
    assert call(ctx, "open", park, system="42") == {"tick": "0", "balls": {}}


def attach(ctx, park="one", output=None):
    call(ctx, "attach", park, output=output or park, revision="e2e-monolith")


def command(ctx, method, *args, park="one"):
    return call(ctx, "command", park, method=method, args=list(args))


def spawn(ctx, item=SHIP, *, park="one", x=0, vx=0, massive=False):
    return command(ctx, "AddBall", item, 13000000, 5, 100, True, False, massive, True,
                   False, x, 0, 0, vx, 0, 0, 0.9, 0.8, park=park)


def moving(ctx, park="one"):
    assert spawn(ctx, park=park) == SHIP
    command(ctx, "go_to_direction", SHIP, 1, 0, 0, park=park)


def ticks(ctx, count, park="one"):
    initial = int(call(ctx, "snapshot", park)["tick"])
    results = [call(ctx, "tick", park) for _ in range(count)]
    assert [int(r["tick"]) for r in results] == list(range(initial + 1, initial + 1 + count))
    return results


def fetch(ctx, output="one", channel="live_capture"):
    raw = ctx.call(channel, "artifact", output=output)
    return None if raw is None else base64.b64decode(raw, validate=True)


def seal(ctx, park="one", output=None):
    call(ctx, "seal", park)
    raw = fetch(ctx, output or park)
    assert raw is not None, "capture was unavailable after seal"
    verify(ctx, raw)
    return check_seal(raw, "live")


def verify(ctx, raw):
    path = ctx.tmp / "fetched-live.ndjson"
    path.write_bytes(raw)
    assert require_success(cli(ctx, "inspect", path))["capture_sha256"] == digest(raw)


def rejected(ctx, park="one", output=None):
    try:
        call(ctx, "seal", park)
    except RemoteError as error:
        assert error.code == "CAPTURE_REJECTED" and error.message
    else:
        raise AssertionError("an invalid live session sealed")
    assert fetch(ctx, output or park) is None


def operations(step):
    return ["spawn" if "spawn" in c else next(k for k in c["control"] if k != "subject")
            for c in step["request"]["commands"]]


def match_observation(frame, sample, *, offset=0):
    observed = frame["response"]
    assert int(observed["tick"]) + offset == int(sample["tick"])
    assert int(observed["live_ball_count"]) == len(sample["balls"])
    replicated = {key for key in sample["balls"] if int(key) >= -(2**30)}
    assert len(observed["records"]) == len(replicated)
    assert {r["state"]["ball"]["ballId"] for r in observed["records"]} == replicated
    for record in observed["records"]:
        state = record["state"]
        native = sample["balls"][state["ball"]["ballId"]]
        assert state["mode"] == native["mode"]
        assert record.get("bubbleId") == native.get("bubbleId") and state.get("radiusM", 0) == native["radiusM"]
        assert all(record.get(key, False) == native[key] for key in ("isCloaked", "isGlobal"))
        for field in ("velocityMps", "positionM"):
            for axis in "xyz":
                assert math.isclose(state[field].get(axis, 0), native[field][axis],
                                    rel_tol=1e-15, abs_tol=1e-6), (observed["tick"], field, axis)


def begin(ctx):
    open_park(ctx)
    attach(ctx)
    moving(ctx)


def test_attaching_capture_to_a_new_empty_one_second_park_preserves_command_return_values_exceptions_and_authoritative_trajectories(ctx):
    for p in ("bare", "one"):
        open_park(ctx, p)
    attach(ctx)
    trajectories = []
    errors = []
    for p in ("bare", "one"):
        results = [spawn(ctx, park=p), command(ctx, "cloak_ball", OTHER, "gm", 0, park=p),
                   command(ctx, "go_to_direction", SHIP, 1, 0, 0, park=p)]
        try:
            command(ctx, "remove_ball", OTHER, park=p)
        except RemoteError as error:
            errors.append((error.code, error.message))
        samples = ticks(ctx, 4, p)
        trajectories.append((results, [s["balls"] for s in samples]))
    assert len(errors) == 2 and errors[0] == errors[1]
    assert trajectories[0] == trajectories[1] and trajectories[0][0][0] == SHIP
    assert samples[0]["balls"][SHIP]["positionM"] != samples[-1]["balls"][SHIP]["positionM"]
    frames = seal(ctx)
    for frame, snapshot in zip(frames[1:], samples, strict=True):
        match_observation(frame, snapshot)


def test_capture_after_the_legacy_scheduler_primes_records_reset_as_tick_zero_and_the_first_gameplay_tick_as_one(ctx):
    open_park(ctx)
    assert ticks(ctx, 1)[0]["balls"] == {}
    attach(ctx)
    moving(ctx)
    samples = ticks(ctx, 3)
    frames = seal(ctx)
    assert frames[0]["response"] == {"outcomes": [], "tick": "0", "records": [], "live_ball_count": "0"}
    assert frames[0]["request"]["tick_interval_ms"] == 1000 and operations(frames[1]) == ["spawn", "gotoDirection"]
    for frame, sample in zip(frames[1:], samples, strict=True):
        match_observation(frame, sample, offset=1)


def test_attaching_v1_capture_to_a_populated_park_or_one_with_nondefault_physics_cannot_publish_a_valid_live_trace(ctx):
    for p in ("populated", "physics"):
        open_park(ctx, p)
        if p == "populated":
            spawn(ctx, OTHER, park=p)
        else:
            assert call(ctx, "physics", p, useNewOrbit=True)["useNewOrbit"] is True
        try:
            attach(ctx, p)
        except RemoteError as error:
            assert error.code == "CAPTURE_REJECTED"
        else:
            moving(ctx, p)
            ticks(ctx, 3, p)
            rejected(ctx, p)
        assert fetch(ctx, p) is None


def test_a_recorded_tick_preserves_the_actual_order_of_two_controls_with_different_effects_when_reversed(ctx):
    results = []
    pair = [("stop", []), ("go_to_direction", [0, 1, 0])]
    for p, controls in (("normal", pair), ("reversed", list(reversed(pair)))):
        open_park(ctx, p)
        attach(ctx, p)
        moving(ctx, p)
        ticks(ctx, 1, p)
        for method, args in controls:
            command(ctx, method, SHIP, *args, park=p)
        sample = ticks(ctx, 2, p)[0]
        frames = seal(ctx, p)
        assert operations(frames[2]) == ["stop" if op == "stop" else "gotoDirection" for op, _ in controls]
        match_observation(frames[2], sample)
        results.append(sample["balls"][SHIP]["mode"])
    assert results == ["BALL_MODE_GOTO", "BALL_MODE_STOP"]


def test_capture_records_immediate_removal_between_ticks_before_the_next_queued_control_for_the_removed_ship(ctx):
    begin(ctx)
    ticks(ctx, 3)
    command(ctx, "stop", SHIP)
    command(ctx, "remove_ball", SHIP)
    assert SHIP not in call(ctx, "snapshot")["balls"]
    sample = ticks(ctx, 1)[0]
    frame = seal(ctx)[4]
    assert operations(frame) == ["remove", "stop"]
    assert frame["response"]["outcomes"][0]["ball"]["ballId"] == SHIP
    outcome = frame["response"]["outcomes"][1]
    assert outcome.get("code") == "NOT_FOUND", f"queued control of retired ship returned {outcome}"
    match_observation(frame, sample)


def test_cloaking_and_uncloaking_through_the_gameplay_interface_appear_in_the_capture_on_their_authoritative_ticks(ctx):
    begin(ctx)
    ticks(ctx, 1)
    assert command(ctx, "cloak_ball", SHIP, "gm", 0) is True
    cloaked = ticks(ctx, 1)[0]
    command(ctx, "uncloak_ball", SHIP)
    visible = ticks(ctx, 1)[0]
    frames = seal(ctx)
    for i, method, flag, sample in ((2, "cloak", True, cloaked), (3, "uncloak", False, visible)):
        assert operations(frames[i]) == [method]
        assert sample["balls"][SHIP]["isCloaked"] is flag
        match_observation(frames[i], sample)


def test_a_tick_with_no_command_still_records_the_result_of_applied_inertia_and_contact(ctx):
    for p in ("contact", "free"):
        open_park(ctx, p)
        if p == "contact":
            attach(ctx, p)
        for item, x, vx in ((SHIP, -20, 15), (OTHER, 20, -15)):
            spawn(ctx, item, park=p, x=x, vx=vx, massive=p == "contact")
            command(ctx, "go_to_direction", item, 1 if vx > 0 else -1, 0, 0, park=p)
    contact = ticks(ctx, 4, "contact")
    free = ticks(ctx, 4, "free")
    frames = seal(ctx, "contact")
    assert contact[1]["balls"][SHIP]["positionM"] != contact[0]["balls"][SHIP]["positionM"]
    assert contact[1]["balls"][SHIP]["velocityMps"] != free[1]["balls"][SHIP]["velocityMps"]
    assert frames[2]["request"]["commands"] == [] and frames[2]["response"]["outcomes"] == []
    match_observation(frames[2], contact[1])


def test_successful_private_spawns_change_the_recorded_total_count_without_disclosing_a_private_replication_record(ctx):
    begin(ctx)
    ticks(ctx, 1)
    private = spawn(ctx, "-1", x=197)
    assert int(private) < -1
    sample = ticks(ctx, 2)[0]
    frame = seal(ctx)[2]
    assert frame["response"]["outcomes"] == [{"ball": {"ballId": private, "generation": "1"}}]
    assert frame["response"]["live_ball_count"] == "2" and private in sample["balls"]
    assert [r["state"]["ball"]["ballId"] for r in frame["response"]["records"]] == [SHIP]
    match_observation(frame, sample)


def test_capture_of_remove_and_respawn_under_one_id_preserves_the_distinct_generations_and_stale_target_outcome(ctx):
    begin(ctx)
    assert spawn(ctx, OTHER, x=200) == OTHER
    ticks(ctx, 2)
    command(ctx, "remove_ball", OTHER)
    command(ctx, "follow_ball", SHIP, OTHER, 20)
    ticks(ctx, 1)
    assert spawn(ctx, OTHER, x=500) == OTHER
    ticks(ctx, 1)
    frames = seal(ctx)
    first = {"ballId": OTHER, "generation": "1"}
    second = {"ballId": OTHER, "generation": "2"}
    spawned = [outcome for request, outcome in zip(frames[1]["request"]["commands"],
                                                    frames[1]["response"]["outcomes"], strict=True)
               if request.get("spawn", {}).get("objectId") == OTHER]
    assert spawned == [{"ball": first}]
    assert operations(frames[3]) == ["remove", "follow"]
    assert frames[3]["request"]["commands"][1]["control"]["follow"]["target"] == first
    outcome = frames[3]["response"]["outcomes"][1]
    assert outcome.get("code") == "NOT_FOUND", f"control naming a retired target returned {outcome}"
    assert frames[4]["response"]["outcomes"] == [{"ball": second}]
    assert any(r["state"]["ball"] == second for r in frames[4]["response"]["records"])


def test_an_unmapped_gameplay_mutation_invalidates_the_trace_while_the_real_players_command_still_takes_effect(ctx):
    begin(ctx)
    ticks(ctx, 3)
    command(ctx, "set_ball_mass", SHIP, 4_000_000)
    assert ticks(ctx, 1)[0]["balls"][SHIP]["massKg"] == 4_000_000
    rejected(ctx)


def test_an_unobserved_position_change_between_ticks_prevents_the_trace_from_being_sealed_as_complete(ctx):
    begin(ctx)
    ticks(ctx, 3)
    command(ctx, "raw_position", SHIP, 321, 99, -234)
    assert call(ctx, "snapshot")["balls"][SHIP]["positionM"] == {"x": 321, "y": 99, "z": -234}
    ticks(ctx, 1)
    rejected(ctx)


def test_a_missing_post_tick_followed_by_another_pre_tick_prevents_publication_of_a_live_capture(ctx):
    begin(ctx)
    ticks(ctx, 3)
    call(ctx, "pre")
    call(ctx, "evolve")
    call(ctx, "pre")
    call(ctx, "evolve")
    call(ctx, "post")
    assert call(ctx, "snapshot")["tick"] == "5"
    rejected(ctx)


def test_detaching_an_observer_mid_tick_cannot_publish_the_partial_tick_as_a_sealed_capture(ctx):
    begin(ctx)
    ticks(ctx, 3)
    call(ctx, "pre")
    call(ctx, "detach")
    call(ctx, "evolve")
    call(ctx, "post")
    assert call(ctx, "snapshot")["tick"] == "4"
    rejected(ctx)


def test_sealing_after_ingress_quiesces_includes_the_last_completed_tick_and_excludes_all_later_gameplay(ctx):
    begin(ctx)
    ticks(ctx, 3)
    command(ctx, "go_to_direction", SHIP, 0, 1, 0)
    last = ticks(ctx, 1)[0]
    frames = seal(ctx)
    original = fetch(ctx)
    command(ctx, "remove_ball", SHIP)
    assert not ticks(ctx, 1)[0]["balls"] and fetch(ctx) == original
    assert len(frames) == 5 and operations(frames[-1]) == ["gotoDirection"]
    match_observation(frames[-1], last)


def test_reusing_a_capture_output_name_never_overwrites_an_earlier_sealed_recording(ctx):
    begin(ctx)
    ticks(ctx, 3)
    seal(ctx)
    original = fetch(ctx)
    open_park(ctx, "two")
    try:
        attach(ctx, "two", "one")
        moving(ctx, "two")
        ticks(ctx, 4, "two")
        call(ctx, "seal", "two")
    except RemoteError as error:
        assert error.code == "CAPTURE_REJECTED"
    else:
        raise AssertionError("second capture claimed the first destination")
    assert fetch(ctx) == original


def lab(ctx, op, **args):
    try:
        return ctx.call("capture_lab", op, **args)
    except RemoteError as error:
        if error.code == "INSTRUMENT_UNAVAILABLE":
            raise Unavailable(error.message) from error
        raise


def wait_io(ctx, output, phase):
    deadline = time.monotonic() + 8
    while time.monotonic() < deadline:
        events = lab(ctx, "events", output=output)
        if any(e["operation"] == phase for e in events):
            return events
        time.sleep(0.02)
    raise AssertionError(f"writer never reached {phase} for {output}")


def arm(ctx, output, operation, action):
    lab(ctx, "mount")
    lab(ctx, "arm", output=output, operation=operation, action=action)


def test_a_stalled_capture_destination_never_holds_the_authoritative_tick_past_its_published_latency_objective(ctx):
    deadline_ms = ctx.config.get("live_tick_deadline_ms")
    if deadline_ms is None:
        raise Unavailable("Supply the published live_tick_deadline_ms for this target")
    assert deadline_ms > 0
    arm(ctx, "one", "create", "block")
    try:
        begin(ctx)
        wait_io(ctx, "one", "create")
        samples = ticks(ctx, 6)
        assert all(0 < s["elapsed_ns"] <= deadline_ms * 1_000_000 for s in samples)
        assert samples[0]["balls"] != samples[-1]["balls"]
    finally:
        lab(ctx, "release", output="one")
    assert len(seal(ctx)) == 7


def test_when_the_capture_writer_falls_behind_the_trace_is_rejected_and_player_commands_continue_to_complete(ctx):
    count = int(ctx.config.get("live_writer_buffer_ticks", 64)) + 8
    arm(ctx, "one", "create", "block")
    try:
        begin(ctx)
        wait_io(ctx, "one", "create")
        ticks(ctx, count)
        command(ctx, "stop", SHIP)
        assert ticks(ctx, 1)[0]["balls"][SHIP]["mode"] == "BALL_MODE_STOP"
    finally:
        lab(ctx, "release", output="one")
    rejected(ctx)


def test_a_full_capture_volume_leaves_no_approved_trace_and_no_missing_tick_in_the_live_game(ctx):
    arm(ctx, "one", "write", "ENOSPC")
    begin(ctx)
    ticks(ctx, 6)
    command(ctx, "stop", SHIP)
    assert ticks(ctx, 1)[0]["balls"][SHIP]["mode"] == "BALL_MODE_STOP"
    rejected(ctx)
    assert any(e["action"] == "ENOSPC" for e in wait_io(ctx, "one", "write"))


def test_a_capture_writer_failure_on_one_match_does_not_stop_a_simultaneous_capture_on_another_match(ctx):
    arm(ctx, "one", "write", "EIO")
    for p in ("one", "two"):
        open_park(ctx, p)
        attach(ctx, p)
        moving(ctx, p)
    for i in range(1, 5):
        for p in ("one", "two"):
            assert call(ctx, "tick", p)["tick"] == str(i)
    rejected(ctx)
    assert any(e["action"] == "EIO" for e in wait_io(ctx, "one", "write"))
    assert len(seal(ctx, "two")) == 5


def test_disconnecting_the_shadow_candidate_during_live_play_changes_neither_the_live_match_nor_its_command_receipts(ctx):
    # The controller operates the candidate's actual process or network route and probes it separately.
    before = lab(ctx, "candidate_probe")
    assert before["reachable"] is True
    for p in ("one", "two"):
        open_park(ctx, p)
        attach(ctx, p)
        moving(ctx, p)
    def play(p):
        snapshots = ticks(ctx, 2, p)
        command(ctx, "go_to_direction", SHIP, 0, 1, 0, park=p)
        snapshots += ticks(ctx, 2, p)
        return [s["balls"] for s in snapshots], seal(ctx, p)
    healthy, baseline = play("one")
    lab(ctx, "candidate_disconnect")
    try:
        assert lab(ctx, "candidate_probe")["reachable"] is False
        live, actual = play("two")
    finally:
        lab(ctx, "candidate_reconnect")
    assert live == healthy and actual == baseline


def test_a_capture_interrupted_during_seal_is_either_complete_and_verifiable_or_unavailable_for_promotion(ctx):
    arm(ctx, "one", "fsync", "block")
    try:
        begin(ctx)
        samples = ticks(ctx, 4)
        call(ctx, "begin_seal")
        wait_io(ctx, "one", "fsync")
        lab(ctx, "stop_capture_host")
    finally:
        lab(ctx, "release", output="one")
    raw = fetch(ctx, "one", "capture_lab")
    if raw is not None:
        verify(ctx, raw)
        steps = check_seal(raw, "live")
        assert len(steps) == len(samples) + 1
        for frame, sample in zip(steps[1:], samples, strict=True):
            match_observation(frame, sample)


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
