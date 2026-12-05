import contextlib
import hashlib
import http.client
import json
import secrets
import time
import urllib.error
import urllib.request
import uuid
from concurrent.futures import ThreadPoolExecutor

from runtime import RemoteError, Unavailable
from serving.client import Serving, RpcError, expect, record_state, refkey
from serving.transport import GRPC, HTTP

from .support import RESET, cli, command, digest, endpoint, line, straight, verified_fixture


def settings(ctx, name):
    profile = ctx.config.get("diagnostics", {})
    if name not in profile:
        raise Unavailable(f"Configure diagnostics.{name} for this isolated deployment")
    return profile[name]


def ops(ctx, action, **args):
    try:
        return ctx.call("diagnostics", action, **args)
    except RemoteError as error:
        if error.code == "INSTRUMENT_UNAVAILABLE":
            raise Unavailable(error.message) from error
        raise


def raw_http(url, data=None, headers=None, timeout=5):
    request = urllib.request.Request(url, data=None if data is None else line(data),
                                     headers={"Content-Type": "application/json", **(headers or {})})
    try:
        response = urllib.request.urlopen(request, timeout=timeout)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        return response.status, response.read()


def shadow_url(ctx):
    url = ctx.config.get("shadow_candidate_http")
    if not url:
        raise Unavailable("Configure an isolated shadow_candidate_http")
    return url


def edge(service):
    url = service.profile.get("matchmaker", {}).get(HTTP)
    if not url:
        raise Unavailable("Configure serving.matchmaker.http-protojson")
    return url.rstrip("/")


def mark():
    return 7_000_000_000 + secrets.randbelow(900_000_000)


def two_matches(service):
    a = service.place("public")
    b = service.place("public", system=int(service.system) + 1)
    assert a["authority"]["matchId"] != b["authority"]["matchId"]
    return a, b


@contextlib.contextmanager
def fault(ctx, target, **args):
    lease = ops(ctx, "set_control", target=target, **args)
    try:
        yield lease
    finally:
        ops(ctx, "restore", lease=lease)


def shadows(ctx, *, object_id, x=0, headers=None):
    url = shadow_url(ctx)
    reset_status, reset = raw_http(url, RESET, headers)
    assert reset_status == 200 and json.loads(reset)["tick"] == "0"
    item = command(391, spawn={"objectId": str(object_id), "affinityKey": "migration", "positionM": {"x": x}})
    status, raw = raw_http(url, {"op": "tick", "commands": [item]}, headers)
    assert status == 200
    assert json.loads(raw)["outcomes"] == [{"ball": {"ballId": str(object_id), "generation": "1"}}]
    return raw


def denied_error(service, placement, ref, identity):
    return expect({"PERMISSION_DENIED", "UNAUTHENTICATED"}, service.control, placement, ref,
                  identity=identity, stop={})


def test_a_session_with_a_unique_private_position_marker_never_exposes_it_to_other_sessions_public_health_or_unauthorized_diagnostics(ctx):
    marker = mark()
    with Serving(ctx) as s:
        a, b = two_matches(s)
        first = s.spawn(a, 71, isFree=False, positionM={"x": marker})["ball"]
        second = s.spawn(b, 72, identity="gameplay_b")["ball"]
        assert record_state(s.snapshot(a, ego=first).records[refkey(first)])["positionM"]["x"] == marker
        observer = s.snapshot(b, ego=second)
        health_status, health = raw_http(edge(s) + "/readyz")
        status, diagnostic = raw_http(edge(s) + settings(ctx, "private_path"))
        assert 200 <= health_status < 300 and status in {401, 403, 404, 405}
        assert str(marker).encode() not in line(observer.chunks) + health + diagnostic


def test_serving_and_shadow_requests_with_credential_markers_never_echo_them_in_player_errors_observer_streams_or_exported_operation_logs(ctx):
    marker = "e2e-auth-" + secrets.token_hex(18)
    with Serving(ctx) as s:
        p = s.place("public")
        ball = s.spawn(p, 76)["ball"]
        cursor = ops(ctx, "cursor")
        invalid = {"authorization": marker, "application_instance_uuid": str(uuid.uuid4())}
        err = denied_error(s, p, ball, invalid)
        shadow = shadows(ctx, object_id=mark(), headers=invalid)
        status, public_error = raw_http(shadow_url(ctx), {"op": "invalid"}, headers=invalid)
        assert status >= 400
        witness = s.control(p, ball, stop={})
        frame = s.snapshot(p, ego=ball)
        export = ops(ctx, "export", stream="operations", since=cursor, request_id=witness["commandId"])
        assert export["through"] > cursor and refkey(ball) in frame.records
        assert any(row.get("request_id") == witness["commandId"] for row in export["rows"])
        content = line(export["rows"]) + line(frame.chunks) + shadow + public_error + err.message.encode()
        assert marker.encode() not in content


def test_a_caller_denied_access_to_a_match_receives_indistinguishable_errors_for_real_and_absent_private_ships(ctx):
    with Serving(ctx) as s:
        p = s.place("public")
        private = s.spawn(p, -1)["ball"]
        missing = dict(private, ballId=str(int(private["ballId"]) - 19))
        denied = [denied_error(s, p, ref, "denied") for ref in (private, missing)]
        assert (denied[0].code, denied[0].status, denied[0].message) == (
            denied[1].code, denied[1].status, denied[1].message)
        assert s.control(p, private, stop={})["ball"] == private


def test_a_public_edge_presented_with_restricted_admin_or_capture_operations_cannot_reconfigure_or_read_a_live_match(ctx):
    with Serving(ctx) as s:
        p = s.place("public")
        ball = s.spawn(p, 79)["ball"]
        authority = p["authority"]
        expect({"PERMISSION_DENIED", "UNAUTHENTICATED"}, s.call, None, "RelocateMatch",
               {"expectedAuthority": authority}, identity="gameplay")
        for path, body in (("/shadow/v1/step", RESET), (settings(ctx, "capture_path"), {"authority": authority})):
            status, reply = raw_http(edge(s) + path, body, s.identity("gameplay"))
            assert status in {401, 403, 404, 405} and b'"records"' not in reply
        assert s.resolve("public")["authority"] == authority
        assert refkey(ball) in s.snapshot(p, ego=ball).records


def test_a_live_request_with_an_expired_deadline_does_not_block_an_independent_principal_or_turn_a_late_error_into_a_second_effect(ctx):
    with Serving(ctx) as s:
        p = s.place("public")
        other = s.spawn(p, 82, identity="gameplay_b")["ball"]
        request = s.spawn_request(p, 81)
        with ThreadPoolExecutor(2) as pool:
            expired = pool.submit(s.call, p, "ApplyCommand", request, GRPC, "gameplay", timeout=0.000001)
            good = pool.submit(s.control, p, other, identity="gameplay_b", gotoDirection={"x": 1})
            expect("DEADLINE_EXCEEDED", expired.result, s.timeout)
            assert good.result(s.timeout)["ball"] == other
        receipt = s.apply(p, request)
        assert s.apply(p, request) == receipt and receipt["ball"] == {"ballId": "81", "generation": "1"}
        items = [r for r in s.snapshot(p).upserts if record_state(r)["ball"]["ballId"] == "81"]
        assert len(items) == 1


def test_a_cancelled_observer_and_an_interrupted_download_release_enough_capacity_for_a_new_healthy_consumer(ctx):
    url = settings(ctx, "download_url")
    expected_hash = settings(ctx, "download_sha256")
    with Serving(ctx) as s:
        p = s.place("public")
        ball = s.spawn(p, 78)["ball"]
        with fault(ctx, "consumer_slots", observers=1, downloads=1):
            with s.watch(p, ego=ball) as old, urllib.request.urlopen(url, timeout=8) as partial:
                assert old.frame().tick > 0 and int(partial.headers["Content-Length"]) > 32
                assert len(partial.read(16)) == 16
            with s.watch(p, ego=ball) as new, urllib.request.urlopen(url, timeout=8) as complete:
                first, second = new.frame(), new.frame()
                assert second.tick == first.tick + 1 and refkey(ball) in first.records
                assert hashlib.file_digest(complete, "sha256").hexdigest() == expected_hash


def test_rate_limited_calls_from_one_principal_do_not_prevent_another_authorized_principal_from_steering_its_ship(ctx):
    with Serving(ctx) as s:
        a, b = two_matches(s)
        first = s.spawn(a, 85)["ball"]
        second = s.spawn(b, 86, identity="gameplay_b")["ball"]
        with fault(ctx, "principal_rate", principal="gameplay", burst=1, requests_per_minute=1):
            throttled = []
            for _ in range(3):
                try:
                    s.control(a, first, stop={})
                except RpcError as e:
                    assert e.code == "RESOURCE_EXHAUSTED"
                    throttled.append(e.code)
            assert throttled, "configured one-request bucket never limited the first principal"
            accepted = s.control(b, second, identity="gameplay_b", gotoDirection={"y": 1})
            assert s.snapshot(b, ego=second).tick >= int(accepted["committedTick"])


def test_a_candidate_given_only_shadow_credentials_cannot_emit_a_command_to_a_live_match_or_obtain_a_production_route(ctx):
    with Serving(ctx) as s:
        p = s.place("public")
        real = s.spawn(p, 89)["ball"]
        denied_error(s, p, real, "shadow")
        expect({"PERMISSION_DENIED", "UNAUTHENTICATED"}, s.resolve, "public", identity="shadow")
        denied = ops(ctx, "shadow_route", authority=p["authority"])
        assert denied["endpoints"] == [] and denied["status"] in {"PERMISSION_DENIED", "UNREACHABLE"}
        shell = record_state(s.snapshot(p, ego=real).records[refkey(real)])
        assert shell["mode"] == "BALL_MODE_STOP"


def test_a_unique_shadow_event_never_appears_in_live_player_notifications_usage_totals_or_production_activity_exports(ctx):
    sentinel = mark()
    with Serving(ctx) as s:
        p = s.place("public")
        ego = s.spawn(p, 92)["ball"]
        watermark = ops(ctx, "cursor")
        before = ops(ctx, "usage", scope="production")
        shadows(ctx, object_id=sentinel)
        frame = s.snapshot(p, ego=ego)
        after = ops(ctx, "usage", scope="production")
        assert before["applied_commands"] == after["applied_commands"]
        receipt = s.control(p, ego, stop={})
        activity = ops(ctx, "export", stream="activity", since=watermark, request_id=receipt["commandId"])
        assert receipt["commandId"] in json.dumps(activity["rows"]), "production export did not advance"
        assert str(sentinel) not in json.dumps([frame.chunks, activity["rows"]])


def test_a_candidate_running_under_the_published_resource_limit_cannot_exhaust_capacity_reserved_for_the_authoritative_game(ctx):
    ceiling = float(settings(ctx, "shadow_cpu_quota"))
    objective = float(settings(ctx, "command_deadline_seconds"))
    with Serving(ctx) as s:
        p = s.place("public")
        ball = s.spawn(p, 94)["ball"]
        with fault(ctx, "shadow_cpu_work", duration_seconds=6) as job:
            counters = ops(ctx, "resources", lease=job)
            assert 0 < counters["cpu_quota"] <= ceiling and counters["live_reserved_cpu"] > 0
            start = time.monotonic()
            receipt = s.control(p, ball, gotoDirection={"x": 1})
            assert s.snapshot(p, ego=ball).tick >= int(receipt["committedTick"])
            assert time.monotonic() - start <= objective
            end = ops(ctx, "resources", lease=job)
            assert end["shadow_cpu_ns"] > counters["shadow_cpu_ns"] and end["throttled_periods"] > 0


def test_an_operator_can_correlate_a_failed_public_command_with_its_match_and_request_without_exposing_other_players_state(ctx):
    marker = mark()
    with Serving(ctx) as s:
        a, b = two_matches(s)
        ball = s.spawn(a, 95)["ball"]
        other = s.spawn(b, 96, positionM={"z": marker}, isFree=False, identity="gameplay_b")["ball"]
        assert record_state(s.snapshot(b, ego=other).records[refkey(other)])["positionM"]["z"] == marker
        watermark = ops(ctx, "cursor")
        request = s.request(a, "control", {"subject": ball, "setSpeedFraction": 2})
        err = expect("INVALID_ARGUMENT", s.apply, a, request)
        entries = ops(ctx, "export", stream="operations", since=watermark, request_id=request["commandId"])["rows"]
        matched = [r for r in entries if r.get("request_id") == request["commandId"]
                   and r.get("match_id") == a["authority"]["matchId"] and r.get("code") == err.code]
        assert matched and str(marker) not in json.dumps(entries)


def signal(ctx, authority, name, active):
    deadline = time.monotonic() + float(settings(ctx, "signal_timeout_seconds"))
    while time.monotonic() <= deadline:
        result = ops(ctx, "signals", authority=authority)
        if result.get(name) is active:
            return
        time.sleep(0.1)
    raise AssertionError(f"{name} never reached {active}")


def test_loss_of_the_tick_owner_raises_a_match_availability_signal_that_clears_after_a_real_player_command_and_view_succeed(ctx):
    with Serving(ctx) as s:
        p = s.place("public")
        ball = s.spawn(p, 97)["ball"]
        signal(ctx, p["authority"], "match_unavailable", False)
        with fault(ctx, "tick_owner", authority=p["authority"], connected=False):
            signal(ctx, p["authority"], "match_unavailable", True)
        current = s.resolve("public")
        receipt = s.control(current, ball, gotoDirection={"y": 1})
        assert s.snapshot(current, ego=ball).tick >= int(receipt["committedTick"])
        signal(ctx, current["authority"], "match_unavailable", False)


def test_a_failing_shadow_comparison_reports_the_first_divergent_tick_without_disclosing_unrelated_private_observations(ctx):
    header, steps = straight()
    marker = mark()
    # A legitimate private spawn has a receipt and live count but no replication record.
    private = command(299, spawn={"objectId": "-1", "affinityKey": "migration", "positionM": {"z": marker}})
    steps[1]["request"]["commands"].append(private)
    steps[1]["response"]["outcomes"].append({"ball": {"ballId": "-1073741825", "generation": "1"}})
    for step in steps[1:]:
        step["response"]["live_ball_count"] = "2"
    path = verified_fixture(ctx, header, steps)
    def divergent(run, index, reply):
        if index in (2, 3):
            reply["records"][0]["state"]["positionM"]["x"] += 10
        return 200, 0
    with endpoint(steps, divergent) as (url, sent):
        report = ctx.tmp / "failure.json"
        proc = cli(ctx, "replay", path, "--candidate-http", url, "--repeat", "1", "--report", report)
    assert proc.returncode != 0 and sent == [s["request"] for s in steps[:3]]
    evidence = proc.stdout + proc.stderr + (report.read_bytes() if report.exists() else b"")
    assert b"2" in evidence and b"positionM" in evidence
    assert str(marker).encode() not in evidence and b"-1073741825" not in evidence


def test_an_unreachable_observer_service_is_visible_separately_from_a_healthy_authoritative_game_clock(ctx):
    with Serving(ctx) as s:
        p = s.place("public")
        ego = s.spawn(p, 98)["ball"]
        first = s.snapshot(p, ego=ego)
        with fault(ctx, "observer_route", authority=p["authority"], connected=False):
            try:
                s.snapshot(p, ego=ego, timeout=2)
            except (OSError, RpcError, http.client.HTTPException):
                pass
            else:
                raise AssertionError("observer was still reachable during the partition")
            receipt = s.control(p, ego, gotoDirection={"x": 1})
            authoritative = s.snapshot(p)
            assert authoritative.tick >= int(receipt["committedTick"]) > first.tick
            signal(ctx, p["authority"], "observer_unavailable", True)
            signal(ctx, p["authority"], "match_unavailable", False)
        assert refkey(ego) in s.snapshot(p, ego=ego).records


def test_a_full_diagnostics_destination_never_turns_a_successful_authoritative_command_into_a_duplicate_or_broadcasts_its_private_data(ctx):
    marker = mark()
    with Serving(ctx) as s:
        a, b = two_matches(s)
        ego = s.spawn(b, 99, identity="gameplay_b")["ball"]
        request = s.spawn_request(a, 100, isFree=False, positionM={"z": marker})
        with fault(ctx, "diagnostics_sink", errno="ENOSPC") as lease:
            committed = s.apply(a, request)
            assert s.apply(a, request) == committed and committed["ball"]["generation"] == "1"
            frame = s.snapshot(a)
            assert frame.records[refkey(committed["ball"])]["state"]["positionM"]["z"] == marker
            assert [r["state"]["ball"] for r in frame.upserts] == [committed["ball"]]
            assert str(marker) not in json.dumps(s.snapshot(b, ego=ego).chunks)
            assert any(event["errno"] == "ENOSPC" for event in ops(ctx, "sink_events", lease=lease))


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
