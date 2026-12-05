import base64
import math
from pathlib import Path
import ssl
from urllib.parse import urlsplit

from .client import GRPC, HTTP, SNAP, endpoint, expect, refkey, suite, vector
from .transport import http_call


OLD = str(Path(__file__).with_name("legacy_v1.proto"))


def both(p, s, ego):
    a = s.snapshot(p, ego, binding=HTTP)
    with s.watch(p, ego, binding=GRPC) as stream:
        b = stream.frame()
    # Fixed fixtures permit the two snapshots to acquire different committed ticks.
    assert a.install() == b.install() and a.header["authority"] == b.header["authority"] == p["authority"]
    return a.install()


def test_each_advertised_simulation_and_replication_binding_reaches_the_match_reported_by_the_matchmaker(s):
    p = s.place("public")
    for role in ("simulation", "replication"):
        assert {e["binding"] for e in p[role + "Endpoints"]} >= {HTTP, GRPC}
        assert endpoint(p, role, GRPC) == p[role + "Target"]
    for i, binding in enumerate((HTTP, GRPC), 1):
        ship = s.spawn(p, i, binding=binding)["ball"]
        assert refkey(ship) in s.snapshot(p, ship, binding=binding).records


def test_custom_service_ports_and_ipv6_origins_from_placement_accept_real_commands_and_watch_requests(s):
    with s.settings(
        address_family="ipv6", service_ports={"simulation": 28081, "replication": 28080, "grpc": 25051}
    ):
        p = s.place("public")
        for role, expected_port in (("simulation", 28081), ("replication", 28080)):
            for binding in (HTTP, GRPC):
                uri = endpoint(p, role, binding)
                parts = urlsplit(uri if "://" in uri else "//" + uri)
                assert ":" in parts.hostname and parts.port == (expected_port if binding == HTTP else 25051)
        for i, binding in enumerate((GRPC, HTTP), 1):
            ship = s.spawn(p, i, binding=binding)["ball"]
            assert refkey(ship) in s.snapshot(p, ship, binding=binding).records


def test_legacy_v1_clients_using_only_the_original_targets_can_place_spawn_and_observe_against_an_extended_server(
    s,
):
    p = s.place("public", binding=GRPC, root=OLD)
    assert "simulationEndpoints" not in p and "replicationEndpoints" not in p
    try:
        req = s.spawn_request(p, 414, isFree=False)
        ship = s.apply(p, req, binding=GRPC, root=OLD)["ball"]
        f = s.snapshot(p, ship, binding=GRPC, root=OLD)
        assert f.records[refkey(ship)]["ball"] == ship and f.header["kind"] == SNAP
    finally:
        s.place("public")


def test_a_new_client_can_fall_back_to_the_legacy_target_and_finish_a_session_when_a_v1_server_omits_binding_discovery(
    s,
):
    with s.settings(advertisement="legacy_v1"):
        p = s.place("public", binding=GRPC)
        assert not p.get("simulationEndpoints") and not p.get("replicationEndpoints")
        ship = s.spawn(p, 17, binding=GRPC)["ball"]
        s.control(p, ship, binding=GRPC, stop={})
        assert s.snapshot(p, ship, binding=GRPC).records[refkey(ship)]["mode"] == "BALL_MODE_STOP"
        s.control(p, ship, binding=GRPC, remove={})
        s.retire(p, binding=GRPC)


def test_an_unknown_advertised_binding_does_not_prevent_a_client_from_using_a_supported_binding(s):
    with s.settings(additional_binding={"binding": "future-wire", "uri": "future://example.invalid"}):
        p = s.place("public")
        for role in ("simulation", "replication"):
            assert "future-wire" in {e["binding"] for e in p[role + "Endpoints"]}
        ship = s.spawn(p, 7)["ball"]
        assert refkey(ship) in s.snapshot(p, ship).records


def test_the_same_authorized_request_over_binary_rpc_and_http_json_returns_the_same_logical_result_and_status(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p)
    a, b = [s.apply(p, req, binding=k) for k in (GRPC, HTTP)]
    assert a == b
    for binding in (GRPC, HTTP):
        changed = {**req, "spawn": {**req["spawn"], "objectId": "4"}}
        expect("ALREADY_EXISTS", s.apply, p, changed, binding=binding)


def test_a_spawn_committed_over_binary_rpc_is_retrievable_over_http_json_with_the_original_command_id_and_tick(
    s,
):
    p = s.place("public", binding=GRPC)
    req = s.spawn_request(p, 0)
    r = s.apply(p, req, binding=GRPC)
    assert s.apply(p, req, binding=HTTP) == r
    assert refkey(r["ball"]) in s.at(p, r["committedTick"], binding=HTTP).records


def test_both_bindings_deliver_the_same_complete_snapshot_and_resumed_deltas_to_the_same_observer(s):
    p = s.place("public")
    ego = s.spawn(p, 1, isFree=False)["ball"]
    assert refkey(ego) in both(p, s, ego)
    cursor = s.snapshot(p, ego).tick
    end = s.spawn(p, 2, isGlobal=True, velocityMps={"x": 20})
    with s.watch(p, ego, after=cursor, binding=HTTP) as a, s.watch(p, ego, after=cursor, binding=GRPC) as b:
        while a.last < int(end["committedTick"]) + 2:
            assert a.frame() == b.frame()


def test_binary_and_json_clients_preserve_distinct_adjacent_ball_ids_above_the_exact_integer_range_of_binary64(
    s,
):
    p = s.place("public")
    start = (1 << 53) + 1
    for offset, binding in enumerate((GRPC, HTTP)):
        r = s.spawn(p, start + offset, isFree=False, isGlobal=True, binding=binding)
        assert r["ball"]["ballId"] == str(start + offset)
    for binding in (GRPC, HTTP):
        assert set(s.snapshot(p, binding=binding).records) == {(start, 1), (start + 1, 1)}


def test_decimal_string_ids_and_ticks_round_trip_at_supported_signed_and_unsigned_wire_boundaries_without_wrapping(
    s,
):
    p = s.place("public")
    highest, lowest = (1 << 63) - 1, -(1 << 63)
    for binding in (HTTP, GRPC):
        req = s.spawn_request(p, highest)
        r = s.apply(p, req, binding=binding)
        assert r["ball"]["ballId"] == str(highest) and s.apply(p, req, binding=binding) == r
        private = s.spawn(p, lowest, binding=binding)["ball"]
        assert refkey(private)[0] < -1073741824
        expect("OUT_OF_RANGE", s.snapshot, p, after=(1 << 64) - 1, binding=binding)
        s.control(p, r["ball"], remove={}, binding=binding)
    with s.watch(p, after="0") as stream:
        assert stream.frame().tick == 1


def test_an_out_of_range_integer_or_fractional_object_id_is_rejected_without_selecting_a_different_ball(s):
    p = s.place("public")
    for v in (str(1 << 63), str(-(1 << 63) - 1), "111.5", 111.5):
        req = s.spawn_request(p, 11)
        req["spawn"]["objectId"] = v
        expect("INVALID_ARGUMENT", s.apply, p, req, binding=HTTP)
    assert not s.snapshot(p).records


def test_http_json_preserves_negative_nonitem_ids_and_base64_command_ids_containing_zero_and_high_bit_bytes(
    s,
):
    p = s.place("public")
    raw = bytes([0, 0xFF, 0x80, 0xFE]) * 4
    req = s.spawn_request(p, 0, cid=base64.b64encode(raw).decode())
    r = s.apply(p, req, binding=HTTP)
    assert base64.b64decode(r["commandId"], validate=True) == raw and refkey(r["ball"])[0] < 0
    assert s.control(p, r["ball"], stop={}, binding=HTTP)["ball"] == r["ball"]


def test_malformed_base64_or_an_incomplete_request_returns_a_client_error_and_the_next_well_formed_request_succeeds(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p)
    for bad in ({**req, "commandId": "%broken%"}, {}, b'{"authority":'):
        e = expect(("INVALID_ARGUMENT", "HTTP_400", "HTTP_422"), s.apply, p, bad, binding=HTTP)
        assert 400 <= e.status < 500
    assert not s.snapshot(p).records and s.apply(p, req, binding=HTTP)["ball"]["ballId"] == "1"


def test_conflicting_command_alternatives_in_a_json_request_cannot_commit_two_actions_or_return_a_success_receipt(
    s,
):
    p = s.place("public")
    ball = s.spawn(p)["ball"]
    req = {**s.spawn_request(p, 2), "control": {"subject": ball, "remove": {}}}
    expect("INVALID_ARGUMENT", s.apply, p, req, binding=HTTP)
    assert set(s.snapshot(p).records) == {refkey(ball)}


def test_an_unknown_control_action_or_enum_value_cannot_fall_back_to_stop_or_normal_cloak(s):
    p = s.place("public")
    ship = s.spawn(p, 1, speedFraction=1)["ball"]
    s.control(p, ship, gotoDirection={"x": 1})
    for action in ({"futureBrake": {}}, {"cloak": {"mode": 299}}):
        expect("INVALID_ARGUMENT", s.control, p, ship, **action, binding=HTTP)
    rec = s.snapshot(p).records[refkey(ship)]
    assert rec["state"]["mode"] == "BALL_MODE_GOTO" and not rec.get("isCloaked", False)


def test_a_legacy_binary_client_can_read_known_state_fields_from_frames_carrying_new_additive_fields(s):
    with s.settings(dynamical_orientation=True):
        p = s.place("public")
        ship = s.spawn(p, 7, isFree=False, positionM={"z": 567.5})["ball"]
        known = s.snapshot(p, ship, binding=GRPC, root=OLD).records[refkey(ship)]
        extended = s.snapshot(p, ship, binding=GRPC).records[refkey(ship)]
        assert "orientation" in extended and "orientation" not in known
        assert known == {k: extended[k] for k in known}
        assert known["ball"] == ship and vector(known["positionM"]) == (0, 0, 567.5)


def test_a_legacy_client_faced_with_an_unsupported_movement_mode_does_not_render_it_as_a_different_known_mode(
    s,
):
    p = s.place("public")
    ship, target = [s.spawn(p, i, positionM={"x": i * 20})["ball"] for i in (1, 2)]
    r = s.control(p, ship, orbit={"target": target})
    new = s.at(p, r["committedTick"], ship, binding=GRPC).records[refkey(ship)]
    old = s.at(p, r["committedTick"], ship, binding=GRPC, root=OLD).records[refkey(ship)]
    assert new["mode"] == "BALL_MODE_ORBIT" and old["mode"] == 5


def test_observer_positions_and_velocities_preserve_double_precision_at_astronomical_coordinates_across_both_bindings(
    s,
):
    p = s.place("public")
    pos = 1_000_000_000_000.125
    ego = s.spawn(p, 1, positionM={"x": pos, "y": 123.00000004}, isFree=False)["ball"]
    for binding in (HTTP, GRPC):
        fixed = s.snapshot(p, ego, binding=binding).records[refkey(ego)]["positionM"]
        assert vector(fixed) == (pos, 123.00000004, 0)
    moving = s.spawn(
        p,
        2,
        positionM={"x": pos, "y": 123.00000004},
        velocityMps={"z": 1.23456789012345},
        isGlobal=True,
        massKg=1e15,
    )
    tick = moving["committedTick"]
    states = [s.at(p, tick, ego, binding=k).records[refkey(moving["ball"])] for k in (HTTP, GRPC)]
    assert states[0] == states[1]
    x, y, _ = vector(states[0]["positionM"])
    assert abs(x - pos) <= 2 * math.ulp(pos) and abs(y - 123.00000004) <= 2 * math.ulp(123.00000004)
    import struct

    speed = vector(states[0]["velocityMps"])[2]
    assert 0 < speed <= 1.23456789012345 and struct.unpack("f", struct.pack("f", speed))[0] != speed


def test_a_missing_orientation_is_distinct_from_an_identity_rotation_and_zero_angular_velocity_on_both_bindings(
    s,
):
    for enabled in (False, True):
        with s.settings(dynamical_orientation=enabled):
            key = "dynamic" if enabled else "static"
            p = s.place(key)
            ship = s.spawn(p, 13, key, isFree=False)["ball"]
            for binding in (HTTP, GRPC):
                record = s.snapshot(p, ship, binding=binding).records[refkey(ship)]
                assert ("orientation" in record) == ("angularVelocityRadS" in record) == enabled
                if enabled:
                    assert vector(record["orientation"]) == (0, 0, 0) and abs(record["orientation"]["w"]) == 1
                    assert vector(record["angularVelocityRadS"]) == (0, 0, 0)


def test_movement_modes_in_observations_match_the_performed_actions_even_when_wire_and_local_enum_ordinals_differ(
    s,
):
    p = s.place("public")
    ship, target = [s.spawn(p, i, positionM={"x": 50 * i})["ball"] for i in (1, 2)]
    commands = [
        ({"gotoDirection": {"x": 1}}, "GOTO"),
        ({"follow": {"target": target}}, "FOLLOW"),
        ({"orbit": {"target": target}}, "ORBIT"),
        ({"stop": {}}, "STOP"),
    ]
    for command, mode in commands:
        r = s.control(p, ship, **command)
        for binding in (GRPC, HTTP):
            frame = s.at(p, r["committedTick"], ship, binding=binding)
            assert frame.records[refkey(ship)]["mode"] == "BALL_MODE_" + mode


def test_an_http_client_reassembles_records_split_across_reads_and_separates_multiple_records_in_one_read(s):
    p = s.place("public")
    with s.watch(p, binding=HTTP, read_size=3) as fragmented:
        a = fragmented.frame()
        b, c = fragmented.frame(), fragmented.frame()
    proxy = s.fixture(
        "one_shot_proxy",
        method="WatchBallpark",
        fault="coalesce_first_two_records",
        binding=HTTP,
        upstream=endpoint(p, "simulation", HTTP),
    )
    reads = []
    with s.watch(p, after=a.tick, binding=HTTP, uri=proxy["uri"], on_read=reads.append) as coalesced:
        assert [coalesced.frame(), coalesced.frame()] == [b, c]
    assert any(part.count(b"\n") >= 2 for part in reads), "two records never arrived in the same client read"
    assert c.tick == b.tick + 1 == a.tick + 2


def test_a_stream_error_after_an_http_success_header_is_delivered_as_an_error_and_never_as_a_world_update(s):
    p = s.place("public")
    with s.watch(p, after=(1 << 64) - 1, binding=HTTP) as feed:
        e = expect("OUT_OF_RANGE", feed.frame)
        assert e.status == 200 and feed.last == (1 << 64) - 1
    assert s.snapshot(p).header["kind"] == SNAP


def test_a_closed_binary_or_http_watch_stops_delivering_observations_and_leaves_the_next_subscription_usable(
    s,
):
    p = s.place("public")
    for binding in (HTTP, GRPC):
        proxy = s.fixture(
            "one_shot_proxy",
            method="WatchBallpark",
            fault="observe_close",
            binding=binding,
            upstream=endpoint(p, "simulation", binding),
        )
        with s.watch(p, binding=binding, uri=proxy["uri"]) as old:
            first = old.frame()
        s.fixture("await_disconnect", proxy=proxy["id"])
        try:
            old.chunk()
        except StopIteration:
            pass
        else:
            raise AssertionError("closed watch returned another message")
        assert s.snapshot(p, after=first.tick, binding=binding).tick == first.tick + 1


def test_a_client_with_a_slow_remote_call_keeps_processing_an_independent_local_game_session_and_receives_the_original_result(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 314)
    proxy = s.fixture(
        "one_shot_proxy",
        method="ApplyCommand",
        fault="hold_reply",
        upstream=endpoint(p, "simulation", GRPC),
        binding=GRPC,
    )
    client = s.fixture("open_game_client")
    pending = s.fixture("client_submit", client=client, uri=proxy["uri"], method="ApplyCommand", request=req)
    try:
        captured = s.fixture("captured_reply", proxy=proxy["id"])
        before = s.fixture("client_local_state", client=client)
        s.fixture("client_local_input", client=client, direction={"x": 1})
        after = s.fixture("client_local_state", client=client)
        assert after["tick"] > before["tick"] and after["position_m"][0] > before["position_m"][0]
    finally:
        s.fixture("release_proxy", proxy=proxy["id"])
    assert s.fixture("client_result", client=client, pending=pending) == captured == s.apply(p, req)


def test_a_tls_client_rejects_an_untrusted_or_wrong_server_identity_before_sending_its_game_credential(s):
    p = s.place("public")
    for fault in ("untrusted_certificate", "wrong_dns_identity"):
        proxy = s.fixture(
            "one_shot_proxy",
            method="ApplyCommand",
            fault=fault,
            binding=HTTP,
            upstream=endpoint(p, "simulation", HTTP),
        )
        assert proxy["uri"].startswith("https://")
        who = s.identity("gameplay")
        try:
            http_call(
                proxy["uri"],
                "ApplyCommand",
                s.spawn_request(p, 9),
                who,
                s.timeout,
                cafile=proxy.get("ca_file", s.profile.get("ca_file")),
            )
        except ssl.SSLCertVerificationError:
            pass
        else:
            raise AssertionError("TLS peer identity verification failed open")
        evidence = s.fixture("proxy_counts", proxy=proxy["id"])
        assert evidence["connections"] >= 1 and evidence["http_requests"] == 0
    assert not s.snapshot(p).records and s.spawn(p, 9)["ball"]["ballId"] == "9"


def test_switching_from_the_old_to_the_new_endpoint_after_relocation_keeps_the_logical_match_and_original_command_receipts(
    s,
):
    old = s.place("public")
    req = s.spawn_request(old, 0)
    original = s.apply(old, req, binding=GRPC)
    moved = s.move(old)
    assert moved["authority"]["matchId"] == old["authority"]["matchId"]
    assert endpoint(old, "simulation", HTTP) != endpoint(moved, "simulation", HTTP)
    assert s.apply(moved, {**req, "authority": moved["authority"]}, binding=HTTP) == original
    assert refkey(original["ball"]) in s.snapshot(moved).records


CASES = suite(list(globals().values()))
