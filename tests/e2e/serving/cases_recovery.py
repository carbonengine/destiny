from concurrent.futures import ThreadPoolExecutor

from .client import HTTP, RpcError, endpoint, expect, parallel, receipt_order, refkey, suite, vector
from .cases_receipts import admitted


TRANSIENT = {"UNAVAILABLE", "DEADLINE_EXCEEDED", "CANCELLED", "FAILED_PRECONDITION", "ABORTED"}


def newer(old, new):
    a, b = old["authority"], new["authority"]
    assert b["matchId"] == a["matchId"] and b["solarSystemId"] == a["solarSystemId"]
    assert int(b["epoch"]) > int(a["epoch"])
    return new


def changed(s, old, key="public"):
    return newer(old, s.replacement(old, key))


def owner_fault(s, p, phase, fault="terminate", **options):
    return s.fixture("arm_owner_fault", authority=p["authority"], phase=phase, fault=fault, **options)


def uncertain(op, *args, **kwargs):
    try:
        return op(*args, **kwargs)
    except RpcError as e:
        assert e.code in TRANSIENT, e
    except (ConnectionError, OSError):
        pass


def lost(s, method, body, p):
    proxy = s.fixture(
        "one_shot_proxy",
        method=method,
        fault="drop_reply",
        binding=HTTP,
        upstream=s.profile["matchmaker"][HTTP],
    )
    assert uncertain(s.call, p, method, body, uri=proxy["uri"], binding=HTTP) is None
    return proxy


def same_state(a, b):
    assert a["ball"] == b["ball"] and a["mode"] == b["mode"]
    for k in ("positionM", "velocityMps", "orientation", "angularVelocityRadS"):
        assert a.get(k) == b.get(k), (k, a.get(k), b.get(k))


def test_relocating_a_live_match_preserves_all_affinity_bindings_and_returns_a_higher_epoch_for_the_same_match(
    s,
):
    p = s.place("public", "fleet", "escort")
    ship = s.spawn(p, 1, "fleet")["ball"]
    new = newer(p, s.move(p))
    for key in ("public", "fleet", "escort"):
        assert s.resolve(key) == new
    assert refkey(ship) in s.snapshot(new).records


def test_concurrent_relocations_from_the_same_epoch_activate_one_replacement_and_fence_the_losing_request(s):
    p = s.place("public")
    results = parallel(lambda: s.move(p), lambda: s.move(p), errors=True)
    wins = [r for r in results if not isinstance(r, RpcError)]
    losses = [r for r in results if isinstance(r, RpcError)]
    assert len(wins) == len(losses) == 1 and losses[0].code in {"FAILED_PRECONDITION", "ABORTED"}
    assert newer(p, wins[0]) == s.resolve("public")
    expect("FAILED_PRECONDITION", s.apply, wins[0], s.spawn_request(p))


def test_losing_a_relocation_reply_then_resolving_any_affinity_returns_the_same_replacement_authority(s):
    p = s.place("public", "fleet")
    proxy = lost(s, "RelocateMatch", {"expectedAuthority": p["authority"]}, p)
    new = changed(s, p)
    assert new == s.resolve("fleet") == s.fixture("captured_reply", proxy=proxy["id"])["placement"]
    assert s.spawn(new)["committedBy"] == new["authority"]


def test_a_relocation_without_eligible_capacity_keeps_the_existing_authority_able_to_commit_and_serve_the_match(
    s,
):
    p = s.place("public")
    with s.settings(available_workers=0):
        expect("RESOURCE_EXHAUSTED", s.move, p)
        assert s.resolve("public") == p
        r = s.spawn(p)
        assert r["committedBy"] == p["authority"] and refkey(r["ball"]) in s.snapshot(p).records


def test_an_authority_with_the_wrong_solar_system_cannot_relocate_or_retire_another_systems_match(s):
    p = s.place("public")
    wrong = {**p, "authority": {**p["authority"], "solarSystemId": str(int(s.system) + 1)}}
    for op in (s.move, s.retire):
        expect(("FAILED_PRECONDITION", "NOT_FOUND"), op, wrong)
    assert s.resolve("public") == p and s.spawn(p)["committedBy"] == p["authority"]


def test_killing_the_tick_owner_during_admission_allows_a_retry_to_produce_one_receipt_and_one_world_effect(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    owner_fault(s, p, "during_admission", command_id=req["commandId"])
    initial = uncertain(s.apply, p, req)
    new = changed(s, p)
    r = s.apply(new, {**req, "authority": new["authority"]})
    assert initial is None or initial == r
    assert s.apply(new, {**req, "authority": new["authority"]}) == r and set(s.snapshot(new).records) == {
        refkey(r["ball"])
    }


def test_losing_the_owner_during_a_tick_produces_either_the_whole_tick_or_its_predecessor_and_never_a_partial_tick(
    s,
):
    p = s.place("public")
    reqs = [s.spawn_request(p, i) for i in (21, 22)]
    owner_fault(s, p, "during_tick", command_id=reqs[0]["commandId"])
    uncertain(s.batch, p, reqs)
    new = changed(s, p)
    expected = {(21, 1), (22, 1)}
    before = set(s.snapshot(new).records)
    assert before in (set(), expected), before
    receipts = [s.apply(new, {**r, "authority": new["authority"]}) for r in reqs]
    if before:
        assert all(r["committedBy"] == p["authority"] for r in receipts)
        a, b = map(receipt_order, receipts)
        assert b == (a[0], a[1] + 1)
    assert set(s.snapshot(new).records) == expected


def test_losing_the_owner_after_a_tick_commits_preserves_its_receipt_and_observation_under_the_replacement(s):
    p = s.place("public")
    req = s.spawn_request(p, 44, isFree=False, positionM={"x": 913.125})
    r = s.apply(p, req)
    previous = s.snapshot(p).records[refkey(r["ball"])]
    owner_fault(s, p, "now")
    new = changed(s, p)
    assert s.apply(new, {**req, "authority": new["authority"]}) == r
    assert s.snapshot(new).records[refkey(r["ball"])] == previous


def test_an_isolated_former_owner_cannot_publish_new_commits_after_a_replacement_has_acknowledged_a_command(
    s,
):
    old = s.place("public")
    lease = owner_fault(s, old, "now", fault="partition_owner")
    try:
        new = changed(s, old)
        r = s.spawn(new, 5)
        assert uncertain(s.spawn, old, 77) is None
        assert r["committedBy"] == new["authority"]
    finally:
        s.fixture("release_fault", lease=lease)
    assert uncertain(s.spawn, old, 77) is None
    assert set(s.snapshot(new).records) == {refkey(r["ball"])}


def test_a_delayed_reply_from_a_fenced_owner_cannot_advance_a_client_past_the_new_owners_committed_tick(s):
    p = s.place("public")
    req = s.spawn_request(p, 3)
    proxy = s.fixture(
        "one_shot_proxy",
        method="ApplyCommand",
        fault="hold_reply",
        upstream=endpoint(p, "simulation", HTTP),
        binding=HTTP,
    )
    with ThreadPoolExecutor(1) as pool:
        waiting = pool.submit(s.apply, p, req, binding=HTTP, uri=proxy["uri"])
        try:
            original = s.fixture("captured_reply", proxy=proxy["id"])
            new = newer(p, s.move(p))
            fresh = s.spawn(new, 4)
        finally:
            s.fixture("release_proxy", proxy=proxy["id"])
        delayed = waiting.result()
    assert delayed == original and delayed["committedBy"] == p["authority"]
    assert int(delayed["committedTick"]) < int(fresh["committedTick"]) <= s.snapshot(new).tick
    assert s.apply(new, {**req, "authority": new["authority"]}) == delayed


def test_an_explicit_handoff_racing_an_automatic_recovery_keeps_one_writable_epoch_and_one_chain_of_committed_ticks(
    s,
):
    p = s.place("public")
    prior = s.spawn(p, 4)
    handoff, fault = parallel(lambda: uncertain(s.move, p), lambda: owner_fault(s, p, "now"), errors=True)
    assert not isinstance(fault, RpcError)
    new = changed(s, p)
    if isinstance(handoff, dict):
        assert handoff["authority"]["matchId"] == new["authority"]["matchId"]
    r = s.spawn(new, 8)
    assert r["committedBy"] == new["authority"] and int(r["committedTick"]) > int(prior["committedTick"])
    assert uncertain(s.spawn, p, 99) is None and set(s.snapshot(new).records) == {(4, 1), (8, 1)}
    with s.watch(new, after=r["committedTick"]) as feed:
        assert feed.frame().tick + 1 == feed.frame().tick


def test_a_second_owner_loss_during_recovery_preserves_the_last_committed_tick_and_original_command_receipts(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0, isFree=False)
    r = s.apply(p, req)
    base = s.snapshot(p)
    lease = owner_fault(s, p, "replacement_replay", fault="terminate_next_owner")
    owner_fault(s, p, "now")
    s.fixture("await_fault", lease=lease)
    new = changed(s, p)
    f = s.snapshot(new)
    assert f.tick >= base.tick and f.install() == base.install()
    assert s.apply(new, {**req, "authority": new["authority"]}) == r


def test_a_route_advertised_after_recovery_accepts_the_existing_live_ball_generation_without_requiring_a_respawn(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 7)["ball"]
    owner_fault(s, p, "now")
    new = changed(s, p)
    r = s.control(new, ship, gotoDirection={"x": 1})
    assert r["ball"] == ship and r["committedBy"] == new["authority"]
    assert s.snapshot(new).records[refkey(ship)]["state"]["mode"] == "BALL_MODE_GOTO"


def test_retrying_a_pre_handoff_command_with_the_new_authority_returns_the_original_committing_epoch_tick_and_index(
    s,
):
    old = s.place("public")
    req = s.spawn_request(old, 0)
    r = s.apply(old, req)
    new = newer(old, s.move(old))
    replay = s.apply(new, {**req, "authority": new["authority"]})
    assert r == replay and replay["committedBy"] == old["authority"]
    assert set(s.snapshot(new).records) == {refkey(r["ball"])}


def test_terminal_rejections_remain_identical_after_handoff_even_when_their_target_now_exists(s):
    p = s.place("public")
    ref = {"ballId": "123", "generation": "1"}
    req = s.request(p, "control", {"subject": ref, "remove": {}})
    first = expect("NOT_FOUND", s.apply, p, req)
    assert s.spawn(p, 123)["ball"] == ref
    new = newer(p, s.move(p))
    second = expect("NOT_FOUND", s.apply, new, {**req, "authority": new["authority"]})
    assert first.message == second.message and refkey(ref) in s.snapshot(new).records


def test_private_ball_references_and_automatic_id_allocation_survive_handoff_without_collisions_or_reuse_of_live_ids(
    s,
):
    p = s.place("public")
    old = [s.spawn(p, i)["ball"] for i in (-1, 0)]
    new = newer(p, s.move(p))
    for ship in old:
        assert s.control(new, ship, stop={})["ball"] == ship
    after = [s.spawn(new, i)["ball"] for i in (-1, 0)]
    assert len({refkey(ref)[0] for ref in old + after}) == 4
    assert set(s.snapshot(new).records) == {refkey(old[1]), refkey(after[1])}


def test_recovery_of_a_removed_and_respawned_item_preserves_its_generation_and_rejects_the_old_reference(s):
    p = s.place("public")
    old = s.spawn(p)["ball"]
    s.control(p, old, remove={})
    live = s.spawn(p)["ball"]
    owner_fault(s, p, "now")
    new = changed(s, p)
    expect("NOT_FOUND", s.control, new, old, remove={})
    assert old != live and s.control(new, live, stop={})["ball"] == live
    assert set(s.snapshot(new).records) == {refkey(live)}


def trajectory(s, mode):
    matches = []
    for key in ("relocating-" + mode, "twin-" + mode):
        p = s.place(key)
        ship = s.spawn(p, 1, key, speedFraction=1)["ball"]
        if mode == "follow":
            target = s.spawn(p, 2, key, positionM={"x": 200000}, isFree=False)["ball"]
            command = {"follow": {"target": target}}
        else:
            command = {"warpTo": {"destinationM": {"x": 9e13}, "warpFactor": 2}}
        before = s.snapshot(p).records[refkey(ship)]["state"]
        r = s.control(p, ship, **command)
        matches.append((p, ship, int(r["committedTick"]), before))
    old, ship, started, _ = matches[0]
    twin, _, twin_started, world = matches[1]
    assert s.snapshot(old).records[refkey(ship)]["state"]["mode"] == "BALL_MODE_" + mode.upper()
    new = newer(old, s.move(old))
    with s.watch(new) as recovered, s.watch(twin, after=twin_started - 1) as witness:
        a = recovered.frame()
        observed = a.records[refkey(ship)]["state"]
        for _ in range(3):
            desired = twin_started + recovered.last - started
            while witness.last < desired:
                state = witness.frame().records.get(refkey(ship))
                if state:
                    world = state["state"]
            same_state(observed, world)
            delta = recovered.frame().records.get(refkey(ship))
            if delta:
                observed = delta["state"]


def test_relocating_mid_warp_or_during_a_follow_preserves_subsequent_trajectories_against_an_uninterrupted_twin_match(
    s,
):
    for mode in ("warp", "follow"):
        trajectory(s, mode)


def test_relocating_between_contact_and_separation_preserves_the_next_collision_response_and_emits_it_once(s):
    starts = []
    for key in ("contact", "twin"):
        p = s.place(key)
        requests = [
            s.spawn_request(
                p,
                i,
                key,
                radiusM=50,
                isMassive=True,
                massKg=1e8,
                velocityMps={"x": sign * 75},
                positionM={"x": -sign * 500},
            )
            for i, sign in ((1, 1), (2, -1))
        ]
        handles = s.batch(p, requests)
        starts.append((p, int(handles[0]["committedTick"])))
    (old, start), (twin, twin_start) = starts
    # Pause the handoff at first contact in the real park; both witnesses still use public committed frames.
    gate = s.fixture("hold_contact", authority=old["authority"], ball_ids=["1", "2"])
    try:
        new = newer(old, s.move(old))
    finally:
        s.fixture("release_contact", gate=gate)
    with s.watch(new) as recovered, s.watch(twin, after=twin_start - 1) as witness:
        f = recovered.frame()
        actual = f.install()
        twin_world = {}
        separating = []
        pre_contact = None
        while witness.last < twin_start + f.tick - start:
            twin_world = witness.frame().install(twin_world)
            if pre_contact is None and len(twin_world) == 2:
                pre_contact = (
                    vector(twin_world[(1, 1)]["state"]["velocityMps"])[0]
                    <= vector(twin_world[(2, 1)]["state"]["velocityMps"])[0]
                )
        assert pre_contact is False
        separating.append(pre_contact)
        for _ in range(int(s.profile.get("contact_ticks", 12))):
            for key in ((1, 1), (2, 1)):
                same_state(actual[key]["state"], twin_world[key]["state"])
            separating.append(
                vector(actual[(1, 1)]["state"]["velocityMps"])[0]
                <= vector(actual[(2, 1)]["state"]["velocityMps"])[0]
            )
            actual, twin_world = recovered.frame().install(actual), witness.frame().install(twin_world)
        assert sum(not a and b for a, b in zip(separating, separating[1:])) == 1


def test_relocating_a_cloaked_target_preserves_both_its_filtered_visibility_and_its_trusted_observation(s):
    p = s.place("public")
    ego, hidden = [s.spawn(p, i, isGlobal=True, isFree=False)["ball"] for i in (1, 2)]
    s.control(p, hidden, cloak={"mode": "CLOAK_MODE_GM"})
    before = s.snapshot(p).records[refkey(hidden)]
    assert before["isCloaked"] and refkey(hidden) not in s.snapshot(p, ego).records
    new = newer(p, s.move(p))
    assert s.snapshot(new).records[refkey(hidden)] == before
    assert refkey(hidden) not in s.snapshot(new, ego).records


def test_moving_a_match_to_an_owner_with_a_different_default_tick_duration_preserves_the_original_interval_and_motion(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 1, velocityMps={"x": 17}, massKg=1e15)["ball"]
    before = s.snapshot(p)
    dt = int(before.header["tickIntervalMs"])
    with s.settings(replacement_tick_interval_ms=dt + 171):
        new = newer(p, s.move(p))
        with s.watch(new) as feed:
            a, b = feed.frame(), feed.frame()
            assert a.header["tickIntervalMs"] == b.header["tickIntervalMs"] == dt
            states = [f.records[refkey(ship)]["state"] for f in (a, b)]
            distance = vector(states[1]["positionM"])[0] - vector(states[0]["positionM"])[0]
            assert abs(distance - 17 * dt / 1000) <= max(0.0001, dt / 1000 * 0.01)


def test_a_divergent_recovery_never_serves_the_incorrect_state_as_a_successful_snapshot_or_command_receipt(s):
    p = s.place("public")
    ship = s.spawn(p, 1, isFree=False, positionM={"x": 814.875})["ball"]
    lease = owner_fault(s, p, "replacement_replay", fault="alter_replay_position", delta_m={"x": 560})
    try:
        owner_fault(s, p, "now")
        observed = s.fixture("await_fault", lease=lease)
        candidate = observed["candidate_placement"]
        expect(("UNAVAILABLE", "FAILED_PRECONDITION"), s.snapshot, candidate)
        expect(("UNAVAILABLE", "FAILED_PRECONDITION"), s.control, candidate, ship, remove={})
    finally:
        s.fixture("release_fault", lease=lease)
    new = changed(s, p)
    assert vector(s.snapshot(new).records[refkey(ship)]["state"]["positionM"]) == (814.875, 0, 0)


def test_a_retirement_with_only_private_balls_remaining_is_rejected_and_the_match_remains_resolvable(s):
    p = s.place("public")
    hidden = s.spawn(p, -1)["ball"]
    assert not s.snapshot(p).records
    expect("FAILED_PRECONDITION", s.retire, p)
    assert s.resolve("public") == p and s.control(p, hidden, remove={})["ball"] == hidden
    s.retire(p)


def test_retirement_losing_to_command_admission_is_rejected_until_admitted_work_finishes_and_the_match_is_empty(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 13)
    with admitted(s, p, req) as future:
        expect("FAILED_PRECONDITION", s.retire, p)
    r = future.result()
    expect("FAILED_PRECONDITION", s.retire, p)
    s.control(p, r["ball"], remove={})
    s.retire(p)
    expect("NOT_FOUND", s.resolve, "public")


def test_retirement_winning_a_race_with_spawn_fences_the_old_route_and_requires_fresh_placement(s):
    p = s.place("public")
    proxy = s.fixture(
        "one_shot_proxy",
        method="ApplyCommand",
        fault="hold_request",
        upstream=endpoint(p, "simulation", HTTP),
        binding=HTTP,
    )
    with ThreadPoolExecutor(1) as pool:
        req = s.spawn_request(p, 14)
        pending = pool.submit(uncertain, s.apply, p, req, binding=HTTP, uri=proxy["uri"])
        try:
            s.fixture("await_request", proxy=proxy["id"])
            s.retire(p)
        finally:
            s.fixture("release_proxy", proxy=proxy["id"])
        assert pending.result() is None
    expect("NOT_FOUND", s.resolve, "public")
    new = s.place("public")
    assert (
        new["authority"]["matchId"] != p["authority"]["matchId"]
        and s.spawn(new, 14)["ball"]["ballId"] == "14"
    )


def test_retiring_a_drained_match_releases_every_affinity_and_ends_both_preexisting_feeds(s):
    p = s.place("public", "fleet")
    ego = s.spawn(p)["ball"]
    with s.watch(p) as trusted, s.watch(p, ego) as view:
        trusted.frame()
        view.frame()
        removed = s.control(p, ego, remove={})
        s.retire(p)
        expect(
            ("FAILED_PRECONDITION", "NOT_FOUND", "UNAVAILABLE"),
            trusted.through,
            int(removed["committedTick"]) + 100,
        )
        expect(
            ("FAILED_PRECONDITION", "NOT_FOUND", "UNAVAILABLE"),
            view.through,
            int(removed["committedTick"]) + 100,
        )
    for k in ("public", "fleet"):
        expect("NOT_FOUND", s.resolve, k)


def test_retrying_retirement_after_a_lost_reply_succeeds_without_disturbing_a_new_match_bound_to_the_same_keys(
    s,
):
    old = s.place("public", "fleet")
    lost(s, "RetireMatch", {"authority": old["authority"]}, old)
    expect("NOT_FOUND", s.resolve, "fleet")
    new = s.place("public", "fleet")
    assert new["authority"]["matchId"] != old["authority"]["matchId"]
    assert s.retire(old) == {} and s.resolve("public") == s.resolve("fleet") == new
    assert s.spawn(new, 7)["committedBy"] == new["authority"]


def test_a_stale_retirement_racing_relocation_cannot_release_the_new_owners_affinities(s):
    p = s.place("public", "fleet")
    ship = s.spawn(p)["ball"]
    result, denied = parallel(lambda: s.move(p), lambda: s.retire(p), errors=True)
    assert isinstance(denied, RpcError) and denied.code == "FAILED_PRECONDITION"
    new = newer(p, result)
    expect("FAILED_PRECONDITION", s.retire, p)
    assert s.resolve("public") == s.resolve("fleet") == new and refkey(ship) in s.snapshot(new).records


def test_retiring_one_of_two_matches_in_the_same_system_preserves_routes_commands_and_views_for_the_surviving_match(
    s,
):
    a, b = s.place("a"), s.place("b")
    ship = s.spawn(b, 1, "b")["ball"]
    with s.watch(b, ship) as watch:
        watch.frame()
        s.retire(a)
        expect("NOT_FOUND", s.resolve, "a")
        assert s.resolve("b") == b
        r = s.control(b, ship, gotoDirection={"x": 1})
        assert watch.through(r["committedTick"]).records[refkey(ship)]["mode"] == "BALL_MODE_GOTO"


CASES = suite(list(globals().values()))
