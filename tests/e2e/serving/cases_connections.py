import http.client
import json
import socket
import ssl
import time
from contextlib import ExitStack
from urllib.parse import urlsplit

from .client import GRPC, HTTP, endpoint, expect, parallel, refkey, suite
from .workload import carbon, objective, timed


def test_an_existing_carbon_game_client_can_join_through_the_advertised_binding_and_receive_a_committed_motion_update(
    s,
):
    with carbon(s) as c:
        p = c.request(None, "PlaceTogether", {"solarSystemId": s.system, "affinityKeys": ["public"]}, GRPC)[
            "placement"
        ]
        assert s.place("public") == p
        req = s.spawn_request(p, 31, speedFraction=1)
        born = c.request(p, "ApplyCommand", req, GRPC)
        assert s.apply(p, req) == born
        with c.watch(p, born["ball"], HTTP) as feed:
            feed.frame()
            req = s.request(p, "control", {"subject": born["ball"], "gotoDirection": {"x": 1}})
            r = c.request(p, "ApplyCommand", req, GRPC)
            f = feed.through(r["committedTick"])
            assert f.records[refkey(born["ball"])]["mode"] == "BALL_MODE_GOTO"
            assert f.records[refkey(born["ball"])]["velocityMps"]["x"] > 0


def test_switching_a_carbon_client_between_two_supported_bindings_preserves_its_authenticated_principal_and_receipt_scope(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    with carbon(s) as c:
        a = c.request(p, "ApplyCommand", req, GRPC)
        b = c.request(p, "ApplyCommand", req, HTTP)
    assert a == b == s.apply(p, req) and set(s.snapshot(p).records) == {refkey(a["ball"])}


def test_a_stalled_observer_stream_does_not_prevent_the_same_game_client_from_submitting_a_time_bounded_control(
    s,
):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    limit = objective(s, "command_latency_ms")
    proxy = s.fixture(
        "one_shot_proxy",
        method="WatchView",
        fault="hold_stream_after_first",
        upstream=endpoint(p, "replication", HTTP),
        binding=HTTP,
    )
    with carbon(s) as c, c.watch(p, ship, HTTP, uri=proxy["uri"]) as watch:
        watch.frame()
        try:
            req = s.request(p, "control", {"subject": ship, "gotoDirection": {"x": 1}})
            r, duration = timed(c.request, p, "ApplyCommand", req, GRPC, timeout=limit / 1000)
            assert duration <= limit and s.apply(p, req) == r
        finally:
            s.fixture("release_proxy", proxy=proxy["id"])
        assert refkey(ship) in watch.through(r["committedTick"]).records


def test_simultaneously_opening_more_watches_than_the_normal_client_concurrency_does_not_starve_a_new_command_past_its_deadline(
    s,
):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    n = objective(s, "client_concurrency", integer=True) + 1
    limit = objective(s, "command_latency_ms")
    with carbon(s) as c, ExitStack() as stack:
        # Open handles in the actual client before awaiting the first observation on any of them.
        watches = [stack.enter_context(c.watch(p, ship, GRPC)) for _ in range(n)]
        req = s.request(p, "control", {"subject": ship, "stop": {}})
        result, duration = timed(c.request, p, "ApplyCommand", req, HTTP, timeout=limit / 1000)
        assert duration <= limit and s.apply(p, req) == result
        assert all(refkey(ship) in watch.frame().records for watch in watches)


def test_closing_a_watch_before_the_first_frame_arrives_allows_a_second_watch_to_start_and_receive_a_tick(s):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    proxy = s.fixture(
        "one_shot_proxy",
        method="WatchView",
        fault="hold_first_chunk",
        upstream=endpoint(p, "replication", HTTP),
        binding=HTTP,
    )
    with carbon(s) as c:
        try:
            with c.watch(p, ship, HTTP, uri=proxy["uri"]):
                s.fixture("await_request", proxy=proxy["id"])
        finally:
            s.fixture("release_proxy", proxy=proxy["id"])
        with c.watch(p, ship, HTTP) as next_watch:
            assert refkey(ship) in next_watch.frame().records
            assert next_watch.frame().tick == next_watch.last


def test_cancelling_one_of_two_watches_for_different_egos_does_not_close_or_change_the_other_watch(s):
    p = s.place("public")
    a, b = [s.spawn(p, i, positionM={"x": i * 1e9})["ball"] for i in (1, 2)]
    with carbon(s) as c, c.watch(p, a, HTTP) as left, c.watch(p, b, HTTP) as right:
        assert set(left.frame().records) == {refkey(a)} and set(right.frame().records) == {refkey(b)}
        left.close()
        r = s.control(p, b, gotoDirection={"y": 1})
        f = right.through(r["committedTick"])
        assert set(f.records) == {refkey(b)} and f.chunks[0]["ego"] == b


def test_when_a_call_times_out_the_same_client_can_resolve_the_match_and_recover_its_result_with_the_same_command_id(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    proxy = s.fixture(
        "one_shot_proxy",
        method="ApplyCommand",
        fault="hold_reply",
        upstream=endpoint(p, "simulation", GRPC),
        binding=GRPC,
    )
    with carbon(s) as c:
        try:
            expect(
                "DEADLINE_EXCEEDED",
                c.request,
                p,
                "ApplyCommand",
                req,
                GRPC,
                uri=proxy["uri"],
                timeout=objective(s, "client_deadline_ms") / 1000,
            )
            original = s.fixture("captured_reply", proxy=proxy["id"])
        finally:
            s.fixture("release_proxy", proxy=proxy["id"])
        route = c.request(
            None, "ResolvePlacement", {"solarSystemId": s.system, "affinityKey": "public"}, GRPC
        )["placement"]
        assert route == p and c.request(route, "ApplyCommand", req, HTTP) == original == s.apply(p, req)


def test_a_streaming_transport_failure_after_several_frames_reports_failure_without_replaying_previous_frames_as_new(
    s,
):
    p = s.place("public")
    ship = s.spawn(p)["ball"]
    proxy = s.fixture(
        "one_shot_proxy",
        method="WatchView",
        fault="disconnect_after_frames",
        frames=3,
        upstream=endpoint(p, "replication", HTTP),
        binding=HTTP,
    )
    with carbon(s) as c, c.watch(p, ship, HTTP, uri=proxy["uri"]) as stream:
        first = stream.frame()
        assert stream.frame().tick == first.tick + 1 and stream.frame().tick == first.tick + 2
        expect(("UNAVAILABLE", "DATA_LOSS", "CONNECTION_CLOSED"), stream.frame)
    assert s.snapshot(p, ship, after=first.tick + 2).tick == first.tick + 3


def send(s, p, body, headers, partial=None):
    uri = urlsplit(endpoint(p, "simulation", HTTP))
    if uri.scheme == "https":
        conn = http.client.HTTPSConnection(
            uri.hostname,
            uri.port,
            timeout=s.timeout,
            context=ssl.create_default_context(cafile=s.profile.get("ca_file")),
        )
    else:
        conn = http.client.HTTPConnection(uri.hostname, uri.port, timeout=s.timeout)
    path = uri.path.rstrip("/") + "/rpc/carbon.destiny.v1.SimulationService/ApplyCommand"
    try:
        conn.putrequest("POST", path)
        for k, v in {**s.identity("gameplay"), "Content-Length": str(len(body)), **headers}.items():
            conn.putheader(k, v)
        conn.endheaders()
        conn.send(body if partial is None else body[:partial])
        if partial is not None:
            conn.sock.shutdown(socket.SHUT_WR)
        response = conn.getresponse()
        return response.status, response.read()
    finally:
        conn.close()


def test_a_truncated_request_body_applies_no_command_and_a_retry_with_a_complete_body_can_succeed(s):
    p = s.place("public")
    req = s.spawn_request(p, 9)
    body = json.dumps(req).encode()
    try:
        status, _ = send(s, p, body, {"Content-Type": "application/json"}, len(body) - 8)
        assert 400 <= status < 500
    except (ConnectionResetError, http.client.RemoteDisconnected):
        pass
    assert not s.snapshot(p).records
    assert s.apply(p, req, binding=HTTP)["ball"]["ballId"] == "9"


def test_unsupported_content_or_wire_encoding_returns_a_client_error_without_changing_the_match(s):
    p = s.place("public")
    req = s.spawn_request(p, 10)
    payload = json.dumps(req).encode()
    headers = [
        {"Content-Type": "application/x-e2e-unsupported"},
        {"Content-Type": "application/json", "Content-Encoding": "e2e-unsupported"},
    ]
    for fields in headers:
        status, raw = send(s, p, payload, fields)
        if 200 <= status < 300:
            s.observe_result("ApplyCommand", req, json.loads(raw))
        assert 400 <= status < 500, f"server answered unsupported headers {fields} with HTTP {status}"
    assert not s.snapshot(p).records


def test_an_oversized_request_is_rejected_within_the_declared_budget_while_an_independent_client_can_still_play(
    s,
):
    p = s.place("public")
    payload = json.dumps(s.spawn_request(p, 709)).encode()
    limit = objective(s, "max_request_bytes", integer=True)
    assert len(payload) < limit
    body = payload + b" " * (limit + 1 - len(payload))
    heavy, light = parallel(
        lambda: timed(send, s, p, body, {"Content-Type": "application/json"}), lambda: timed(s.spawn, p, 711)
    )
    (status, _), elapsed = heavy
    assert status in (400, 413, 429) and elapsed <= objective(s, "request_reject_ms")
    assert light[1] <= objective(s, "command_latency_ms") and set(s.snapshot(p).records) == {
        refkey(light[0]["ball"])
    }


def test_a_multibyte_affinity_key_at_1024_utf8_bytes_is_accepted_and_one_exceeding_that_limit_is_rejected(s):
    key = "🛰" * 256
    assert len(key.encode()) == 1024
    assert s.place(key) == s.resolve(key)
    expect("INVALID_ARGUMENT", s.place, key + "x", "unbound")
    expect("NOT_FOUND", s.resolve, "unbound")


def test_an_affinity_containing_a_nul_character_is_rejected_without_accidentally_binding_its_prefix(s):
    expect("INVALID_ARGUMENT", s.place, "prefix\0suffix", "peer")
    for key in ("prefix", "peer"):
        expect("NOT_FOUND", s.resolve, key)


def test_two_affinities_that_differ_only_in_unicode_normalization_round_trip_as_distinct_opaque_keys(s):
    composed, decomposed = "équipe", "e\u0301quipe"
    a, b = s.place(composed), s.place(decomposed)
    assert a["authority"]["matchId"] != b["authority"]["matchId"]
    assert [s.resolve(k) for k in (composed, decomposed)] == [a, b]


def test_a_client_retry_policy_with_one_deadline_stops_at_that_deadline_when_connections_keep_dropping(s):
    p = s.place("public")
    req = s.spawn_request(p, 0)
    deadline = objective(s, "client_deadline_ms")
    slack = objective(s, "deadline_slack_ms")
    proxy = s.fixture(
        "one_shot_proxy",
        method="ApplyCommand",
        fault="drop_all_before_forward",
        upstream=endpoint(p, "simulation", GRPC),
        binding=GRPC,
    )
    with carbon(s) as c:
        start = time.monotonic()
        expect(
            "DEADLINE_EXCEEDED",
            c.op,
            "invoke_with_retry",
            method="ApplyCommand",
            request=req,
            uri=proxy["uri"],
            binding=GRPC,
            deadline_seconds=deadline / 1000,
        )
        elapsed = (time.monotonic() - start) * 1000
        assert deadline - slack <= elapsed <= deadline + slack
        counts = s.fixture("proxy_counts", proxy=proxy["id"])
        assert counts["connections"] >= 2 and counts["forwarded_requests"] == 0
        assert not s.snapshot(p).records


def test_a_player_reconnecting_with_a_supported_older_client_after_upgrade_can_resolve_steer_and_read_its_own_session(
    s,
):
    p = s.place("public")
    ship = s.spawn(p, 61, speedFraction=1)["ball"]
    with carbon(s, "previous_supported") as old:
        with old.watch(p, ship, GRPC) as prior:
            assert refkey(ship) in prior.frame().records
    with s.settings(service_release="upgrade_candidate"):
        with carbon(s, "previous_supported") as reconnected:
            route = reconnected.request(
                None, "ResolvePlacement", {"solarSystemId": s.system, "affinityKey": "public"}, GRPC
            )["placement"]
            assert route["authority"]["matchId"] == p["authority"]["matchId"]
            s.placements[p["authority"]["matchId"]] = route
            req = s.request(route, "control", {"subject": ship, "gotoDirection": {"z": 1}})
            r = reconnected.request(route, "ApplyCommand", req, GRPC)
            with reconnected.watch(route, ship, GRPC) as watch:
                observed = watch.frame().records[refkey(ship)]
                assert observed["mode"] == "BALL_MODE_GOTO" and observed["velocityMps"]["z"] > 0
            assert s.apply(route, req) == r


CASES = suite(list(globals().values()))
