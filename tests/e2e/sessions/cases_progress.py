"""Public session recovery checked against committed receipts and complete observer frames."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import socket
import threading
import urllib.request

from migration import cases_live as live
from migration.support import cli
from runtime import Unavailable
from serving.cases_receipts import drop
from serving.cases_recovery import changed, lost, owner_fault
from serving.client import HTTP, RpcError, Serving, endpoint, expect, refkey
from .cases_sessions import spawn_pair
from .observations import World, align, cluster, state, unique_ids, vec


def captured(s, p, request):
    proxy = drop(s, p, request)
    receipt = s.fixture("captured_reply", proxy=proxy["id"])
    assert receipt["commandId"] == request["commandId"]
    assert s.fixture("proxy_counts", proxy=proxy["id"])["forwarded_requests"] == 1
    return receipt


def test_losing_only_the_spawn_reply_then_cloaking_and_reconnecting_yields_one_live_generation_visible_only_to_its_owner(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        a, b = unique_ids()
        neighbor = s.spawn(p, b, positionM={"x": 30})["ball"]
        request = s.spawn_request(p, a, isGlobal=True)
        receipt = captured(s, p, request)
        ref = s.apply(p, request)["ball"]
        assert ref == receipt["ball"] and s.apply(p, request) == receipt
        with World(s, p, ref) as owner, World(s, p, neighbor) as other:
            align(owner, other)
            assert refkey(ref) in other.balls
            hidden = s.control(p, ref, cloak={"mode": "CLOAK_MODE_NORMAL"})
            tick = int(hidden["committedTick"])
            assert refkey(ref) in owner.through(tick) and refkey(ref) not in other.through(tick)
        fresh = s.resolve("public")
        assert set(s.snapshot(fresh).records) == {(a, 1), (b, 1)}
        assert set(s.snapshot(fresh, ref).records) == {(a, 1), (b, 1)}
        assert set(s.snapshot(fresh, neighbor).records) == {(b, 1)}
        assert s.apply(fresh, request) == receipt


def test_when_placement_succeeds_but_the_first_connection_fails_resolving_again_recovers_the_same_fleet_without_spawning_a_duplicate(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public", "fleet")
        req = s.spawn_request(p, unique_ids()[0], "fleet")
        proxy = drop(s, p, req, fault="drop_all_before_forward")
        counts = s.fixture("proxy_counts", proxy=proxy["id"])
        assert counts["connections"] >= 1 and counts["forwarded_requests"] == 0
        again = s.resolve("fleet")
        assert again["authority"] == p["authority"] and not s.snapshot(again).records
        receipt = s.apply(again, req)
        assert s.apply(s.resolve("public"), req) == receipt
        assert set(s.snapshot(again).records) == {refkey(receipt["ball"])}


def test_a_player_losing_its_command_connection_mid_turn_can_watch_the_real_result_and_retry_without_a_second_turn(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        ship = s.spawn(p, unique_ids()[0], speedFraction=1)["ball"]
        s.control(p, ship, gotoDirection={"x": 1})
        with World(s, p, ship) as eye:
            initial = vec(state(eye.balls, ship), "velocityMps")
            assert initial[0] > 0 and initial[1] == 0
            req = s.request(p, "control", {"subject": ship, "gotoDirection": {"y": 1}})
            turn = captured(s, p, req)
            actual = state(eye.through(int(turn["committedTick"])), ship)
            assert vec(actual, "velocityMps")[1] > 0 and actual["mode"] == "BALL_MODE_GOTO"
            final = s.control(p, ship, stop={})
            assert s.apply(p, req) == turn
            assert (
                state(eye.through(int(final["committedTick"]) + 2), ship)["mode"]
                == "BALL_MODE_STOP"
            )


def test_an_observer_disconnected_before_an_ego_is_destroyed_cannot_resume_on_the_respawned_ship_with_the_old_generation(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        i = unique_ids()[0]
        old = s.spawn(p, i)["ball"]
        with s.watch(p, old) as eye:
            previous = eye.frame()
        s.control(p, old, remove={})
        replacement = s.spawn(p, i, positionM={"z": 701})["ball"]
        assert refkey(replacement) == (i, refkey(old)[1] + 1)
        expect("NOT_FOUND", s.snapshot, p, old, after=previous.tick)
        expect("NOT_FOUND", s.control, p, old, stop={})
        view = s.snapshot(p, replacement)
        assert (
            set(view.records) == {refkey(replacement)}
            and vec(state(view.records, replacement))[2] == 701
        )


def test_a_match_handoff_during_a_cloak_and_bubble_transition_does_not_reveal_one_tick_of_the_hidden_ships_position(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        a, b = unique_ids()
        observer = s.spawn(p, a)["ball"]
        interval_ms = int(s.snapshot(p, observer).header["tickIntervalMs"])
        subject = s.spawn(
            p,
            b,
            positionM={"x": 100},
            massKg=1000,
            maxSpeedMps=2_000_000 * 1000 / interval_ms,
            speedFraction=1,
            isGlobal=True,
        )["ball"]
        ref = refkey(subject)
        with World(s, p, observer) as eye:
            assert ref in eye.balls
            origin = s.snapshot(p).records[ref]["bubbleId"]
            hide = s.control(p, subject, cloak={"mode": "CLOAK_MODE_GM"})
            at = int(hide["committedTick"])
            assert ref not in eye.through(at)
            fly = s.control(p, subject, gotoPointM={"x": 1e9})
            while eye.tick < int(fly["committedTick"]):
                frame = eye.advance()
                assert ref not in frame.records and subject not in frame.removals
            assert s.snapshot(p).records[ref]["bubbleId"] == origin
            # Keep the old subscription live until relocation fences it.
            moved = s.move(p)
            for _ in range(120):
                try:
                    frame = eye.advance()
                except (RpcError, StopIteration, ConnectionError) as error:
                    if isinstance(error, RpcError):
                        assert error.code in {
                            "FAILED_PRECONDITION",
                            "UNAVAILABLE",
                            "NOT_FOUND",
                            "ABORTED",
                        }
                    break
                assert ref not in frame.records and subject not in frame.removals
            else:
                raise AssertionError("the former owner kept publishing the old observer stream")
        with World(s, moved, observer) as visible, World(s, moved) as trusted:
            align(visible, trusted)
            with s.watch(moved, observer, after=eye.tick) as bridge:
                reconstructed = eye.balls
                while bridge.last < visible.tick:
                    frame = bridge.frame()
                    assert ref not in frame.records and subject not in frame.removals
                    reconstructed = frame.install(reconstructed)
                assert reconstructed == visible.balls
            for _ in range(120):
                assert set(visible.balls) == {refkey(observer)}
                rec = trusted.balls[ref]
                assert rec.get("isCloaked")
                if rec.get("bubbleId") not in (origin, None):
                    assert vec(rec["state"])[0] > 100
                    break
                trusted.advance()
                current = visible.advance()
                assert ref not in current.records and subject not in current.removals
            else:
                raise AssertionError("hidden ship did not enter another bubble")


def test_losing_the_owner_while_a_private_ball_is_removed_allows_a_retry_and_eventual_retirement_without_a_hidden_survivor(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        private = s.spawn(p, -1)["ball"]
        assert refkey(private) not in s.snapshot(p).records
        expect("FAILED_PRECONDITION", s.retire, p)
        req = s.request(p, "control", {"subject": private, "remove": {}})
        delayed = s.fixture(
            "one_shot_proxy",
            method="ApplyCommand",
            fault="hold_reply",
            binding=HTTP,
            upstream=endpoint(p, "simulation", HTTP),
        )
        with ThreadPoolExecutor(1) as pool:
            in_flight = pool.submit(s.apply, p, req, uri=delayed["uri"], binding=HTTP)
            try:
                original = s.fixture("captured_reply", proxy=delayed["id"])
                assert not in_flight.done()
                owner_fault(s, p, "now")
                moved = changed(s, p)
            finally:
                s.fixture("release_proxy", proxy=delayed["id"])
            assert in_flight.result() == original
        assert s.apply(moved, {**req, "authority": moved["authority"]}) == original
        expect("NOT_FOUND", s.control, moved, private, stop={})
        assert s.retire(moved) == {}
        expect("NOT_FOUND", s.resolve, "public")


def test_a_slow_observer_rejoining_during_collision_sees_both_ships_precontact_or_postcontact_at_each_installed_tick(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        a, b = spawn_pair(s, p)
        with World(s, p, a) as fast, s.watch(p, a) as slow:
            base = slow.frame()
            fast.through(base.tick)
            assert fast.balls == base.install()
            start = base.tick
            actual = base.install()
            s.control(p, a, gotoDirection={"x": 1})
            s.control(p, b, gotoDirection={"x": -1})
            observed = {}
            for _ in range(100):
                fast.advance()
                observed[fast.tick] = fast.balls
                left, right = (vec(state(fast.balls, r), "velocityMps")[0] for r in (a, b))
                if left > 0 and right < 0:
                    break
            else:
                raise AssertionError(
                    "both ships must be approaching before the slow observer rejoins"
                )
            assert slow.last == start
            slow.close()
            with s.watch(p, a, after=start) as rejoined:
                for tick in range(start + 1, start + 101):
                    if tick not in observed:
                        fast.through(tick)
                        observed[tick] = fast.balls
                    restored = rejoined.frame()
                    assert restored.tick == tick
                    actual = restored.install(actual)
                    assert actual == observed[tick]
                    left, right = (vec(state(actual, r), "velocityMps")[0] for r in (a, b))
                    if left < 0 and right > 0:
                        assert tick > start + 1
                        break
                else:
                    raise AssertionError("neither peer observed post-contact separation")


def test_a_lost_retirement_reply_followed_by_rebinding_and_an_old_client_retry_never_terminates_the_new_encounter(
    ctx,
):
    with Serving(ctx) as s:
        old = s.place("public", "fleet")
        original = s.spawn(old, 17)["ball"]
        s.control(old, original, remove={})
        proxy = lost(s, "RetireMatch", {"authority": old["authority"]}, old)
        assert s.fixture("captured_reply", proxy=proxy["id"]) == {}
        expect("NOT_FOUND", s.resolve, "fleet")
        new = s.place("fleet", "public")
        assert old["authority"]["matchId"] != new["authority"]["matchId"]
        fresh = s.spawn(new, 17, "fleet", speedFraction=1)["ball"]
        assert s.retire(old) == {} and s.resolve("fleet")["authority"] == new["authority"]
        turn = s.control(new, fresh, gotoDirection={"z": 1})
        actual = s.at(new, turn["committedTick"], fresh)
        assert vec(state(actual.records, fresh), "velocityMps")[2] > 0


def test_one_player_with_an_abandoned_stream_and_another_with_a_deadline_can_share_a_match_without_blocking_a_third_players_flight(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        a, b, c = [
            s.spawn(p, i, positionM={"x": 100 * i}, speedFraction=1)["ball"] for i in (1, 2, 3)
        ]
        late = s.request(p, "control", {"subject": b, "gotoDirection": {"y": 1}})
        proxy = s.fixture(
            "one_shot_proxy",
            method="ApplyCommand",
            fault="hold_reply",
            upstream=endpoint(p, "simulation", HTTP),
            binding=HTTP,
        )
        with s.watch(p, a) as abandoned, World(s, p, c) as active, ThreadPoolExecutor(1) as pool:
            abandoned.frame()
            timer = pool.submit(s.apply, p, late, binding=HTTP, uri=proxy["uri"], timeout=0.5)
            try:
                s.fixture("await_request", proxy=proxy["id"])
                flight = s.control(p, c, gotoDirection={"z": 1})
                assert (
                    vec(state(active.through(int(flight["committedTick"])), c), "velocityMps")[2]
                    > 0
                )
                error = timer.exception(s.timeout)
                assert (
                    isinstance(error, TimeoutError)
                    or getattr(error, "code", None) == "DEADLINE_EXCEEDED"
                ), error
                original = s.fixture("captured_reply", proxy=proxy["id"])
                assert s.apply(p, late) == original
            finally:
                s.fixture("release_proxy", proxy=proxy["id"])


def test_a_full_state_refresh_during_target_loss_does_not_restart_a_pursuit_cancelled_before_the_refresh_tick(
    ctx,
):
    with Serving(ctx) as s:
        p = s.place("public")
        target = s.spawn(p, 71, positionM={"x": 1500})["ball"]
        pilot = s.spawn(p, 72, speedFraction=1)["ball"]
        with World(s, p, pilot) as watch:
            chase = s.control(p, pilot, follow={"target": target, "surfaceRangeM": 25})
            assert (
                state(watch.through(int(chase["committedTick"])), pilot)["mode"]
                == "BALL_MODE_FOLLOW"
            )
            loss = s.control(p, target, remove={})
            gone = int(loss["committedTick"])
            assert refkey(target) not in watch.through(gone)
            assert state(watch.balls, pilot)["mode"] == "BALL_MODE_STOP"
            with World(s, p, pilot) as refreshed:
                align(watch, refreshed)
                for _ in range(4):
                    assert watch.balls == refreshed.balls
                    assert set(refreshed.balls) == {refkey(pilot)}
                    assert state(refreshed.balls, pilot)["mode"] == "BALL_MODE_STOP"
                    watch.advance()
                    refreshed.advance()


@contextmanager
def interrupted_comparison(url):
    """Forward real shadow steps and close the candidate socket mid-comparison."""
    reached = threading.Event()
    release = threading.Event()
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            payload = self.rfile.read(int(self.headers["Content-Length"]))
            req = urllib.request.Request(
                url, data=payload, headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=10) as upstream:
                response = upstream.read()
            requests.append((json.loads(payload), json.loads(response)))
            if len(requests) == 3:
                reached.set()
                if not release.wait(15):
                    return
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            if len(requests) == 3:
                self.wfile.write(response[: len(response) // 2])
                self.wfile.flush()
                self.connection.shutdown(socket.SHUT_RDWR)
                return
            self.wfile.write(response)

        def log_message(self, *_):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = threading.Thread(
            target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True
        )
        thread.start()
        try:
            yield (
                f"http://127.0.0.1:{server.server_port}/shadow/v1/step",
                reached,
                release,
                requests,
            )
        finally:
            release.set()
            server.shutdown()
            thread.join()


def test_a_shadow_candidate_failing_mid_comparison_cannot_send_a_replacement_reply_to_a_player_waiting_on_the_monolith(
    ctx,
):
    url = ctx.config.get("shadow_candidate_http")
    if not url:
        raise Unavailable("shadow_candidate_http is required for an interrupted comparison")
    live.begin(ctx)
    source = live.ticks(ctx, 3)
    steps = live.seal(ctx)
    recording = ctx.tmp / "monolith.ndjson"
    recording.write_bytes(live.fetch(ctx))
    for step, sample in zip(steps[1:], source):
        live.match_observation(step, sample)
    live.open_park(ctx, "ongoing")
    live.attach(ctx, "ongoing")
    live.moving(ctx, "ongoing")
    item = str(unique_ids()[0])
    forwarded = threading.Event()
    deliver = threading.Event()
    with (
        interrupted_comparison(url) as (cut, reached, release, requests),
        _player_connection() as (client, server),
        client.makefile("rb") as replies,
    ):

        def monolith():
            with server.makefile("rb") as incoming:
                arg = json.loads(incoming.readline())
            actual = live.spawn(ctx, arg["item"], park="ongoing")
            forwarded.set()
            assert deliver.wait(15)
            server.sendall((json.dumps(actual) + "\n").encode())
            server.shutdown(socket.SHUT_WR)

        with ThreadPoolExecutor(3) as pool:
            replay = pool.submit(
                cli, ctx, "replay", recording, "--candidate-http", cut, "--repeat", "1"
            )
            try:
                assert reached.wait(10), "replay did not reach its third real step"
                gateway = pool.submit(monolith)
                client.sendall((json.dumps({"item": item}) + "\n").encode())
                player = pool.submit(replies.readline)
                assert forwarded.wait(10) and not player.done()
                release.set()
                result = replay.result(15)
                assert result.returncode != 0 and len(requests) == 3
                assert not player.done()
            finally:
                release.set()
                deliver.set()
            gateway.result(10)
            assert json.loads(player.result(10)) == item and replies.read(1) == b""
    samples = live.ticks(ctx, 3, "ongoing")
    sample = samples[0]
    assert set(sample["balls"]) == {live.SHIP, item}
    live.match_observation(live.seal(ctx, "ongoing")[1], sample)


@contextmanager
def _player_connection():
    left, right = socket.socketpair()
    with left, right:
        yield left, right


def test_a_canary_session_running_past_a_credential_rotation_and_worker_relocation_can_continue_with_a_new_credential_and_the_same_ship(
    ctx,
):
    with cluster(ctx, "canary") as s:
        old = s.fixture("issue_credential", capabilities=["command", "watch_all"])
        try:
            p = s.place("public")
            req = s.spawn_request(p, unique_ids()[0], speedFraction=1)
            receipt = s.apply(p, req, identity=old["metadata"])
            ship = receipt["ball"]
            s.control(p, ship, identity=old["metadata"], gotoDirection={"x": 1})
            original = s.snapshot(p, identity=old["metadata"])
            assert vec(state(original.records, ship), "velocityMps")[0] > 0
            new = s.fixture("rotate_credential", credential=old["id"])
            assert old["metadata"] != new["metadata"]
            moved = s.move(p)
            assert (
                s.apply(moved, {**req, "authority": moved["authority"]}, identity=new["metadata"])
                == receipt
            )
            with World(s, moved, identity=new["metadata"]) as eye:
                assert refkey(ship) in eye.balls and eye.tick >= original.tick
                turn = s.control(moved, ship, identity=new["metadata"], gotoDirection={"y": 1})
                assert (
                    vec(state(eye.through(int(turn["committedTick"])), ship), "velocityMps")[1] > 0
                )
        finally:
            s.fixture("revoke_credential", credential=old["id"])


CASES = {name: f for name, f in globals().items() if name.startswith("test_")}
