"""Exercise all distributed roles from a real Blue process in a disposable Fleet."""

import base64
import concurrent.futures
import json
import os
import secrets
from contextlib import closing
from pathlib import Path

import blue
import destiny
from destiny_carbon import Client, GrpcTransport, HttpTransport, RpcError, configure_identity, run_standalone


def new_id():
    return base64.b64encode(secrets.token_bytes(16)).decode("ascii")


def expect_error(code, operation, *args):
    try:
        operation(*args)
    except RpcError as error:
        assert error.code == code, (error.code, code, str(error))
        return
    raise AssertionError(f"expected {code}")


def connect(binding, uri):
    transport = {"grpc": GrpcTransport, "http-protojson": HttpTransport}[binding]
    return Client(transport(uri))


def endpoints(placement, role, connector):
    targets = {entry["binding"]: entry["uri"] for entry in placement[role + "Endpoints"]}
    assert targets["grpc"] == placement[role + "Target"]
    return connector("grpc", targets["grpc"]), connector("http-protojson", targets["http-protojson"])


def frame(client, method, request):
    with closing(client.watch(method, request, timeout=20)) as stream:
        first = next(stream)
        assert first["header"].get("chunkIndex", 0) == 0
        assert first["header"]["finalChunk"]
        return first


def main(connector=connect):
    assert destiny.Ballpark().currentTime == 0 and blue is not None
    entries = json.loads(Path(os.environ["DESTINY_TEST_CREDENTIALS"]).read_text())
    credentials = {entry["principal"]: entry for entry in entries}

    def login(name):
        credential = credentials[name]
        configure_identity(credential.get("application_instance_uuid", "destiny-blue-integration"),
                           credential["authorization"])

    matcher = connector("grpc", os.getenv("DESTINY_MATCHMAKER_GRPC", "destiny-matchmaker:50051"))
    match_http = connector("http-protojson", os.getenv("DESTINY_MATCHMAKER_HTTP", "http://destiny-matchmaker:8080"))
    system = str(1_000_000_000 + secrets.randbelow(1_000_000_000))
    join = {"solarSystemId": system, "affinityKeys": ["public", "fleet"]}
    resolve = {"solarSystemId": system, "affinityKey": "fleet"}

    configure_identity("unknown-process", "invalid-test-value")
    expect_error("UNAUTHENTICATED", matcher.call, "PlaceTogether", join)
    expect_error("UNAUTHENTICATED", match_http.call, "ResolvePlacement", resolve)
    if credentials["gameplay"].get("application_instance_uuid"):
        configure_identity("another-process", credentials["gameplay"]["authorization"])
        expect_error("UNAUTHENTICATED", matcher.call, "PlaceTogether", join)
        expect_error("UNAUTHENTICATED", match_http.call, "ResolvePlacement", resolve)
    login("gameplay")
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        first = pool.submit(matcher.call, "PlaceTogether", join)
        second = pool.submit(matcher.call, "PlaceTogether", {**join, "affinityKeys": ["fleet", "escort"]})
        placement = first.result()["placement"]
        assert second.result()["placement"] == placement
    assert match_http.call("ResolvePlacement", resolve)["placement"] == placement

    simulation, sim_http = endpoints(placement, "simulation", connector)
    replication, rep_http = endpoints(placement, "replication", connector)
    authority = placement["authority"]
    assert authority["epoch"] == "1"
    expect_error("PERMISSION_DENIED", matcher.call, "RetireMatch", {"authority": authority})
    spawn = {"authority": authority, "commandId": new_id(), "spawn": {
        "affinityKey": "public", "objectId": "9007199254740993", "positionM": {},
        "velocityMps": {"x": 1.23456789012345}, "massKg": 101.25,
        "maxSpeedMps": 150, "radiusM": 3.5, "isFree": True, "isInteractive": True}}
    unbound = {**spawn, "commandId": new_id(), "spawn": {**spawn["spawn"], "affinityKey": "absent"}}
    expect_error("FAILED_PRECONDITION", simulation.call, "ApplyCommand", unbound)
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        futures = [pool.submit(simulation.call, "ApplyCommand", spawn) for _ in range(2)]
        receipt = futures[0].result()
        assert futures[1].result() == receipt
    ego = receipt["ball"]
    assert ego == {"ballId": "9007199254740993", "generation": "1"}
    expect_error("ALREADY_EXISTS", sim_http.call, "ApplyCommand",
                 {**spawn, "spawn": {**spawn["spawn"], "positionM": {"x": 11}}})

    other = {"authority": authority, "commandId": new_id(), "spawn": {
        "affinityKey": "escort", "objectId": "707", "positionM": {"x": 129},
        "radiusM": 1, "isGlobal": True, "isInteractive": True}}
    companion = sim_http.call("ApplyCommand", other)["ball"]

    def control(client, owner, ball, action):
        return client.call("ApplyCommand", {"authority": owner, "commandId": new_id(),
                                            "control": {"subject": ball, **action}})

    login("gateway")
    view = {"authority": authority, "ego": ego}
    visible = frame(rep_http, "WatchView", view)
    assert visible["header"]["authority"] == authority
    assert {state["ball"]["ballId"] for state in visible["upserts"]} == {ego["ballId"], companion["ballId"]}
    login("gameplay")
    control(simulation, authority, companion, {"cloak": {"mode": "CLOAK_MODE_GM"}})
    login("replicator")
    trusted = frame(simulation, "WatchBallpark", {"authority": authority})
    assert trusted["header"]["kind"] == "FRAME_KIND_SNAPSHOT"
    assert any(item["state"]["ball"] == companion and item["isCloaked"] for item in trusted["upserts"])
    login("gateway")
    filtered = frame(replication, "WatchView", view)
    assert [state["ball"] for state in filtered["upserts"]] == [ego]
    cursor = filtered["header"]["tick"]
    delta = frame(rep_http, "WatchView", {**view, "afterTick": cursor})
    assert delta["header"]["kind"] == "FRAME_KIND_DELTA" and int(delta["header"]["tick"]) == int(cursor) + 1
    expect_error("OUT_OF_RANGE", frame, replication, "WatchView", {**view, "afterTick": "18446744073709551615"})
    expect_error("PERMISSION_DENIED", frame, sim_http, "WatchBallpark", {"authority": authority})

    login("scheduler")
    expect_error("FAILED_PRECONDITION", match_http.call, "RetireMatch", {"authority": authority})
    moved = matcher.call("RelocateMatch", {"expectedAuthority": authority})["placement"]
    owner = moved["authority"]
    assert owner == {**authority, "epoch": "2"}
    assert moved["simulationTarget"] != placement["simulationTarget"]
    replacement, replacement_http = endpoints(moved, "simulation", connector)
    login("gameplay")
    assert matcher.call("ResolvePlacement", resolve)["placement"] == moved
    expect_error("FAILED_PRECONDITION", replacement.call, "ApplyCommand", spawn)
    assert replacement_http.call("ApplyCommand", {**spawn, "authority": owner}) == receipt
    login("gateway")
    assert frame(replication, "WatchView", {"authority": owner, "ego": ego})["upserts"][0]["ball"] == ego
    expect_error("FAILED_PRECONDITION", frame, rep_http, "WatchView", view)
    expect_error("OUT_OF_RANGE", frame, rep_http, "WatchView", {"authority": owner, "ego": ego, "afterTick": "0"})
    login("gameplay")
    control(replacement, owner, companion, {"remove": {}})
    control(replacement, owner, ego, {"remove": {}})
    respawn = replacement_http.call("ApplyCommand", {**spawn, "authority": owner, "commandId": new_id()})
    assert respawn["ball"] == {**ego, "generation": "2"}
    expect_error("NOT_FOUND", control, replacement_http, owner, ego, {"stop": {}})
    control(replacement, owner, respawn["ball"], {"remove": {}})
    login("scheduler")
    assert match_http.call("RetireMatch", {"authority": owner}) == {}
    assert matcher.call("RetireMatch", {"authority": owner}) == {}
    login("gameplay")
    expect_error("NOT_FOUND", matcher.call, "ResolvePlacement", resolve)
    print("PASS: Blue gRPC and HTTP clients, affinity placement, native simulation, visibility, "
          "stream resume, fenced recovery, receipt replay, generation reuse and retirement.", flush=True)


if __name__ == "__main__":
    run_standalone(main)
