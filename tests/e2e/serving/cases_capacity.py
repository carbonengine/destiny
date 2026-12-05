import math
import time
from concurrent.futures import Future, ThreadPoolExecutor
from contextlib import ExitStack, contextmanager

from runtime import Unavailable
from .client import GRPC, OMIT, RpcError, endpoint, expect, parallel, receipt_order, refkey, suite, vector
from .transport import PACKAGE, SERVICES, grpc_channel, protobuf
from .workload import concurrent, objective, timed


def players(s):
    count = objective(s, "peak_players", integer=True)
    matches = objective(s, "peak_matches", integer=True)
    workers = objective(s, "load_workers", integer=True)
    assert 1 <= matches <= count
    places = [s.place(f"players-{i}") for i in range(matches)]
    data = [(places[i % matches], f"players-{i % matches}", i + 1) for i in range(count)]
    births = concurrent(
        [
            lambda p=p, k=k, i=i: s.spawn(p, i, k, positionM={"x": i * 1e8}, speedFraction=1)
            for p, k, i in data
        ],
        workers,
    )
    return places, [(p, r["ball"]) for (p, _, _), r in zip(data, births)]


def ticket(s, p, ball, i):
    action = {"gotoDirection": {"x": 1}} if i % 2 else {"stop": {}}
    return s.request(p, "control", {"subject": ball, **action})


def ticking(s, p, count):
    with s.watch(p) as feed:
        base = feed.frame()
        start = time.monotonic()
        for _ in range(count):
            last = feed.frame()
        elapsed = (time.monotonic() - start) * 1000
    assert last.tick == base.tick + count
    nominal = int(base.header["tickIntervalMs"]) * count
    return elapsed - nominal


def cycle(s, group, iteration):
    requests = [(p, ticket(s, p, ref, iteration)) for p, ref in group]
    jobs = [lambda p=p, r=r: timed(s.apply, p, r) for p, r in requests]
    results = concurrent(jobs, objective(s, "load_workers", integer=True))
    for (p, req), (r, millis) in zip(requests, results):
        assert req["commandId"] == r["commandId"] and req["control"]["subject"] == r["ball"]
    return requests, results


@contextmanager
def filled(s, p):
    capacity = objective(s, "queue_limit", integer=True)
    requests = [s.spawn_request(p, i + 100) for i in range(capacity)]
    root = s.profile.get("proto_root")
    metadata = tuple(s.identity("gameplay").items())
    response = type(protobuf("ApplyCommandResponse", {}, root))
    from google.protobuf.json_format import MessageToDict

    channel = grpc_channel(endpoint(p, "simulation", GRPC), s.profile.get("ca_file"))
    import grpc

    with channel:
        rpc = channel.unary_unary(
            f"/{PACKAGE}{SERVICES['ApplyCommand']}/ApplyCommand",
            response_deserializer=lambda raw: MessageToDict(response.FromString(raw)),
        )
        packed = [protobuf("ApplyCommandRequest", req, root).SerializeToString() for req in requests]
        gate = s.external_fixture("hold_tick", authority=p["authority"])
        futures = []
        try:
            if gate is OMIT:
                with s.watch(p) as clock:
                    clock.frame()
                    clock.frame()
            # gRPC multiplexes the burst without one operating-system thread per command.
            for request, data in zip(requests, packed, strict=True):
                done = Future()
                futures.append(done)

                def finish(reply, request=request, done=done):
                    try:
                        result = s.observe_result("ApplyCommand", request, reply.result())
                    except grpc.RpcError as error:
                        done.set_exception(RpcError(error.code().name, error.details()))
                    except Exception as error:
                        done.set_exception(error)
                    else:
                        done.set_result(result)

                rpc.future(data, metadata=metadata, timeout=s.timeout).add_done_callback(finish)
            if gate is OMIT:
                workers = min(capacity, int(s.profile.get("population_workers", 32)))
                with ThreadPoolExecutor(workers) as probes:
                    list(probes.map(lambda req: s.observe_admission(p, req["commandId"]), requests))
                if any(f.done() for f in futures):
                    for future in futures:
                        future.result(s.timeout)
                    raise Unavailable(
                        "the public burst drained before all pending admissions could be observed; configure a deterministic deployment gate for this queue limit"
                    )
            else:
                for req in requests:
                    s.fixture("await_admission", gate=gate, command_id=req["commandId"])
            yield requests, futures
        finally:
            if gate is not OMIT:
                s.fixture("release_tick", gate=gate)
            # Finish eligible commands while the channel is still open, including on an assertion failure.
            for future in futures:
                future.result(s.timeout)


def test_at_the_declared_peak_player_count_each_active_match_keeps_its_published_tick_and_command_latency_objectives(
    s,
):
    matches, group = players(s)
    n = objective(s, "measurement_ticks", integer=True)
    with ThreadPoolExecutor(len(matches)) as pool:
        clocks = [pool.submit(ticking, s, p, n) for p in matches]
        _, results = cycle(s, group, 1)
        assert max(ms for _, ms in results) <= objective(s, "command_latency_ms")
        for clock in clocks:
            assert clock.result() <= n * objective(s, "tick_lag_ms")


def test_a_dense_collision_tick_at_the_supported_ball_limit_finishes_with_finite_motion_and_one_receipt_per_accepted_command(
    s,
):
    p = s.place("public")
    n = objective(s, "ball_limit", integer=True)
    assert n >= 2
    side = math.ceil(n ** (1 / 3))
    reqs = [
        s.spawn_request(
            p,
            i + 1,
            isMassive=True,
            radiusM=9,
            positionM={"x": (i % side) * 12, "y": (i // side % side) * 12, "z": (i // side**2) * 12},
            velocityMps={"x": 50 if i % 2 == 0 else -50},
        )
        for i in range(n)
    ]
    results = concurrent(
        [lambda req=req: s.apply(p, req) for req in reqs], objective(s, "load_workers", integer=True)
    )
    assert len({receipt_order(r) for r in results}) == len({r["commandId"] for r in results}) == n
    with s.watch(p) as feed:
        first = feed.frame()
        second, elapsed = timed(feed.frame)
    world = second.install(first.install())
    assert elapsed <= float(first.header["tickIntervalMs"]) + objective(s, "tick_lag_ms")
    assert set(world) == {refkey(r["ball"]) for r in results}
    for record in world.values():
        state = record["state"]
        assert all(map(math.isfinite, vector(state["positionM"]) + vector(state["velocityMps"])))
    assert [s.apply(p, req) for req in reqs] == results


def test_a_burst_above_admission_capacity_returns_a_retryable_capacity_error_without_dropping_any_acknowledged_command(
    s,
):
    p = s.place("public")
    with filled(s, p) as (requests, futures):
        rejected = s.spawn_request(p, 0)
        expect("RESOURCE_EXHAUSTED", s.apply, p, rejected)
    receipts = [f.result() for f in futures]
    assert [s.apply(p, r) for r in requests] == receipts
    extra = s.apply(p, rejected)
    assert set(s.snapshot(p).records) == {refkey(r["ball"]) for r in receipts + [extra]}


def test_when_a_hot_match_reaches_its_queue_limit_an_independent_match_keeps_serving_within_its_published_latency_objective(
    s,
):
    hot, other = s.place("public"), s.place("other")
    with filled(s, hot) as (_, futures):
        expect("RESOURCE_EXHAUSTED", s.spawn, hot, 0)
        receipt, latency = timed(s.spawn, other, 1, "other")
        assert latency <= objective(s, "command_latency_ms")
        assert s.snapshot(other).records[refkey(receipt["ball"])]["state"]["ball"] == receipt["ball"]
    assert all(f.result()["committedBy"] == hot["authority"] for f in futures)


def test_retrying_the_first_command_rejected_for_backpressure_after_the_queue_drains_commits_exactly_once(s):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    with filled(s, p) as (_, futures):
        expect("RESOURCE_EXHAUSTED", s.apply, p, req)
    acknowledged = [f.result() for f in futures]
    retried = s.apply(p, req)
    assert s.apply(p, req) == retried
    assert set(s.snapshot(p).records) == {refkey(r["ball"]) for r in acknowledged + [retried]}


def test_a_slow_or_abandoned_subscriber_does_not_delay_other_observers_or_authoritative_tick_commits(s):
    p = s.place("public")
    ego = s.spawn(p, 1, velocityMps={"x": 100})["ball"]
    with s.watch(p, ego) as stalled, s.watch(p, ego) as active:
        stalled.frame()
        begin = active.frame()
        n = objective(s, "measurement_ticks", integer=True)
        started = time.monotonic()
        last = active.through(begin.tick + n)
        tick_ms = int(begin.header["tickIntervalMs"])
        assert (time.monotonic() - started) * 1000 <= n * (tick_ms + objective(s, "tick_lag_ms"))
        assert refkey(ego) in last.records
        stalled.close()
        r, duration = timed(s.control, p, ego, gotoDirection={"z": 1})
        assert (
            duration <= objective(s, "command_latency_ms")
            and active.through(r["committedTick"]).tick > last.tick
        )


def test_repeated_connect_watch_cancel_cycles_leave_capacity_for_a_fresh_observer_to_receive_a_complete_frame(
    s,
):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    for _ in range(objective(s, "connect_cycles", integer=True)):
        with s.watch(p, ego) as feed:
            assert refkey(ego) in feed.frame().records
    f, elapsed = timed(s.snapshot, p, ego)
    assert elapsed <= objective(s, "view_latency_ms") and f.chunks[-1]["header"]["finalChunk"]


def test_repeated_spawn_remove_and_retire_cycles_release_capacity_for_the_next_match_under_the_same_resource_budget(
    s,
):
    ids = set()
    with s.settings(available_workers=1):
        for _ in range(objective(s, "churn_cycles", integer=True)):
            p = s.place("public")
            assert p["authority"]["matchId"] not in ids
            ids.add(p["authority"]["matchId"])
            ref = s.spawn(p, 1)["ball"]
            s.control(p, ref, remove={})
            s.retire(p)
            expect("NOT_FOUND", s.resolve, "public")
        assert s.place("fresh")["authority"]["matchId"] not in ids


def test_a_sustained_peak_load_run_stays_within_the_published_memory_budget_and_finishes_with_a_reconcilable_world(
    s,
):
    places, group = players(s)
    deadline = time.monotonic() + objective(s, "sustain_seconds")
    budget = objective(s, "memory_bytes", integer=True)
    peaks = []
    with ExitStack() as stack:
        watches = [(p, stack.enter_context(s.watch(p))) for p in places]
        worlds = {p["authority"]["matchId"]: feed.frame().install() for p, feed in watches}
        iteration = 0
        while iteration == 0 or time.monotonic() < deadline:
            _, results = cycle(s, group, iteration)
            sample = s.fixture("sample_memory", authorities=[p["authority"] for p in places])
            rss = sample["resident_bytes"]
            assert type(rss) is int and 0 < rss <= budget
            peaks.append(rss)
            iteration += 1
        assert peaks
        for p, feed in watches:
            mid = p["authority"]["matchId"]
            snapshot = s.snapshot(p)
            while feed.last < snapshot.tick:
                worlds[mid] = feed.frame().install(worlds[mid])
            assert worlds[mid] == snapshot.install()
            assert set(worlds[mid]) == {refkey(ref) for place, ref in group if place == p}


def test_a_burst_of_resumed_views_after_an_outage_does_not_starve_new_commands_or_leak_one_egos_state_to_another(
    s,
):
    places, group = players(s)
    assert len(group) > 1
    bases = [s.snapshot(p, ref) for p, ref in group]
    for (_, ref), f in zip(group, bases):
        assert set(f.records) == {refkey(ref)}
    with s.settings(replication_reachable=False):
        for index, p in enumerate(places):
            s.spawn(p, 0, key=f"players-{index}", isFree=False, positionM={"y": 1e11})

    def resume(p, ref, base):
        with s.watch(p, ref, after=base.tick) as feed:
            f = feed.frame()
            assert set(f.install(base.install())) == {refkey(ref)}

    jobs = [lambda p=p, r=r, b=b: resume(p, r, b) for (p, r), b in zip(group, bases)]
    _, command = parallel(
        lambda: concurrent(jobs, objective(s, "load_workers", integer=True)),
        lambda: timed(s.control, group[0][0], group[0][1], gotoDirection={"x": 1}),
    )
    receipt, latency = command
    assert latency <= objective(s, "command_latency_ms") and receipt["ball"] == group[0][1]


def test_a_match_recovered_after_a_full_length_session_resumes_within_the_declared_recovery_objective_with_all_receipts_intact(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 1, isFree=False)
    born = s.apply(p, req)
    pairs = [(req, born)]
    ticks = objective(s, "full_session_ticks", integer=True)
    with s.watch(p) as feed:
        start = feed.frame().tick
        while feed.last - start < ticks:
            req = s.request(p, "control", {"subject": born["ball"], "setGlobal": bool(len(pairs) % 2)})
            r = s.apply(p, req)
            pairs.append((req, r))
            feed.through(r["committedTick"])
    before = s.snapshot(p).install()
    start = time.monotonic()
    s.fixture("arm_owner_fault", authority=p["authority"], phase="now", fault="terminate")
    new = s.replacement(p)
    after = s.snapshot(new).install()
    assert (time.monotonic() - start) * 1000 <= objective(s, "recovery_ms") and before == after
    for request, r in pairs:
        assert s.apply(new, {**request, "authority": new["authority"]}) == r


def test_a_client_resuming_near_the_end_of_the_supported_history_window_catches_up_to_the_same_tick_as_a_continuous_observer(
    s,
):
    p = s.place("public")
    ego = s.spawn(p, 1, velocityMps={"y": 80})["ball"]
    size = objective(s, "history_window_ticks", integer=True)
    assert size >= 3
    with s.watch(p, ego) as active:
        base = active.frame()
        world = base.install()
        for _ in range(size - 2):
            world = active.frame().install(world)
        with s.watch(p, ego, after=base.tick) as replay:
            second = base.install()
            while replay.last < active.last:
                second = replay.frame().install(second)
            assert replay.last == active.last and second == world


def test_saturating_new_match_capacity_does_not_prevent_existing_players_from_controlling_or_leaving_their_matches(
    s,
):
    places, group = players(s)
    with s.settings(available_workers=0):
        expect("RESOURCE_EXHAUSTED", s.place, "overflow")
        for p, ship in group:
            r, elapsed = timed(s.control, p, ship, stop={})
            assert elapsed <= objective(s, "command_latency_ms") and r["ball"] == ship
            s.control(p, ship, remove={})
        for p in places:
            assert not s.snapshot(p).records
            s.retire(p)


def test_removal_of_the_last_player_during_peak_churn_eventually_allows_retirement_and_reuse_of_capacity(s):
    n = objective(s, "peak_players", integer=True)
    workers = objective(s, "load_workers", integer=True)
    with s.settings(available_workers=1):
        p = s.place("public")
        ships = concurrent([lambda i=i: s.spawn(p, i + 1)["ball"] for i in range(n)], workers)
        expect("FAILED_PRECONDITION", s.retire, p)
        concurrent([lambda b=b: s.control(p, b, remove={}) for b in ships], workers)
        assert not s.snapshot(p).records
        s.retire(p)
        expect("NOT_FOUND", s.resolve, "public")
        fresh = s.place("public")
        assert fresh["authority"]["matchId"] != p["authority"]["matchId"] and not s.snapshot(fresh).records


def test_a_long_running_match_crossing_a_tick_counter_boundary_keeps_timestamps_monotonic_and_existing_receipts_addressable(
    s,
):
    boundary = objective(s, "tick_counter_boundary", integer=True)
    assert boundary >= 8
    with s.settings(restored_tick=str(boundary - 5)):
        p = s.place("public")
        req = s.spawn_request(p, 1, isFree=False)
        before = s.apply(p, req)
        assert int(before["committedTick"]) < boundary
        with s.watch(p, after=before["committedTick"]) as feed:
            ticks, timestamps = [], []
            while feed.last < boundary + 3:
                f = feed.frame()
                ticks.append(f.tick)
                timestamps.append(f.tick * int(f.header["tickIntervalMs"]))
        assert boundary in ticks and all(a < b for a, b in zip(timestamps, timestamps[1:]))
        assert s.apply(p, req) == before and refkey(before["ball"]) in s.snapshot(p).records


def test_simultaneous_peak_placement_command_and_view_traffic_respects_the_declared_error_budget_for_each_public_operation(
    s,
):
    places, group = players(s)
    settings = s.profile.get("objectives", {})
    if "error_fraction" not in settings:
        raise Unavailable("serving.objectives.error_fraction needs placement, command and view limits")
    rates = settings["error_fraction"]
    workload = []
    for i, (p, ref) in enumerate(group):
        index = places.index(p)
        placement = lambda p=p, k=f"players-{index}", i=i: s.place(k, f"traffic-{i}") == p
        command = lambda p=p, ref=ref: s.control(p, ref, stop={})["ball"] == ref
        view = lambda p=p, ref=ref: refkey(ref) in s.snapshot(p, ref).records
        workload.extend([("placement", placement), ("command", command), ("view", view)])

    def record(label, operation):
        try:
            assert operation(), label
            return label, True
        except RpcError:
            return label, False

    results = concurrent(
        [lambda k=k, op=op: record(k, op) for k, op in workload], objective(s, "load_workers", integer=True)
    )
    for label in ("placement", "command", "view"):
        observed = [result for op, result in results if op == label]
        assert 0 <= rates[label] < 1 and observed and any(observed)
        assert observed.count(False) / len(observed) <= rates[label], (label, observed)


CASES = suite(list(globals().values()))
