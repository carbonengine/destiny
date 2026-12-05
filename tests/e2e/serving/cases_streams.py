from contextlib import ExitStack, contextmanager

from .client import DELTA, GRPC, HTTP, SNAP, RpcError, endpoint, expect, parallel, refkey, suite
from .transport import protobuf


@contextmanager
def cohort(s, p, first, count, spawn):
    authority = p["authority"]
    try:
        s.fixture(
            "populate",
            authority=authority,
            affinity_key="public",
            first_id=str(first),
            count=count,
            spawn=spawn,
        )
        yield {(i, 1) for i in range(first, first + count)}
    finally:
        if authority["matchId"] in s.placements:
            s.fixture("depopulate", authority=authority, first_id=str(first), count=count)


@contextmanager
def population(s, count=None, *, moving=False):
    p = s.place("public")
    ego = s.spawn(p, 1, isGlobal=True, isFree=False)["ball"]
    count = count or int(s.profile.get("chunk_population", 32000))
    spawn = {
        "massKg": 1e15,
        "radiusM": 3.5,
        "isGlobal": True,
        "isInteractive": False,
        "isFree": moving,
        "positionM": {"x": 1e9 + 0.125, "y": 2e9 + 0.25, "z": 3e9 + 0.5},
    }
    if moving:
        spawn["velocityMps"] = {"x": 10.25, "y": 1.75, "z": 2.5}
    with cohort(s, p, (1 << 53) + 487, count, spawn) as keys:
        yield p, ego, keys


def new_chunks(s, p, ego, keys):
    with s.watch(p, ego) as feed:
        feed.frame()
        delta = feed.frame()
        assert set(delta.records) == keys and len(delta.chunks) > 1
        return delta.tick


def large(s, count_key="removal_population"):
    return int(s.profile.get(count_key, 100000))


def test_subscribing_without_a_cursor_returns_a_single_tick_snapshot_with_no_removals_before_any_delta(s):
    p = s.place("public")
    ball = s.spawn(p)["ball"]
    with s.watch(p, ball) as feed:
        a, b = feed.frame(), feed.frame()
        assert a.header["kind"] == SNAP and b.header["kind"] == DELTA and b.tick == a.tick + 1
        assert a.removals == [] and set(a.records) == {refkey(ball)}


def test_an_empty_match_sends_a_final_snapshot_chunk_and_a_delta_for_each_subsequent_empty_tick(s):
    p = s.place("public")
    with s.watch(p) as feed:
        frames = [feed.frame() for _ in range(4)]
    assert [f.header["kind"] for f in frames] == [SNAP, DELTA, DELTA, DELTA]
    assert all(f.removals == f.upserts == [] and f.chunks[-1]["header"]["finalChunk"] for f in frames)


def test_an_explicit_cursor_of_zero_after_tick_zero_starts_with_tick_one_and_never_resends_the_snapshot(s):
    p = s.place("public")
    with s.watch(p) as first:
        first.frame()
        first.frame()
    with s.watch(p, after=0) as feed:
        assert [(f.tick, f.header["kind"]) for f in [feed.frame(), feed.frame()]] == [(1, DELTA), (2, DELTA)]


def test_resuming_at_the_latest_committed_tick_waits_for_the_next_tick_without_repeating_the_last_frame(s):
    p = s.place("public")
    f = s.snapshot(p)
    with s.watch(p, after=f.tick) as feed:
        next_frame = feed.frame()
        assert next_frame.tick == f.tick + 1 and next_frame.header["kind"] == DELTA


def test_resuming_several_ticks_behind_returns_every_intervening_tick_in_order_including_empty_ticks(s):
    p = s.place("public")
    with s.watch(p) as continuous:
        base = continuous.frame().tick
        original = [continuous.frame() for _ in range(5)]
    with s.watch(p, after=base) as resumed:
        assert [resumed.frame() for _ in original] == original
    assert [f.tick for f in original] == list(range(base + 1, base + 6)) and all(
        not f.upserts for f in original
    )


def test_a_future_cursor_returns_out_of_range_before_any_frame_and_a_new_subscription_can_bootstrap(s):
    p = s.place("public")
    expect("OUT_OF_RANGE", s.snapshot, p, after=(1 << 64) - 1)
    assert s.snapshot(p).header["kind"] == SNAP


def test_an_expired_cursor_returns_out_of_range_and_a_fresh_snapshot_replaces_all_prior_local_state(s):
    p = s.place("public")
    ball = s.spawn(p)["ball"]
    previous = s.snapshot(p)
    s.control(p, ball, remove={})
    new = s.spawn(p, 2)["ball"]
    s.fixture("expire_history", authority=p["authority"], through_tick=previous.tick)
    expect("OUT_OF_RANGE", s.snapshot, p, after=previous.tick)
    assert set(s.snapshot(p).install(previous.install())) == {refkey(new)}


def test_a_cursor_before_the_current_epoch_is_rejected_even_when_its_tick_exists_in_the_match_history(s):
    p = s.place("public")
    with s.watch(p) as watch:
        early, late = watch.frame(), watch.frame()
    moved = s.move(p)
    expect("OUT_OF_RANGE", s.snapshot, moved, after=early.tick)
    assert s.snapshot(moved).tick >= late.tick


def test_a_subscription_in_a_new_match_or_for_a_different_ego_begins_from_a_scope_specific_snapshot(s):
    p, other = s.place("public"), s.place("other")
    a = s.spawn(p, 1)["ball"]
    b = s.spawn(p, 2, positionM={"x": 1e10})["ball"]
    c = s.spawn(other, 3, "other")["ball"]
    prior = {("stale",): None}
    for place, ego in ((p, a), (p, b), (other, c)):
        f = s.snapshot(place, ego)
        prior = f.install(prior)
        assert f.header["kind"] == SNAP and set(prior) == {refkey(ego)}


def test_a_multi_chunk_snapshot_uses_one_authority_tick_interval_and_frame_kind_for_all_chunks_while_new_ticks_commit(
    s,
):
    with population(s) as (p, ego, keys):
        with s.watch(p, ego) as view, s.watch(p) as clock:
            before = clock.frame()
            # Leave the snapshot stream open while an independent feed observes later commits.
            first = view.chunk()
            assert not first["header"].get("finalChunk")
            later = clock.frame()
            assert later.tick > before.tick
            parts = [first]
            while not parts[-1]["header"].get("finalChunk"):
                parts.append(view.chunk())
        h = first["header"]
        common = ("authority", "tick", "tickIntervalMs", "kind")
        for i, part in enumerate(parts):
            assert part["header"].get("chunkIndex", 0) == i
            assert all(part["header"].get(k) == h.get(k) for k in common)
        assert h["authority"] == p["authority"] and h["kind"] == SNAP
        assert later.tick > int(h.get("tick", 0))


def test_a_multi_chunk_delta_starts_at_index_zero_has_no_index_gaps_and_marks_only_the_last_chunk_final(s):
    with population(s, moving=True) as (p, ego, keys):
        tick = new_chunks(s, p, ego, keys)
        frame = s.at(p, tick, ego)
        assert len(frame.chunks) > 1 and set(frame.records) == keys
        assert [c["header"].get("finalChunk", False) for c in frame.chunks] == [False] * (
            len(frame.chunks) - 1
        ) + [True]


def test_every_chunk_of_a_large_trusted_or_filtered_tick_fits_the_one_mebibyte_serialized_message_limit(s):
    with population(s) as (p, ego, keys):
        for ref, message in [(ego, "WatchViewResponse"), (None, "WatchBallparkResponse")]:
            frame = s.snapshot(p, ref, binding=GRPC)
            assert len(frame.chunks) > 1
            assert all(protobuf(message, part).ByteSize() <= 1024 * 1024 for part in frame.chunks)


def test_reassembling_a_snapshot_spanning_the_chunk_size_boundary_returns_every_visible_lifetime_exactly_once(
    s,
):
    with population(s) as (p, ego, keys):
        frame = s.snapshot(p, ego)
        assert len(frame.chunks) > 1 and len(frame.upserts) == len(keys) + 1
        assert set(frame.install()) == keys | {refkey(ego)}


def crossing_delta(s, *, mixed):
    p = s.place("public")
    ego = s.spawn(p, 1, massKg=1000, maxSpeedMps=8e8, speedFraction=1)["ball"]
    survivor = s.spawn(p, 2, isGlobal=True, isFree=False)["ball"]
    n = large(s)
    near_count = n // 2 if mixed else n
    first = (1 << 53) + 487
    near_spawn = {"positionM": {"x": 100}, "isInteractive": True, "isFree": False}
    moving = {
        "isGlobal": True,
        "isInteractive": False,
        "isFree": True,
        "massKg": 1e15,
        "positionM": {"x": 1e9, "y": 2e9, "z": 3e9},
        "velocityMps": {"x": 30, "y": 4},
    }
    with ExitStack() as stack:
        near = stack.enter_context(cohort(s, p, first, near_count, near_spawn))
        distant = (
            stack.enter_context(cohort(s, p, first + near_count, n - near_count, moving)) if mixed else set()
        )
        feed = stack.enter_context(s.watch(p, ego))
        world = feed.frame().install()
        retained = {refkey(ego), refkey(survivor)} | distant
        assert set(world) == retained | near
        s.control(p, ego, gotoDirection={"x": 1})
        for _ in range(int(s.profile.get("movement_ticks", 120))):
            frame = feed.frame()
            world = frame.install(world)
            if frame.removals:
                break
        else:
            raise AssertionError("the ego did not leave its original observation bubble")
        assert len(frame.chunks) > 1 and {refkey(r) for r in frame.removals} == near
        assert set(world) == retained
        if mixed:
            assert distant and distant <= set(frame.records)
        # Compare with an independent bootstrap. Verify that every intervening tick
        # preserved the same membership while replaying motion to its exact time.
        snapshot = s.snapshot(p, ego)
        assert snapshot.tick >= frame.tick
        while feed.last < snapshot.tick:
            later = feed.frame()
            assert not later.removals and set(later.records) <= retained
            world = later.install(world)
        assert snapshot.install() == world


def test_a_many_ball_removal_spanning_chunks_removes_each_old_generation_once_and_preserves_surviving_neighbors(
    s,
):
    crossing_delta(s, mixed=False)


def test_a_mixed_upsert_and_removal_delta_spanning_chunks_produces_the_same_set_as_a_snapshot_at_that_tick(s):
    crossing_delta(s, mixed=True)


def test_disconnecting_after_a_nonfinal_chunk_then_resuming_from_the_last_installed_tick_recovers_the_whole_partial_frame(
    s,
):
    with population(s, moving=True) as (p, ego, keys):
        before = s.snapshot(p, ego)
        tick = new_chunks(s, p, ego, keys)
        with s.watch(p, ego, after=tick - 1) as partial:
            first = partial.chunk()
            assert not first["header"].get("finalChunk") and partial.last == tick - 1
        with s.watch(p, ego, after=before.tick) as resumed:
            complete = resumed.through(tick)
        assert complete.chunks[0] == first and set(complete.records) == keys and len(complete.chunks) > 1


def test_disconnecting_after_the_final_chunk_then_resuming_from_its_tick_preserves_the_next_delta_without_duplicates(
    s,
):
    with population(s) as (p, ego, keys):
        before = s.snapshot(p, ego)
        assert len(before.chunks) > 1
        fresh = s.snapshot(p, ego, after=before.tick)
        assert fresh.tick == before.tick + 1 and fresh.upserts == fresh.removals == []


def test_a_client_receiving_an_incomplete_or_out_of_order_frame_keeps_its_last_complete_world_until_resynchronized(
    s,
):
    with population(s) as (p, ego, keys):
        base = s.snapshot(p, ego).install()
        for fault in ("truncate_after_first_chunk", "swap_first_two_chunks"):
            proxy = s.fixture(
                "one_shot_proxy",
                method="WatchView",
                fault=fault,
                binding=HTTP,
                upstream=endpoint(p, "replication", HTTP),
            )
            with s.watch(p, ego, uri=proxy["uri"], binding=HTTP) as broken:
                try:
                    broken.frame()
                except (AssertionError, ConnectionError, OSError, StopIteration, ValueError):
                    pass
                else:
                    raise AssertionError("an invalid frame was accepted")
                assert broken.last is None
            assert s.snapshot(p, ego).install(base) == base


def test_an_empty_final_chunk_advances_the_observers_tick_without_erasing_unchanged_balls(s):
    p = s.place("public")
    ego = s.spawn(p, 1, isFree=False)["ball"]
    with s.watch(p, ego) as feed:
        a, b = feed.frame(), feed.frame()
        assert b.upserts == b.removals == [] and b.chunks[-1]["header"]["finalChunk"]
        assert b.tick == a.tick + 1 and b.install(a.install()) == a.install()


def test_unchanged_entity_states_are_absent_from_deltas_and_changed_upserts_carry_complete_observations(s):
    p = s.place("public")
    ego = s.spawn(p, 1, isFree=False)["ball"]
    moving = s.spawn(p, 2, velocityMps={"x": 40}, isGlobal=True)["ball"]
    with s.watch(p, ego) as stream:
        world = stream.frame().install()
        f = stream.frame()
    assert (
        set(f.records) == {refkey(moving)}
        and f.records[refkey(moving)].keys() == world[refkey(moving)].keys()
    )
    assert f.records[refkey(moving)]["positionM"] != world[refkey(moving)]["positionM"]


def test_a_slow_observer_either_receives_contiguous_complete_ticks_or_a_resumable_error_without_silent_loss(
    s,
):
    p = s.place("public")
    ego = s.spawn(p, 1, velocityMps={"x": 80})["ball"]
    n = int(s.profile.get("slow_observer_ticks", 12))
    with s.watch(p, ego) as slow, s.watch(p, ego) as fast:
        base = slow.frame()
        reference = fast.frame()
        for _ in range(n):
            reference = fast.frame()
        try:
            recovered = slow.through(reference.tick)
        except RpcError as e:
            assert e.code in {"UNAVAILABLE", "OUT_OF_RANGE"}
            with s.watch(p, ego, after=slow.last) as resumed:
                recovered = resumed.through(reference.tick)
        assert base.tick < recovered.tick and recovered == reference


def test_a_stream_open_across_handoff_ends_under_the_old_authority_and_a_fresh_watch_resumes_from_the_restored_world(
    s,
):
    p = s.place("public")
    ego = s.spawn(p, 1, isFree=False)["ball"]
    with s.watch(p, ego) as stream:
        base = stream.frame()
        moved = s.move(p)
        expect(("FAILED_PRECONDITION", "UNAVAILABLE"), stream.through, base.tick + 1000)
    fresh = s.snapshot(moved, ego)
    assert fresh.header["authority"] == moved["authority"] and fresh.install() == base.install()


def test_retirement_during_a_chunked_stream_never_installs_a_mixed_epoch_or_partial_world(s):
    with population(s) as (p, ego, keys):
        with s.watch(p) as stream:
            first = stream.chunk()
            assert not first["header"].get("finalChunk") and stream.last is None
            s.fixture("depopulate", authority=p["authority"], first_id=str(min(keys)[0]), count=len(keys))
            s.control(p, ego, remove={})
            s.retire(p)
            parts = [first]
            try:
                while not parts[-1]["header"].get("finalChunk"):
                    parts.append(stream.chunk())
            except (StopIteration, RpcError):
                assert stream.last is None
            for i, chunk in enumerate(parts):
                h = chunk["header"]
                assert h["authority"] == p["authority"] and h["tick"] == first["header"]["tick"]
                assert h.get("chunkIndex", 0) == i
            if parts[-1]["header"].get("finalChunk"):
                seen = {refkey(r["state"]["ball"]) for chunk in parts for r in chunk.get("upserts", [])}
                assert seen == keys | {refkey(ego)}
    expect("NOT_FOUND", s.resolve, "public")


def test_concurrent_snapshot_and_command_submission_yield_a_view_explainable_by_one_committed_tick(s):
    p = s.place("public")
    shot, receipt = parallel(lambda: s.snapshot(p), lambda: s.spawn(p, 3))
    key = refkey(receipt["ball"])
    assert (key in shot.records) == (shot.tick >= int(receipt["committedTick"]))
    assert key in s.snapshot(p).records


def test_two_independent_subscribers_reconstruct_the_same_world_for_the_same_ego_authority_and_completed_tick(
    s,
):
    p = s.place("public")
    ego = s.spawn(p, 1, velocityMps={"x": 20})["ball"]
    with s.watch(p, ego) as a, s.watch(p, ego) as b:
        one, two = a.frame().install(), b.frame().install()
        while a.last < b.last:
            one = a.frame().install(one)
        assert one == two
        other = s.spawn(p, 2, isGlobal=True)["ball"]
        r = s.control(p, other, remove={})
        while a.last < int(r["committedTick"]):
            one, two = a.frame().install(one), b.frame().install(two)
            assert a.last == b.last and one == two


def test_a_subscriber_that_reconnects_on_the_other_binding_after_a_partial_frame_reconstructs_the_uninterrupted_view(
    s,
):
    with population(s, moving=True) as (p, ego, keys):
        with s.watch(p, ego, binding=HTTP) as anchor:
            base = anchor.frame()
            tick = new_chunks(s, p, ego, keys)
            with s.watch(p, ego, after=tick - 1, binding=GRPC) as interrupted:
                assert not interrupted.chunk()["header"].get("finalChunk")
            world = base.install()
            with s.watch(p, ego, after=base.tick, binding=HTTP) as reconnected:
                restored = dict(world)
                while anchor.last < tick:
                    world = anchor.frame().install(world)
                    restored = reconnected.frame().install(restored)
                assert world == restored and anchor.last == reconnected.last == tick


CASES = suite(list(globals().values()))
