import secrets
import ssl
import urllib.error
import urllib.request

from .client import GRPC, HTTP, RpcError, endpoint, expect, refkey, suite


def bad_identity():
    return {"authorization": "invalid-" + secrets.token_hex(12), "application_instance_uuid": "e2e"}


def methods(s, p, ego):
    a = p["authority"]
    return {
        "PlaceTogether": {"solarSystemId": s.system, "affinityKeys": ["denied"]},
        "ResolvePlacement": {"solarSystemId": s.system, "affinityKey": "public"},
        "RelocateMatch": {"expectedAuthority": a},
        "RetireMatch": {"authority": a},
        "ApplyCommand": s.spawn_request(p, 73),
        "WatchView": {"authority": a, "ego": ego},
        "WatchBallpark": {"authority": a},
    }


def read(s, p, method, body, who, binding=HTTP, **opts):
    val = s.call(p, method, body, binding=binding, identity=who, **opts)
    if method.startswith("Watch"):
        with val:
            return val.chunk()
    return val


def open_session(s, p, ego):
    return s.fixture("open_session", authority=p["authority"], ego=ego)


def session_watch(s, p, session, ego, binding=HTTP, after=None):
    return s.watch(
        p,
        ego,
        after,
        binding=binding,
        identity=session["metadata"],
        uri=session["replication_endpoints"][binding],
    )


def private_frame(s, p, session, ego, binding=HTTP, after=None):
    with session_watch(s, p, session, ego, binding, after) as feed:
        return feed.frame()


def denied_until(feed, tick):
    try:
        while feed.last < int(tick):
            f = feed.frame()
            assert f.tick < int(tick), "revoked stream exposed post-revocation movement"
    except RpcError as e:
        assert e.code in {"PERMISSION_DENIED", "UNAUTHENTICATED", "NOT_FOUND"}
    except StopIteration:
        return


def test_missing_or_invalid_credentials_on_each_serving_method_return_unauthenticated_without_command_or_placement_effects(
    s,
):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    for who in ({}, bad_identity()):
        for method, body in methods(s, p, ego).items():
            expect("UNAUTHENTICATED", read, s, p, method, body, who)
    assert set(s.snapshot(p).records) == {refkey(ego)} and s.resolve("public") == p
    expect("NOT_FOUND", s.resolve, "denied")


def test_a_valid_token_with_the_wrong_bound_application_identity_is_rejected_on_both_public_bindings(s):
    who = {**s.identity("bound_gameplay"), "application_instance_uuid": "mismatch-" + secrets.token_hex(8)}
    for binding in (HTTP, GRPC):
        expect("UNAUTHENTICATED", s.place, "bound", identity=who, binding=binding)
    expect("NOT_FOUND", s.resolve, "bound")


def test_an_identity_bound_token_without_its_application_identity_cannot_obtain_a_route_command_or_view(s):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    who = {"authorization": s.identity("bound_gameplay")["authorization"]}
    reqs = methods(s, p, ego)
    for method in ("ResolvePlacement", "ApplyCommand", "WatchView"):
        expect("UNAUTHENTICATED", read, s, p, method, reqs[method], who)
    assert set(s.snapshot(p).records) == {refkey(ego)}


def test_a_caller_without_placement_permission_cannot_bind_a_new_key_through_an_existing_match(s):
    route = s.place("bound")
    expect("PERMISSION_DENIED", s.place, "bound", "unknown", identity="resolver")
    expect("NOT_FOUND", s.resolve, "unknown")
    assert s.resolve("bound") == route


def test_a_resolve_only_caller_can_read_an_existing_route_but_cannot_create_bindings_or_submit_commands(s):
    p = s.place("public")
    assert s.resolve("public", identity="resolver") == p
    expect("PERMISSION_DENIED", s.place, "new", identity="resolver")
    expect("PERMISSION_DENIED", s.spawn, p, 1, identity="resolver")
    assert not s.snapshot(p).records


def test_a_gameplay_caller_without_scheduler_permission_cannot_relocate_or_retire_an_empty_or_live_match(s):
    p = s.place("public")
    for live in (False, True):
        if live:
            s.spawn(p, 1)
        for op in (s.move, s.retire):
            expect("PERMISSION_DENIED", op, p, identity="gameplay")
        assert s.resolve("public") == p


def test_a_scheduler_without_command_permission_cannot_spawn_or_control_balls_using_a_known_current_authority(
    s,
):
    p = s.place("public")
    ball = s.spawn(p)["ball"]
    expect("PERMISSION_DENIED", s.spawn, p, 2, identity="scheduler")
    expect("PERMISSION_DENIED", s.control, p, ball, remove={}, identity="scheduler")
    assert set(s.snapshot(p).records) == {refkey(ball)}


def test_a_view_only_gateway_cannot_use_the_trusted_feed_to_discover_cloaked_or_out_of_range_balls(s):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    hidden = s.spawn(p, 2, isGlobal=True)["ball"]
    remote = s.spawn(p, 3, positionM={"x": 1e10})["ball"]
    s.control(p, hidden, cloak={"mode": "CLOAK_MODE_GM"})
    assert set(s.snapshot(p, ego, identity="gateway").records) == {refkey(ego)}
    expect("PERMISSION_DENIED", s.snapshot, p, identity="gateway")
    assert {refkey(hidden), refkey(remote)} <= s.snapshot(p).records.keys()


def test_a_trusted_feed_reader_without_command_permission_cannot_change_any_observed_ball(s):
    p = s.place("public")
    ball = s.spawn(p)["ball"]
    observed = s.snapshot(p, identity="replicator").records[refkey(ball)]["state"]["ball"]
    expect("PERMISSION_DENIED", s.control, p, observed, remove={}, identity="replicator")
    assert refkey(observed) in s.snapshot(p).records


def test_a_denied_command_cannot_reserve_its_command_id_or_change_the_outcome_of_a_later_authorized_request(
    s,
):
    p = s.place("public")
    req = s.spawn_request(p, 43)
    expect("PERMISSION_DENIED", s.apply, p, req, identity="gateway")
    assert not s.snapshot(p).records
    r = s.apply(p, req)
    assert r == s.apply(p, req) and set(s.snapshot(p).records) == {(43, 1)}


def test_invalid_credentials_return_the_same_authentication_outcome_for_existing_and_nonexistent_match_and_ego_ids(
    s,
):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    who = bad_identity()
    seen = []
    for mid in (p["authority"]["matchId"], secrets.token_hex(16)):
        for bid in (ego["ballId"], "457"):
            body = {"authority": {**p["authority"], "matchId": mid}, "ego": {**ego, "ballId": bid}}
            seen.append(expect("UNAUTHENTICATED", read, s, p, "WatchView", body, who).message)
    assert len(set(seen)) == 1


def test_a_session_can_subscribe_to_its_authorized_ego_but_cannot_select_another_players_ego_in_the_same_match(
    s,
):
    p = s.place("public")
    a, b = [s.spawn(p, i)["ball"] for i in (1, 2)]
    sa, sb = open_session(s, p, a), open_session(s, p, b)
    assert refkey(a) in private_frame(s, p, sa, a).records and refkey(b) in private_frame(s, p, sb, b).records
    expect("PERMISSION_DENIED", private_frame, s, p, sa, b)
    expect("PERMISSION_DENIED", private_frame, s, p, sb, a)


def test_a_logged_out_session_cannot_open_another_view_or_continue_receiving_new_private_positions(s):
    p = s.place("public")
    a = s.spawn(p, 1, speedFraction=1)["ball"]
    session = open_session(s, p, a)
    with session_watch(s, p, session, a) as stream:
        stream.frame()
        s.fixture("logout", session=session["id"])
        r = s.control(p, a, gotoDirection={"x": 1})
        denied_until(stream, r["committedTick"])
    expect(("UNAUTHENTICATED", "PERMISSION_DENIED"), private_frame, s, p, session, a)


def test_transferring_control_of_a_ship_between_sessions_ends_the_old_sessions_view_before_disclosing_the_new_owners_movements(
    s,
):
    p = s.place("public")
    a, b = [s.spawn(p, i, speedFraction=1)["ball"] for i in (1, 2)]
    old, new = open_session(s, p, a), open_session(s, p, b)
    with session_watch(s, p, old, a) as stream:
        stream.frame()
        s.fixture("transfer_ego", source=old["id"], destination=new["id"], authority=p["authority"], ego=a)
        r = s.control(p, a, gotoDirection={"z": 1})
        denied_until(stream, r["committedTick"])
    assert private_frame(s, p, new, a).records[refkey(a)]["mode"] == "BALL_MODE_GOTO"
    expect(("UNAUTHENTICATED", "PERMISSION_DENIED"), private_frame, s, p, old, a)


def test_reusing_a_destroyed_ego_id_does_not_transfer_an_old_sessions_view_authorization_to_the_new_generation(
    s,
):
    p = s.place("public")
    old = s.spawn(p)["ball"]
    session = open_session(s, p, old)
    s.control(p, old, remove={})
    new = s.spawn(p)["ball"]
    assert old != new
    expect(("PERMISSION_DENIED", "UNAUTHENTICATED"), private_frame, s, p, session, new)
    assert refkey(new) in private_frame(s, p, open_session(s, p, new), new).records


def test_a_cursor_from_another_sessions_watch_cannot_be_used_to_retrieve_that_egos_history(s):
    p = s.place("public")
    a, b = [s.spawn(p, i)["ball"] for i in (1, 2)]
    sa, sb = open_session(s, p, a), open_session(s, p, b)
    cursor = private_frame(s, p, sb, b).tick
    s.control(p, b, gotoDirection={"y": 1})
    expect("PERMISSION_DENIED", private_frame, s, p, sa, b, after=cursor)
    assert private_frame(s, p, sb, b, after=cursor).tick == cursor + 1


def test_reconnecting_on_another_binding_after_session_revocation_does_not_restore_access(s):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    session = open_session(s, p, ego)
    tick = private_frame(s, p, session, ego, HTTP).tick
    s.fixture("logout", session=session["id"])
    expect(("PERMISSION_DENIED", "UNAUTHENTICATED"), private_frame, s, p, session, ego, GRPC, tick)


def test_credential_rotation_keeps_the_same_principals_existing_receipts_accessible_to_its_replacement_credential(
    s,
):
    cred = s.fixture("issue_credential", capabilities=["command"])
    p = s.place("public")
    req = s.spawn_request(p, 0)
    r = s.apply(p, req, identity=cred["metadata"])
    replacement = s.fixture("rotate_credential", credential=cred["id"])
    assert s.apply(p, req, identity=replacement["metadata"]) == r
    assert set(s.snapshot(p).records) == {refkey(r["ball"])}


def test_after_revocation_takes_effect_the_old_credential_cannot_replay_a_cached_receipt_or_reopen_a_trusted_feed(
    s,
):
    cred = s.fixture("issue_credential", capabilities=["command", "watch_all"])
    p = s.place("public")
    req = s.spawn_request(p, 0)
    r = s.apply(p, req, identity=cred["metadata"])
    assert refkey(r["ball"]) in s.snapshot(p, identity=cred["metadata"]).records
    s.fixture("revoke_credential", credential=cred["id"])
    expect("UNAUTHENTICATED", s.apply, p, req, identity=cred["metadata"])
    expect("UNAUTHENTICATED", s.snapshot, p, identity=cred["metadata"])


def test_one_principal_cannot_obtain_another_principals_receipt_by_replaying_its_command_id(s):
    p = s.place("public")
    req = s.spawn_request(p, 442)
    original = s.apply(p, req)
    expect("ALREADY_EXISTS", s.apply, p, req, identity="gameplay2")
    assert s.apply(p, req) == original and len(s.snapshot(p).records) == 1


def raw_endpoint(s, url, method="GET", body=None, headers=None):
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    context = ssl.create_default_context(cafile=s.profile.get("ca_file"))
    try:
        response = urllib.request.urlopen(req, timeout=s.timeout, context=context)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        return response.status, response.read()


def test_authorization_errors_and_public_health_responses_never_echo_supplied_credentials_or_hidden_ball_state(
    s,
):
    p = s.place("public")
    marker = 812349037615
    ship = s.spawn(p, marker, positionM={"x": 7654321.125})["ball"]
    s.control(p, ship, cloak={"mode": "CLOAK_MODE_GM"})
    who = bad_identity()
    error = expect("UNAUTHENTICATED", s.snapshot, p, identity=who, binding=HTTP)
    assert error.status == 401 and error.raw is not None
    for origin in [
        s.profile["matchmaker"][HTTP],
        endpoint(p, "simulation", HTTP),
        endpoint(p, "replication", HTTP),
    ]:
        status, body = raw_endpoint(s, origin.rstrip("/") + "/readyz", headers=who)
        assert 200 <= status < 300
        for secret in (who["authorization"], str(marker), "7654321.125"):
            assert secret.encode() not in error.raw and secret.encode() not in body


def test_serving_endpoints_reject_shadow_clock_controls_and_live_matches_continue_on_their_own_clock(s):
    p = s.place("public")
    with s.watch(p) as feed:
        first = feed.frame()
        for uri in [
            s.profile["matchmaker"][HTTP],
            endpoint(p, "simulation", HTTP),
            endpoint(p, "replication", HTTP),
        ]:
            code, _ = raw_endpoint(
                s,
                uri.rstrip("/") + "/shadow/v1/step",
                "POST",
                b'{"advance":999999}',
                {"Content-Type": "application/json", **s.identity("gameplay")},
            )
            assert code in (403, 404, 405)
        assert feed.frame().tick == first.tick + 1 and feed.frame().tick == first.tick + 2


def test_a_caller_in_the_shadow_environment_cannot_resolve_mutate_or_observe_a_production_match_using_its_test_credentials(
    s,
):
    p = s.place("public")
    ego = s.spawn(p)["ball"]
    # The profile designates a disposable serving deployment with production isolation policy.
    who = s.identity("shadow")
    for method in ("ResolvePlacement", "ApplyCommand", "WatchView", "WatchBallpark"):
        expect(("UNAUTHENTICATED", "PERMISSION_DENIED"), read, s, p, method, methods(s, p, ego)[method], who)
    assert set(s.snapshot(p).records) == {refkey(ego)}


CASES = suite(list(globals().values()))
