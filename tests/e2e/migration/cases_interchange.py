import base64
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
import urllib.request
from copy import deepcopy

from runtime import Unavailable

from .support import (
    BALL, HERE, RESET, ROOT, check_seal, cli, command, compare, digest, endpoint, frames,
    journal_rows, line, peer, pinned, require_success, straight, verified_fixture, write_capture,
)


def scenario_file(path, header, steps):
    head = {key: header[key] for key in ("format", "version", "name")}
    path.write_bytes(line(dict(head, kind="scenario")) + b"".join(line(s["request"]) for s in steps))
    return path


def test_the_same_sealed_session_replayed_through_standard_streams_and_the_http_step_endpoint_returns_equivalent_ticks(ctx):
    capture = pinned("collision")
    _, steps = frames(capture)
    stdio = compare(ctx, capture, steps)
    with endpoint(steps) as (url, sent):
        http = require_success(cli(ctx, "replay", capture, "--candidate-http", url, "--repeat", "1"))
    assert sent == [s["request"] for s in steps]
    assert http["capture_sha256"] == digest(capture.read_bytes())
    assert http["coverage"] == json.loads(stdio.stdout)["coverage"]
    assert http["coverage"]["ticks"] == len(sent) - 1


def test_replacing_a_candidate_with_an_independent_implementation_of_the_v1_step_contract_requires_no_change_to_the_capture(ctx):
    header, steps = straight()
    capture = verified_fixture(ctx, header, steps)
    original = capture.read_bytes()
    executable = [sys.executable, str(HERE / "linear_peer.py")]
    proc = cli(ctx, "replay", capture, "--candidate-command", json.dumps(executable), "--repeat", "2")
    result = require_success(proc)
    assert result["runs"] == 2 and result["capture_sha256"] == digest(original)
    # Also read the peer independently. This distinguishes a CLI that does no step comparison.
    output = subprocess.run(executable, input=b"".join(line(s["request"]) for s in steps),
                            capture_output=True, timeout=10, check=True)
    actual = [json.loads(row) for row in output.stdout.splitlines()]
    assert [r["tick"] for r in actual] == [str(i) for i in range(len(steps))]
    assert [r["records"][0]["state"]["positionM"]["x"] for r in actual[1:]] == [3, 5, 7, 9]
    assert capture.read_bytes() == original


def test_a_step_reader_accepts_a_utf8_record_split_across_reads_and_multiple_records_arriving_in_one_read(ctx):
    header, steps = straight()
    key = "pilot-星"
    steps[0]["request"]["affinity_keys"] = [key]
    steps[1]["request"]["commands"][0]["spawn"]["affinityKey"] = key
    wanted = [s["request"] for s in steps]
    raw = b"".join(map(line, wanted))
    cut = raw.index("星".encode()) + 1
    if not hasattr(os, "mkfifo"):
        argv = ctx.config.get("shadow_candidate_command")
        if not argv:
            raise Unavailable("This platform requires shadow_candidate_command for split pipe writes")
        with subprocess.Popen(argv, cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL) as proc:
            proc.stdin.write(raw[:cut])
            proc.stdin.flush()
            time.sleep(0.05)
            output, _ = proc.communicate(raw[cut:], timeout=15)
            assert proc.returncode == 0
        replies = [json.loads(row) for row in output.splitlines()]
        assert [r["tick"] for r in replies] == ["0", "1", "2", "3", "4"]
        assert replies[1]["outcomes"][0] == {"ball": BALL}
        return
    fifo = ctx.tmp / "input.ndjson"
    os.mkfifo(fifo)
    head = line({"format": "destiny-shadow", "version": 1, "kind": "scenario", "name": "chunked"})
    def feed():
        with fifo.open("wb", buffering=0) as writer:
            writer.write(head + raw[:cut])
            time.sleep(0.05)
            writer.write(raw[cut:])  # one write includes the remainder and four newline-delimited steps
    thread = threading.Thread(target=feed, daemon=True)
    thread.start()
    argv, log = peer(ctx, steps)
    capture = ctx.tmp / "chunked.ndjson"
    require_success(cli(ctx, "record", fifo, capture, "--reference-revision", "test",
                        "--reference-command", json.dumps(argv)))
    thread.join(2)
    assert not thread.is_alive() and journal_rows(log) == wanted
    assert [s["request"] for s in check_seal(capture.read_bytes(), "fixture")] == wanted


def test_diagnostics_written_separately_from_step_responses_do_not_change_a_valid_process_replay(ctx):
    path = pinned()
    _, steps = frames(path)
    compare(ctx, path, steps, behavior="stderr")


def test_an_extra_response_or_unsolicited_diagnostic_on_the_response_stream_prevents_a_successful_comparison(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    compare(ctx, path, steps, fail_at=len(steps) - 1, behavior="extra")
    compare(ctx, path, steps, fail_at=2, behavior="stdout")


def test_a_candidate_that_exits_mid_response_or_exceeds_the_step_deadline_cannot_leave_a_passing_report(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    for behavior in ("truncated", "timeout"):
        compare(ctx, path, steps, fail_at=2, behavior=behavior, args=("--timeout", "0.5"))


def test_a_candidate_http_error_or_body_truncated_during_a_step_is_reported_as_a_failed_replay(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    for status, excess in ((503, 0), (200, -19), (200, 19)):
        def faulty(run, index, reply):
            return (status, excess) if index == 2 else (200, 0)
        report = ctx.tmp / f"report-{status}-{excess}"
        with endpoint(steps, faulty) as (url, sent):
            proc = cli(ctx, "replay", path, "--candidate-http", url, "--repeat", "1", "--report", report)
        assert proc.returncode != 0 and not report.exists(), (
            f"HTTP {status}, length discrepancy {excess} bytes, "
            f"delivered {len(sent)} steps and published report={report.exists()}")
        assert sent == [s["request"] for s in steps[:3]], "reader continued beyond the failed response"


def test_an_unknown_capture_version_is_rejected_before_any_candidate_command_is_sent(ctx):
    header, steps = straight()
    verified_fixture(ctx, header, steps)
    path = write_capture(ctx.tmp / "version.ndjson", dict(header, version=37), steps)
    compare(ctx, path, steps, fail_at=-1)


def test_a_trace_with_a_missing_repeated_or_reordered_step_number_cannot_be_replayed_as_contiguous_history(ctx):
    header, baseline = straight()
    verified_fixture(ctx, header, baseline)
    for variant in ("missing", "repeated", "reordered"):
        steps = deepcopy(baseline)
        if variant == "missing":
            del steps[2]
        elif variant == "repeated":
            steps.insert(2, deepcopy(steps[1]))
        else:
            steps[2], steps[3] = steps[3], steps[2]
        path = write_capture(ctx.tmp / (variant + ".ndjson"), header, steps)
        compare(ctx, path, steps, fail_at=-1)


def test_a_changed_request_response_header_or_line_ending_breaks_the_original_bytewise_seal(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    raw = path.read_bytes()
    for before, after in ((b'"affinityKey":"migration"', b'"affinityKey":"voyager"'),
                          (b'"positionM":{"x":5}', b'"positionM":{"x":6}'),
                          (b'"name":"straight"', b'"name":"starlane"'), (b"\n", b"\r\n")):
        assert before in raw
        path.write_bytes(raw.replace(before, after, 1))
        compare(ctx, path, steps, fail_at=-1)


def test_a_missing_seal_a_duplicate_seal_or_data_after_the_seal_cannot_produce_a_valid_capture(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    rows = path.read_bytes().splitlines(keepends=True)
    for modified in (rows[:-1], [*rows, rows[-1]], [*rows, rows[1]]):
        path.write_bytes(b"".join(modified))
        compare(ctx, path, steps, fail_at=-1)


def test_a_valid_new_seal_after_an_edit_still_fails_the_separately_approved_whole_file_digest(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    approved = digest(path.read_bytes())
    header["reference_revision"] += "-altered"
    write_capture(path, header, steps)
    check_seal(path.read_bytes(), "fixture")
    new = require_success(cli(ctx, "inspect", path))
    assert new["capture_sha256"] == digest(path.read_bytes()) != approved
    compare(ctx, path, steps, fail_at=-1, args=("--capture-sha256", approved))


def test_invalid_utf8_duplicate_json_keys_and_nonfinite_numbers_in_a_capture_are_rejected_before_replay(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    body = b"".join(path.read_bytes().splitlines(keepends=True)[:-1])
    for before, after in ((b"straight", b"stra\xffight"), (b'"version":1', b'"version":1,"version":1'),
                          (b'"positionM":{"x":5}', b'"positionM":{"x":NaN}'),
                          (b'"positionM":{"x":5}', b'"positionM":{"x":Infinity}')):
        assert before in body
        changed = body.replace(before, after, 1)
        path.write_bytes(changed + line({"type": "seal", "steps": len(steps), "sha256": digest(changed)}))
        compare(ctx, path, steps, fail_at=-1)


def test_decimal_ids_above_two_to_the_power_of_fifty_three_remain_distinct_through_record_inspect_and_replay(ctx):
    header, steps = frames(pinned())
    # Adjacent IDs above 2**53 where IEEE-754 binary64 rounds BOTH to the same value.
    a, b = str(2**53 + 3), str(2**53 + 4)
    assert float(a) == float(b)
    steps = json.loads(json.dumps(steps).replace('"9007199254740993"', json.dumps(a))
                       .replace('"9007199254740994"', json.dumps(b)))
    scenario = scenario_file(ctx.tmp / "ids-in.ndjson", header, steps)
    capture = ctx.tmp / "ids.ndjson"
    argv, log = peer(ctx, steps)
    require_success(cli(ctx, "record", scenario, capture, "--reference-command", json.dumps(argv),
                        "--reference-revision", "identity"))
    sealed = check_seal(capture.read_bytes(), "fixture")
    assert journal_rows(log) == [s["request"] for s in steps]
    assert sealed == steps
    assert {r["state"]["ball"]["ballId"] for r in sealed[1]["response"]["records"]} == {a, b}
    inspection = require_success(cli(ctx, "inspect", capture))
    assert inspection["capture_sha256"] == digest(capture.read_bytes())
    compare(ctx, capture, steps)
    steps[1]["response"]["records"][1]["state"]["ball"]["ballId"] = a
    compare(ctx, capture, steps, fail_at=1)


def test_noncanonical_command_ids_and_out_of_range_decimal_counters_cannot_change_identity_during_replay(ctx):
    header, baseline = straight()
    verified_fixture(ctx, header, baseline)
    paths = [
        (("request", "commands", 0, "commandId"), "AAAAAAAAAAAAAAAAAAAAAR=="),  # nonzero padding bits
        (("request", "commands", 0, "commandId"), base64.b64encode(b"short").decode()),
        (("request", "commands", 0, "authority", "epoch"), str(2**64)),
        (("request", "commands", 0, "spawn", "objectId"), str(2**63)),
        (("response", "outcomes", 0, "ball", "generation"), "01"),
        (("response", "outcomes", 0, "ball", "generation"), str(2**64)),
        (("response", "live_ball_count"), "-1"),
    ]
    for keys, value in paths:
        steps = deepcopy(baseline)
        node = steps[1]
        for key in keys[:-1]:
            node = node[key]
        node[keys[-1]] = value
        path = write_capture(ctx.tmp / "bad-id.ndjson", header, steps)
        compare(ctx, path, steps, fail_at=-1)


def test_a_valid_256_command_tick_preserves_all_outcomes_in_order_and_a_257_command_tick_is_rejected(ctx):
    header, steps = straight()
    commands = steps[2]["request"]["commands"]
    outcomes = steps[2]["response"]["outcomes"]
    for i in range(256):
        subject = {"ballId": str(3000 + i), "generation": "1"} if i % 3 == 0 else BALL
        commands.append(command(100 + i, control={"subject": subject, "stop": {}}))
        outcomes.append({"code": "NOT_FOUND", "message": f"absent {i}"} if subject != BALL else {"ball": BALL})
    capture = ctx.tmp / "batch.ndjson"
    argv, log = peer(ctx, steps)
    scenario = scenario_file(ctx.tmp / "batch-in.ndjson", header, steps)
    require_success(cli(ctx, "record", scenario, capture, "--reference-command", json.dumps(argv),
                        "--reference-revision", "batch"))
    assert journal_rows(log)[2]["commands"] == commands
    assert check_seal(capture.read_bytes(), "fixture")[2]["response"]["outcomes"] == outcomes
    compare(ctx, capture, steps)
    outcomes[0], outcomes[1] = outcomes[1], outcomes[0]
    compare(ctx, capture, steps, fail_at=2)
    outcomes[0], outcomes[1] = outcomes[1], outcomes[0]
    commands.append(command(1000, control={"subject": BALL, "stop": {}}))
    outcomes.append({"ball": BALL})
    write_capture(capture, header, steps)
    compare(ctx, capture, steps, fail_at=-1)


def padded_capture(path, *, first_line=None, total=None):
    header, steps = straight(20)
    rows = [line(v) for v in [header, *steps]]
    seal = {"type": "seal", "steps": len(steps), "sha256": "0" * 64}
    extra = total - sum(map(len, rows)) - len(line(seal)) if total else 0
    hash_ = hashlib.sha256()
    with path.open("wb") as stream:
        for i, row in enumerate(rows):
            padding = min(4 * 1024**2 - len(row), extra)
            extra -= padding
            if first_line and i == 0:
                padding = first_line - len(row)
            row = row[:-1] + b" " * padding + b"\n"
            hash_.update(row)
            stream.write(row)
        assert extra == 0
        stream.write(line(dict(seal, sha256=hash_.hexdigest())))
    if total:
        assert path.stat().st_size == total


def test_the_v1_capture_line_size_file_size_and_tick_count_limits_accept_the_documented_boundary_and_refuse_the_next_unit(ctx):
    path = ctx.tmp / "limit.ndjson"
    for unit, bound in (("first_line", 4 * 1024**2), ("total", 64 * 1024**2), ("ticks", 10000)):
        for n in (bound, bound + 1):
            if unit == "ticks":
                header, steps = straight(n)
                write_capture(path, header, steps)
            else:
                padded_capture(path, **{unit: n})
            proc = cli(ctx, "inspect", path)
            if n == bound:
                assert require_success(proc)["coverage"]["ticks"] == (bound if unit == "ticks" else 20)
            else:
                assert proc.returncode != 0, (unit, n)


def test_a_tick_before_reset_or_a_second_reset_in_one_sealed_session_is_reported_as_an_invalid_sequence(ctx):
    header, baseline = straight()
    verified_fixture(ctx, header, baseline)
    for index, wrong in ((0, {"op": "tick", "commands": []}), (2, RESET)):
        steps = deepcopy(baseline)
        steps[index]["request"] = deepcopy(wrong)
        path = write_capture(ctx.tmp / "sequence.ndjson", header, steps)
        compare(ctx, path, steps, fail_at=-1)


def test_resetting_a_reused_candidate_clears_previous_affinities_receipts_balls_and_tick_without_leaking_a_prior_run(ctx):
    def spawn(serial, item, affinity):
        return command(serial, spawn={"objectId": str(item), "affinityKey": affinity, "positionM": {}})
    first = spawn(91, 7711, "red")
    second = spawn(92, 7712, "red")
    reused = spawn(92, 7712, "blue")
    requests = [dict(RESET, affinity_keys=["red"]), {"op": "tick", "commands": [first, second]},
                {"op": "tick", "commands": []}, dict(RESET, affinity_keys=["blue"]),
                {"op": "tick", "commands": [first, reused]}]
    if url := ctx.config.get("shadow_candidate_http"):
        replies = []
        for step in requests:
            req = urllib.request.Request(url, data=line(step), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as response:
                replies.append(json.load(response))
    elif argv := ctx.config.get("shadow_candidate_command"):
        proc = subprocess.run(argv, cwd=ROOT, input=b"".join(map(line, requests)), capture_output=True,
                              timeout=30, check=True)
        replies = [json.loads(row) for row in proc.stdout.splitlines()]
    else:
        raise Unavailable("Configure a persistent shadow_candidate_http or shadow_candidate_command")
    assert [r["tick"] for r in replies] == ["0", "1", "2", "0", "1"]
    assert [r["live_ball_count"] for r in replies] == ["0", "2", "2", "0", "1"]
    assert [o["ball"]["ballId"] for o in replies[1]["outcomes"]] == ["7711", "7712"]
    assert replies[3]["records"] == [] and replies[3]["outcomes"] == []
    deny, accept = replies[-1]["outcomes"]
    assert deny["code"] == "FAILED_PRECONDITION" and accept == {"ball": {"ballId": "7712", "generation": "1"}}
    assert [r["state"]["ball"] for r in replies[-1]["records"]] == [accept["ball"]]


def test_a_timed_out_comparison_cannot_label_a_preexisting_success_report_as_evidence_for_the_new_attempt(ctx):
    header, steps = straight()
    path = write_capture(ctx.tmp / "first.ndjson", header, steps)
    report = ctx.tmp / "release-report.json"
    good, _ = peer(ctx, steps)
    args = ("--repeat", "1", "--report", report)
    require_success(cli(ctx, "replay", path, "--candidate-command", json.dumps(good),
                        "--candidate-identity", "first-build", *args))
    old = json.loads(report.read_bytes())
    assert old["candidate_identity"] == "first-build" and old["capture_sha256"] == digest(path.read_bytes())
    new = write_capture(ctx.tmp / "next.ndjson", dict(header, name="second"), steps)
    slow, log = peer(ctx, steps, "timeout")
    proc = cli(ctx, "replay", new, "--candidate-command", json.dumps(slow), "--timeout", "0.5",
               "--candidate-identity", "second-build", *args)
    assert len(journal_rows(log)) == 3 and proc.returncode != 0
    if report.exists():
        assert json.loads(report.read_bytes()) == old and old["capture_sha256"] != digest(new.read_bytes())


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
