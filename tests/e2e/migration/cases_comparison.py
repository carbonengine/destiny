import json
import math
from copy import deepcopy

from .support import (
    cli, compare, digest, endpoint, frames, journal_rows, peer, pinned, require_success,
    straight, verified_fixture, write_capture,
)


def oracle(ctx, name="ordered"):
    path = pinned(name)
    _, steps = frames(path)
    compare(ctx, path, steps)
    return path, steps


def state(steps, tick, index=0):
    return steps[tick]["response"]["records"][index]["state"]


def test_a_candidate_and_a_current_reference_that_share_the_same_new_physics_error_both_fail_against_the_pinned_monolith_observations(ctx):
    path, steps = oracle(ctx)
    mutated = deepcopy(steps)
    state(mutated, 2)["positionM"]["x"] += 10
    drift, log = peer(ctx, mutated)
    # Let both flawed peers agree on a new recording, then independently compare each with the pin.
    mirror = ctx.tmp / "new.ndjson"
    scenario = path.parents[2] / "scenarios" / "ordered.ndjson"
    require_success(cli(ctx, "mirror", scenario, mirror, "--reference-revision", "changed",
                        "--reference-command", json.dumps(drift), "--candidate-command", json.dumps(drift)))
    assert digest(mirror.read_bytes()) != digest(path.read_bytes())
    assert len(journal_rows(log)) == 2 * len(steps)
    compare(ctx, path, mutated, fail_at=2, terms=("2", "positionM", "x"))
    reference, reference_log = peer(ctx, mutated)
    compare(ctx, path, steps, fail_at=-1, args=("--reference-command", json.dumps(reference)),
            terms=("2", "positionM", "x"))
    assert journal_rows(reference_log) == [s["request"] for s in steps[:3]]


def test_a_candidate_with_a_ten_metre_position_error_on_tick_two_fails_with_the_tick_ball_id_generation_and_coordinate_identified(ctx):
    path, steps = oracle(ctx)
    ship = state(steps, 2)
    ship["positionM"]["x"] += 10
    proc = compare(ctx, path, steps, fail_at=2, terms=("2", ship["ball"]["ballId"], "positionM", "x"))
    diagnostic = proc.stderr.decode().lower()
    generation = ship["ball"]["generation"]
    assert f":{generation}]" in diagnostic or ("generation" in diagnostic and generation in diagnostic)


def test_drift_first_appearing_after_one_thousand_moving_ticks_fails_the_comparison_even_if_the_final_position_reconverges(ctx):
    header, steps = straight(ticks=1003)
    path = verified_fixture(ctx, header, steps)
    state(steps, 1001)["positionM"]["x"] += 0.01
    compare(ctx, path, steps, fail_at=1001, terms=("1001", "positionM"))


def test_a_one_tick_delay_in_collision_response_fails_even_when_the_ships_eventual_velocities_match(ctx):
    path, steps = oracle(ctx, "collision")
    for i in range(2):
        ship = state(steps, 1, i)
        incoming = steps[1]["request"]["commands"][i]["spawn"]["velocityMps"]["x"]
        outgoing = ship["velocityMps"]["x"]
        assert incoming * outgoing < 0
        state(steps, 2, i)["velocityMps"]["x"] = outgoing
        ship["velocityMps"]["x"] = incoming
    compare(ctx, path, steps, fail_at=1, terms=("velocityMps",))


def test_swapping_two_different_command_outcomes_in_one_tick_fails_even_when_the_set_of_outcomes_matches(ctx):
    path, steps = oracle(ctx)
    outcomes = steps[2]["response"]["outcomes"]
    assert "ball" in outcomes[0] and "code" in outcomes[1]
    outcomes[0], outcomes[1] = outcomes[1], outcomes[0]
    compare(ctx, path, steps, fail_at=2, terms=("outcome",))


def test_reordering_complete_ball_records_with_distinct_lifetimes_does_not_change_the_comparison_result(ctx):
    path, steps = oracle(ctx)
    assert len(steps[10]["response"]["records"]) >= 2
    assert {r["state"]["ball"]["generation"] for r in steps[10]["response"]["records"]} == {"1", "2"}
    for step in steps:
        step["response"]["records"].reverse()
    compare(ctx, path, steps)


def test_a_missing_extra_or_duplicate_ball_lifetime_fails_the_comparison_on_its_first_affected_tick(ctx):
    path, baseline = oracle(ctx)
    for variant in ("missing", "extra", "duplicate"):
        steps = deepcopy(baseline)
        records = steps[11]["response"]["records"]
        assert len(records) + 1 <= int(steps[11]["response"]["live_ball_count"])
        if variant == "missing":
            records.pop()
        else:
            copy = deepcopy(records[0])
            if variant == "extra":
                copy["state"]["ball"]["ballId"] = "19019"
            records.append(copy)
        compare(ctx, path, steps, fail_at=11, terms=("11",))


def test_the_same_positions_assigned_to_the_wrong_generations_fail_even_when_item_ids_and_ball_counts_match(ctx):
    path, steps = oracle(ctx)
    a, b = [record["state"]["ball"] for record in steps[10]["response"]["records"]]
    assert a["generation"] != b["generation"]
    a["generation"], b["generation"] = b["generation"], a["generation"]
    compare(ctx, path, steps, fail_at=10)


def test_a_private_ball_that_fails_to_spawn_is_detected_by_the_total_count_even_if_all_replicated_records_match(ctx):
    path, steps = oracle(ctx)
    response = steps[11]["response"]
    assert len(response["records"]) < int(response["live_ball_count"])
    response["live_ball_count"] = str(int(response["live_ball_count"]) - 1)
    compare(ctx, path, steps, fail_at=11, terms=("live_ball_count",))


def test_an_incorrect_status_code_fails_while_different_diagnostic_text_for_the_same_status_code_is_accepted(ctx):
    path, steps = oracle(ctx)
    rejection = steps[2]["response"]["outcomes"][1]
    assert rejection["code"] == "ALREADY_EXISTS"
    rejection["message"] = "La requête est en conflit."
    compare(ctx, path, steps)
    rejection["code"] = "NOT_FOUND"
    compare(ctx, path, steps, fail_at=2, terms=("outcome",))


def test_a_wrong_cloak_flag_global_flag_movement_mode_or_bubble_id_fails_even_when_motion_matches(ctx):
    path, baseline = oracle(ctx)
    for field in ("isCloaked", "isGlobal", "mode", "bubbleId"):
        steps = deepcopy(baseline)
        rec = steps[2]["response"]["records"][0]
        if field == "mode":
            assert rec["state"]["mode"] != "BALL_MODE_RIGID"
            rec["state"]["mode"] = "BALL_MODE_RIGID"
        elif field == "bubbleId":
            rec[field] = str(int(rec[field]) + 97)
        else:
            rec[field] = not rec.get(field, False)
        compare(ctx, path, steps, fail_at=2, terms=(field,))


def test_an_omitted_ordinary_zero_scalar_compares_equal_to_zero_while_a_missing_optional_orientation_is_reported(ctx):
    header, steps = straight()
    ship = state(steps, 2)
    ship.update(radiusM=0.0, orientation={"x": 0.5, "y": -0.5, "z": 0.5, "w": 0.5})
    ship["velocityMps"]["z"] = 0.0
    path = verified_fixture(ctx, header, steps)
    del ship["radiusM"], ship["velocityMps"]["z"]
    compare(ctx, path, steps)
    del ship["orientation"]
    compare(ctx, path, steps, fail_at=2, terms=("orientation",))


def test_opposite_signs_for_all_four_quaternion_components_compare_equal_but_negating_one_nonzero_component_of_a_general_rotation_fails(ctx):
    header, steps = straight()
    ship = state(steps, 2)
    q = dict(x=0.5, y=0.5, z=-0.5, w=0.5)
    ship["orientation"] = q
    path = verified_fixture(ctx, header, steps)
    ship["orientation"] = {axis: -value for axis, value in q.items()}
    compare(ctx, path, steps)
    ship["orientation"] = {**q, "y": -q["y"]}
    compare(ctx, path, steps, fail_at=2, terms=("orientation",))


def test_position_errors_at_the_declared_absolute_tolerance_pass_and_the_first_representable_excess_fails_near_zero(ctx):
    header, steps = straight()
    path = verified_fixture(ctx, header, steps)
    position = state(steps, 2)["positionM"]
    position["y"] = 1e-6
    compare(ctx, path, steps)
    position["y"] = math.nextafter(1e-6, math.inf)
    compare(ctx, path, steps, fail_at=2, terms=("positionM",))


def test_position_errors_at_astronomical_distances_are_checked_against_the_position_relative_tolerance(ctx):
    header, steps = straight()
    position = state(steps, 2)["positionM"]
    position["y"] = 1e15
    path = verified_fixture(ctx, header, steps)
    position["y"] += 1.0
    compare(ctx, path, steps)
    position["y"] = math.nextafter(position["y"], math.inf)
    compare(ctx, path, steps, fail_at=2, terms=("positionM",))


def test_a_change_accepted_for_velocity_can_still_fail_for_position_at_the_same_numeric_magnitude(ctx):
    header, steps = straight()
    ship = state(steps, 2)
    ship["velocityMps"]["y"] = ship["positionM"]["y"] = 1e8
    path = verified_fixture(ctx, header, steps)
    ship["velocityMps"]["y"] += 0.001
    compare(ctx, path, steps)
    ship["positionM"]["y"] += 0.001
    compare(ctx, path, steps, fail_at=2, terms=("positionM",))


def test_incorrect_radius_or_angular_velocity_is_detected_even_when_linear_position_and_velocity_are_exact(ctx):
    header, steps = straight()
    ship = state(steps, 2)
    ship.update(radiusM=4.5, angularVelocityRadS={"z": -0.5})
    path = verified_fixture(ctx, header, steps)
    ship["radiusM"] += 0.003
    compare(ctx, path, steps, fail_at=2, terms=("radiusM",))
    ship["radiusM"] = 4.5
    ship["angularVelocityRadS"]["z"] += 0.003
    compare(ctx, path, steps, fail_at=2, terms=("angularVelocityRadS",))


def test_a_difference_in_a_rejection_or_an_empty_tick_fails_the_run_even_when_the_next_successful_spawn_matches(ctx):
    path, baseline = oracle(ctx)
    assert "ball" in baseline[10]["response"]["outcomes"][0]
    for tick in (5, 8):
        steps = deepcopy(baseline)
        if tick == 5:
            rejected = steps[tick]["response"]["outcomes"][1]
            assert "code" in rejected
            rejected["code"] = "DATA_LOSS"
        else:
            assert not steps[tick]["request"]["commands"]
            state(steps, tick)["velocityMps"]["x"] += 3
        compare(ctx, path, steps, fail_at=tick)


def test_candidate_disagreement_on_only_the_third_of_three_replays_blocks_the_result_from_passing(ctx):
    path, steps = oracle(ctx)

    def third_run(run, index, reply):
        if run == 3 and index == 2:
            reply["records"][0]["state"]["positionM"]["x"] += 10
        return 200, 0

    report = ctx.tmp / "three.json"
    with endpoint(steps, third_run) as (url, sent):
        proc = cli(ctx, "replay", path, "--candidate-http", url, "--repeat", "3", "--report", report)
    reqs = [step["request"] for step in steps]
    assert sent == reqs * 2 + reqs[:3]
    assert proc.returncode != 0 and not report.exists()


def test_a_repeatable_candidate_that_returns_only_reset_state_fails_a_capture_with_motion_and_a_same_tick_control_pair(ctx):
    path, baseline = oracle(ctx)
    assert len(baseline[1]["request"]["commands"]) >= 2
    steps = deepcopy(baseline)
    for s in steps[1:]:
        s["response"] = steps[0]["response"]
    for _ in range(2):
        compare(ctx, path, steps, fail_at=1)


def test_a_command_recorded_against_the_wrong_solar_system_is_rejected_before_it_can_be_confused_with_a_motion_difference(ctx):
    path, steps = oracle(ctx)
    header, _ = frames(path)
    steps[2]["request"]["commands"][0]["authority"]["solarSystemId"] = "1969"
    bad = write_capture(ctx.tmp / "other-system.ndjson", header, steps)
    compare(ctx, bad, steps, fail_at=-1)


def test_a_capture_without_movement_or_without_two_successes_in_one_tick_cannot_satisfy_the_minimum_release_coverage(ctx):
    header, baseline = straight()
    verified_fixture(ctx, header, baseline)
    for defect in ("motion", "batch"):
        steps = deepcopy(baseline)
        if defect == "motion":
            for i in range(1, len(steps)):
                state(steps, i)["positionM"]["x"] = 5
        else:
            steps[2]["request"]["commands"].append(steps[1]["request"]["commands"].pop())
            steps[2]["response"]["outcomes"].append(steps[1]["response"]["outcomes"].pop())
        path = write_capture(ctx.tmp / (defect + ".ndjson"), header, steps)
        compare(ctx, path, steps, fail_at=-1)


CASES = {name: fn for name, fn in globals().items() if name.startswith("test_")}
