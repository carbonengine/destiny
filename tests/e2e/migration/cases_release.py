"""Exercise a disposable release workflow, its artifact store, registry and serving canary."""

import base64
import json
import re
import uuid

from runtime import RemoteError, Unavailable
from serving.client import Serving, refkey

from .support import check_seal, digest


ROLES = {"matchmaker", "simulation", "replication"}
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")


def api(ctx, op, **args):
    try:
        return ctx.call("release", op, **args)
    except RemoteError as error:
        if error.code == "INSTRUMENT_UNAVAILABLE":
            raise Unavailable(error.message) from error
        raise


def artifacts(ctx, attempt, name):
    raw = api(ctx, "artifact", attempt=attempt, name=name)
    return base64.b64decode(raw, validate=True) if raw is not None else None


def serving(ctx, placement=None):
    # These are observed container imageIDs, not tags in desired Kubernetes manifests.
    actual = api(ctx, "running_images", placement=placement)
    assert set(actual) == ROLES
    result = {}
    for role, images in actual.items():
        assert images and all(DIGEST.fullmatch(image) for image in images), (role, images)
        result[role] = frozenset(images)
    return result


def release(ctx):
    lab = api(ctx, "inventory")
    approved = base64.b64decode(api(ctx, "capture", source=lab["approved_run"]), validate=True)
    check_seal(approved, "live")
    assert digest(approved) == lab["approved_capture_sha256"]
    before = serving(ctx)
    return lab, before


def dispatch(ctx, lab, *, revision=None, actor="maintainer", pause=None, **inputs):
    default = {"promote_canary": True, "capture_run_id": lab["approved_run"],
               "capture_sha256": lab["approved_capture_sha256"]}
    attempt = api(ctx, "dispatch", revision=revision or lab["revision"], actor=actor,
                  inputs={**default, **inputs}, pause_before=pause)
    assert isinstance(attempt, str) and attempt
    if pause:
        checkpoint = api(ctx, "await_pause", attempt=attempt, stage=pause)
        assert checkpoint["attempt"] == attempt and checkpoint["stage"] == pause
    return attempt


def finish(ctx, attempt):
    log = api(ctx, "await_run", attempt=attempt)
    assert log["attempt"] == attempt and isinstance(log["steps"], dict)
    return log


def refused(ctx, attempt, old, stages=()):
    log = finish(ctx, attempt)
    assert log["steps"].get("promote") in {None, "skipped", "failure", "cancelled"}, log["steps"]
    assert log["conclusion"] in {"failure", "cancelled", "denied", "skipped"}, log["conclusion"]
    if stages:
        assert any(log["steps"].get(stage) in {"failure", "denied", "cancelled"} for stage in stages), (
            f"release did not fail at any of {stages}", log["steps"])
    assert serving(ctx) == old, "serving role content changed after failed promotion"
    events = api(ctx, "deployments", attempt=attempt)
    assert not [e for e in events if e["state"] == "active"], events
    return log


def resumed(ctx, attempt):
    api(ctx, "resume", attempt=attempt)
    return attempt


def promote(ctx, lab):
    attempt = dispatch(ctx, lab)
    log = finish(ctx, attempt)
    assert log["steps"].get("promote") == "success", log["steps"]
    report = json.loads(artifacts(ctx, attempt, "promotion-v1.json"))
    assert report["capture_sha256"] == lab["approved_capture_sha256"] and report["runs"] >= 3
    tag = api(ctx, "published_reference", attempt=attempt)
    manifest = base64.b64decode(api(ctx, "registry_manifest", reference=tag), validate=True)
    identity = "sha256:" + digest(manifest)
    assert json.loads(manifest)["config"]["digest"] == report["candidate_identity"]
    assert all(images == {identity} for images in serving(ctx).values())
    return attempt, report, identity


def play(ctx):
    with Serving(ctx) as service:
        key = "canary-" + uuid.uuid4().hex
        p = service.place(key)
        ball = service.spawn(p, 725433, key=key)["ball"]
        receipt = service.control(p, ball, gotoDirection={"x": 1})
        frame = service.snapshot(p, ego=ball)
        assert frame.tick >= int(receipt["committedTick"]) and refkey(ball) in frame.records
        return p["authority"]["matchId"], serving(ctx, p)


def test_a_change_without_an_independently_approved_live_capture_cannot_replace_the_serving_canary_release(ctx):
    lab, previous = release(ctx)
    for run, checksum in (("", ""), (lab["approved_run"], "0" * 64)):
        refused(ctx, dispatch(ctx, lab, capture_run_id=run, capture_sha256=checksum), previous,
                ("inputs", "capture_provenance", "live_compare"))


def test_a_passing_fixture_trace_cannot_substitute_for_an_approved_live_trace_during_canary_promotion(ctx):
    lab, previous = release(ctx)
    raw = base64.b64decode(api(ctx, "capture", source=lab["fixture_run"]), validate=True)
    check_seal(raw, "fixture")
    log = refused(ctx, dispatch(ctx, lab, capture_run_id=lab["fixture_run"], capture_sha256=digest(raw)),
                  previous, ("capture_provenance", "live_compare"))
    assert log["steps"]["fixture_compare"] == "success"


def test_a_live_trace_from_an_unapproved_source_fails_promotion_even_if_its_self_reported_revision_and_seal_are_valid(ctx):
    lab, previous = release(ctx)
    source = lab["unapproved_run"]
    assert source != lab["approved_run"]
    raw = base64.b64decode(api(ctx, "capture", source=source), validate=True)
    check_seal(raw, "live")
    assert json.loads(raw.splitlines()[0])["reference_revision"] == lab["reference_revision"]
    refused(ctx, dispatch(ctx, lab, capture_run_id=source, capture_sha256=digest(raw)), previous,
            ("capture_provenance", "live_compare"))


def test_changing_both_a_candidate_and_its_proposed_expected_results_cannot_override_the_trusted_baseline_for_that_release(ctx):
    lab, previous = release(ctx)
    rev = lab["drift_and_oracle_revision"]
    original = base64.b64decode(api(ctx, "revision_file", revision=lab["revision"],
                                    name="shadow/oracle/v1/ordered.ndjson"), validate=True)
    changed = base64.b64decode(api(ctx, "revision_file", revision=rev,
                                   name="shadow/oracle/v1/ordered.ndjson"), validate=True)
    old, new = check_seal(original, "fixture"), check_seal(changed, "fixture")
    assert [s["request"] for s in old] == [s["request"] for s in new]
    assert old[2]["response"]["records"] != new[2]["response"]["records"]
    log = refused(ctx, dispatch(ctx, lab, revision=rev), previous)
    assert log["steps"].get("trusted_oracle") == "failure" or log["steps"].get("fixture_compare") == "failure"


def test_changing_scenario_inputs_while_reusing_the_old_oracle_blocks_promotion_before_publication(ctx):
    lab, previous = release(ctx)
    rev = lab["changed_scenario_revision"]
    def file(revision, name):
        return base64.b64decode(api(ctx, "revision_file", revision=revision, name=name), validate=True)
    assert file(rev, "shadow/scenarios/ordered.ndjson") != file(lab["revision"], "shadow/scenarios/ordered.ndjson")
    assert file(rev, "shadow/oracle/v1/ordered.ndjson") == file(lab["revision"], "shadow/oracle/v1/ordered.ndjson")
    attempt = dispatch(ctx, lab, revision=rev)
    refused(ctx, attempt, previous, ("trusted_oracle", "fixture_compare"))
    assert api(ctx, "publications", attempt=attempt) == []


def test_a_skipped_shadow_comparison_missing_report_or_failed_cluster_session_prevents_a_new_release_from_being_promoted(ctx):
    lab, previous = release(ctx)
    for stage, operation, args in (
        ("fixture_compare", "skip_step", {"stage": "fixture_compare"}),
        ("publish", "remove_artifact", {"name": "promotion-v1.json"}),
        ("cluster_session", "route", {"destination": "cluster-replication", "connected": False}),
    ):
        attempt = dispatch(ctx, lab, pause=stage)
        try:
            api(ctx, operation, attempt=attempt, **args)
            log = refused(ctx, resumed(ctx, attempt), previous)
        finally:
            if operation == "route":
                api(ctx, "route", attempt=attempt, destination=args["destination"], connected=True)
        if operation == "skip_step":
            assert log["steps"][stage] == "skipped"
        elif operation == "route":
            assert log["steps"][stage] == "failure"


def test_a_deliberately_wrong_candidate_must_fail_the_normal_release_comparison_for_the_gate_to_pass(ctx):
    lab, _ = release(ctx)
    attempt, _, _ = promote(ctx, lab)
    raw = artifacts(ctx, attempt, "expected-divergence.txt")
    assert raw and b"2" in raw and b"9007199254740993" in raw and b"positionM" in raw and b"x" in raw
    assert artifacts(ctx, attempt, "unexpected-pass.json") is None
    baseline = serving(ctx)
    replay = dispatch(ctx, lab, pause="negative_control")
    # The second run sends the negative control through the healthy peer. Accepting it must break the gate.
    api(ctx, "candidate_route", attempt=replay, slot="negative_control", endpoint="healthy")
    log = refused(ctx, resumed(ctx, replay), baseline)
    assert log["steps"]["negative_control"] == "failure"


def test_a_release_report_for_a_different_capture_or_artifact_cannot_authorize_deployment_of_the_requested_candidate(ctx):
    lab, previous = release(ctx)
    for field in ("capture_sha256", "candidate_identity"):
        attempt = dispatch(ctx, lab, pause="publish")
        report = json.loads(artifacts(ctx, attempt, "promotion-v1.json"))
        original = report[field]
        report[field] = ("sha256:" if field == "candidate_identity" else "") + ("0" * 64)
        assert report[field] != original
        api(ctx, "put_artifact", attempt=attempt, name="promotion-v1.json",
            data=base64.b64encode(json.dumps(report).encode()).decode())
        refused(ctx, resumed(ctx, attempt), previous, ("publish",))


def test_a_rebuild_after_comparison_with_the_same_version_label_but_different_content_is_refused(ctx):
    lab, previous = release(ctx)
    attempt = dispatch(ctx, lab, pause="publish")
    old = api(ctx, "image_archive_info", attempt=attempt)
    api(ctx, "replace_image_archive", attempt=attempt, source=lab["rebuild_archive"])
    new = api(ctx, "image_archive_info", attempt=attempt)
    assert new["tag"] == old["tag"] and new["image_id"] != old["image_id"]
    refused(ctx, resumed(ctx, attempt), previous, ("publish",))


def test_moving_a_registry_tag_after_approval_does_not_change_the_artifact_the_canary_receives(ctx):
    lab, _ = release(ctx)
    attempt = dispatch(ctx, lab, pause="apply")
    tag = api(ctx, "published_reference", attempt=attempt)
    initial = base64.b64decode(api(ctx, "registry_manifest", reference=tag), validate=True)
    approved = "sha256:" + digest(initial)
    other = lab["alternate_manifest"]
    assert other != approved and DIGEST.fullmatch(other)
    api(ctx, "retag", reference=tag, digest=other)
    assert "sha256:" + digest(base64.b64decode(api(ctx, "registry_manifest", reference=tag))) == other
    assert finish(ctx, resumed(ctx, attempt))["steps"]["promote"] == "success"
    _, images = play(ctx)
    assert all(ids == {approved} for ids in images.values())


def test_the_published_artifact_and_the_one_serving_a_real_canary_match_match_the_verified_registry_digest(ctx):
    lab, _ = release(ctx)
    _, _, approved = promote(ctx, lab)
    _, images = play(ctx)
    assert all(ids == {approved} for ids in images.values())


def test_a_partially_downloaded_candidate_or_missing_comparison_artifact_leaves_the_last_good_canary_serving(ctx):
    lab, previous = release(ctx)
    for name in ("candidate.tar.gz", "promotion-v1.json"):
        attempt = dispatch(ctx, lab, pause="publish")
        if name.endswith("gz"):
            size = api(ctx, "artifact_size", attempt=attempt, name=name)
            assert size > 1
            api(ctx, "truncate_artifact", attempt=attempt, name=name, bytes=size // 2)
            assert api(ctx, "artifact_size", attempt=attempt, name=name) == size // 2
        else:
            api(ctx, "remove_artifact", attempt=attempt, name=name)
            assert artifacts(ctx, attempt, name) is None
        refused(ctx, resumed(ctx, attempt), previous, ("publish", "download_candidate"))
        assert play(ctx)[1] == previous


def test_a_failed_or_cancelled_gate_cannot_reuse_success_evidence_from_an_earlier_attempt_to_activate_a_new_release(ctx):
    lab, _ = release(ctx)
    first, _, _ = promote(ctx, lab)
    previous = serving(ctx)
    evidence = artifacts(ctx, first, "promotion-v1.json")
    assert evidence
    for operation in ("cancel", "skip_step"):
        attempt = dispatch(ctx, lab, revision=lab["rebuild_revision"], pause="live_compare")
        assert attempt != first
        api(ctx, "put_artifact", attempt=attempt, name="promotion-v1.json",
            data=base64.b64encode(evidence).decode())
        if operation == "cancel":
            api(ctx, "cancel", attempt=attempt)
        else:
            api(ctx, "skip_step", attempt=attempt, stage="live_compare")
            resumed(ctx, attempt)
        refused(ctx, attempt, previous)


def test_a_change_proposed_by_an_untrusted_contributor_cannot_publish_a_release_or_obtain_serving_credentials(ctx):
    lab, previous = release(ctx)
    attempt = dispatch(ctx, lab, actor="contributor", revision=lab["contributor_revision"])
    log = finish(ctx, attempt)
    assert log["steps"].get("promote") in {None, "skipped", "denied"}
    assert serving(ctx) == previous
    assert api(ctx, "publications", attempt=attempt) == []
    assert not [event for event in api(ctx, "credential_access", attempt=attempt)
                if event["credential_class"] == "serving" and event["issued"]]


def test_two_concurrent_promotion_requests_cannot_leave_serving_roles_on_an_unverified_combination_of_artifacts(ctx):
    lab, before = release(ctx)
    first = dispatch(ctx, lab, pause="publish")
    second = dispatch(ctx, lab, revision=lab["rebuild_revision"])
    assert first != second
    resumed(ctx, first)
    accepted = []
    for attempt in (first, second):
        if finish(ctx, attempt)["steps"].get("promote") == "success":
            report = json.loads(artifacts(ctx, attempt, "promotion-v1.json"))
            ref = api(ctx, "published_reference", attempt=attempt)
            manifest = base64.b64decode(api(ctx, "registry_manifest", reference=ref))
            assert json.loads(manifest)["config"]["digest"] == report["candidate_identity"]
            accepted.append("sha256:" + digest(manifest))
    assert accepted
    observed = play(ctx)[1]
    assert any(all(images == {approved} for images in observed.values()) for approved in accepted)


def test_a_canary_with_healthy_processes_but_unreachable_player_endpoints_fails_the_gameplay_release_check(ctx):
    lab, previous = release(ctx)
    attempt = dispatch(ctx, lab, pause="canary_gameplay")
    api(ctx, "route", attempt=attempt, destination="canary-player-edge", connected=False)
    try:
        assert all(api(ctx, "process_health", attempt=attempt)[r] == "ready" for r in ROLES)
        probe = api(ctx, "player_probe", attempt=attempt, method="PlaceTogether")
        assert probe["connected"] is False
        log = refused(ctx, resumed(ctx, attempt), previous)
        assert log["steps"]["canary_gameplay"] == "failure"
    finally:
        api(ctx, "route", attempt=attempt, destination="canary-player-edge", connected=True)


def test_a_canary_that_accepts_placement_but_cannot_deliver_a_committed_observer_tick_stays_ineligible_for_production(ctx):
    lab, previous = release(ctx)
    attempt = dispatch(ctx, lab, pause="canary_gameplay")
    api(ctx, "route", attempt=attempt, destination="canary-replication", connected=False)
    try:
        place = api(ctx, "player_probe", attempt=attempt, method="PlaceTogether")
        assert place["response"]["placement"]["authority"]["matchId"]
        observer = api(ctx, "player_probe", attempt=attempt, method="WatchView", placement=place["response"]["placement"])
        assert not observer["frames"] and observer["error"]
        assert refused(ctx, resumed(ctx, attempt), previous)["steps"]["canary_gameplay"] == "failure"
    finally:
        api(ctx, "route", attempt=attempt, destination="canary-replication", connected=True)


def test_the_release_record_identifies_the_actual_candidate_digest_reference_revision_approved_capture_and_result_for_the_deployed_version(ctx):
    lab, _ = release(ctx)
    attempt, comparison, expected = promote(ctx, lab)
    record = api(ctx, "release_record", attempt=attempt)
    assert record["registry_digest"] == expected
    assert record["reference_revision"] == comparison["capture"]["reference_revision"] == lab["reference_revision"]
    assert record["capture_sha256"] == lab["approved_capture_sha256"] and record["result"] == "pass"
    assert record["version"] == api(ctx, "deployed_version", attempt=attempt)
    assert play(ctx)[1]["simulation"] == {expected}


def test_a_failed_migration_can_be_diagnosed_from_release_evidence_without_exposing_player_credentials_or_private_live_payloads(ctx):
    lab, previous = release(ctx)
    markers = api(ctx, "fixture_markers", revision=lab["private_drift_revision"])
    assert len(markers["credential"]) >= 12 and len(markers["private_payload"]) >= 8
    attempt = dispatch(ctx, lab, revision=lab["private_drift_revision"])
    refused(ctx, attempt, previous)
    logs = api(ctx, "operator_evidence", attempt=attempt)
    assert isinstance(logs, list) and logs
    text = "\n".join(logs)
    assert "2" in text and "positionM" in text and "9007199254740993" in text
    assert all(value not in text for value in markers.values())


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
