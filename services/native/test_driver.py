"""Exercise the fixed-step worker against a built Carbon runtime."""

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path


LAUNCHER = str(Path(sys.argv.pop(1) if len(sys.argv) > 1 else Path(__file__).with_name("destiny-native")).resolve())
RESET = {"op": "reset", "solar_system_id": "42", "tick_interval_ms": 250}
BALL = {"ballId": "42", "generation": "1"}
SHIP = {
    "objectId": "42",
    "positionM": {},
    "massKg": 1_000_000,
    "radiusM": 2.0,
    "maxSpeedMps": 100,
    "speedFraction": 1,
    "isFree": True,
    "isInteractive": True,
}


def tick(*commands):
    return {"op": "tick", "commands": commands}


def control(ball, **action):
    return {"control": {"subject": ball, **action}}


class NativeDriverTest(unittest.TestCase):
    def run_driver(self, requests, *, check=True):
        return subprocess.run(
            [LAUNCHER],
            input="".join(json.dumps(request) + "\n" for request in requests),
            capture_output=True,
            text=True,
            check=check,
            timeout=10,
        )

    def test_native_step_ids_and_replay(self):
        commands = [
            tick({"spawn": SHIP}, control(BALL, gotoDirection={"x": 1})),
            tick(
                {"spawn": {"objectId": "-1", "positionM": {}}},
                {"spawn": {"objectId": "0", "positionM": {}}},
            ),
            tick(control(BALL, remove={}), {"spawn": SHIP}, control(BALL, stop={})),
        ]
        run = self.run_driver([RESET, *commands, RESET, *commands])
        frames = [json.loads(line) for line in run.stdout.splitlines()]
        self.assertEqual(len(frames), 8)
        self.assertEqual(frames[:4], frames[4:])
        self.assertEqual(self.run_driver([RESET, *commands]).stdout, "".join(run.stdout.splitlines(keepends=True)[:4]))
        self.assertEqual(frames[0], {"tick": "0", "outcomes": [], "records": [], "live_ball_count": 0})

        record = frames[1]["records"][0]
        self.assertEqual(record["bubbleId"], "0")
        self.assertEqual(record["state"]["ball"], BALL)
        self.assertEqual(record["state"]["mode"], "BALL_MODE_GOTO")
        self.assertAlmostEqual(record["state"]["velocityMps"]["x"], 100 * (1 - math.exp(-0.25)))
        self.assertAlmostEqual(record["state"]["positionM"]["x"], 100 * (math.exp(-0.25) - 0.75))

        self.assertEqual(frames[2]["outcomes"], [
            {"ball": {"ballId": "-1073741825", "generation": "1"}},
            {"ball": {"ballId": "-2", "generation": "1"}},
        ])
        self.assertEqual(frames[2]["live_ball_count"], 3)
        self.assertEqual([r["state"]["ball"]["ballId"] for r in frames[2]["records"]], ["-2", "42"])
        self.assertEqual(frames[3]["outcomes"][1]["ball"], {"ballId": "42", "generation": "2"})
        self.assertEqual(frames[3]["outcomes"][2]["code"], "NOT_FOUND")

    def test_native_collision_couples_the_two_balls(self):
        other = {"ballId": "43", "generation": "1"}

        def approach(massive):
            return tick(
                {"spawn": dict(SHIP, positionM={"x": -10}, velocityMps={"x": 80}, isMassive=massive)},
                {"spawn": dict(SHIP, objectId="43", positionM={"x": 10}, velocityMps={"x": -80}, isMassive=massive)},
                control(BALL, gotoDirection={"x": 1}),
                control(other, gotoDirection={"x": -1}),
            )

        run = self.run_driver([RESET, approach(True), RESET, approach(False)])
        _, collision, _, pass_through = [json.loads(line) for line in run.stdout.splitlines()]
        self.assertLess(collision["records"][0]["state"]["velocityMps"]["x"], 0)
        self.assertGreater(collision["records"][1]["state"]["velocityMps"]["x"], 0)
        self.assertGreater(pass_through["records"][0]["state"]["velocityMps"]["x"], 0)
        self.assertLess(pass_through["records"][1]["state"]["velocityMps"]["x"], 0)

    def test_native_failure_exits_without_a_success_response(self):
        # Send a malformed internal command after a valid spawn in the same tick.
        # The Blue thunk raises TypeError, which must discard the entire response.
        run = self.run_driver([RESET, tick({"spawn": SHIP}, control(BALL, setGlobal="invalid")), tick()], check=False)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(len(run.stdout.splitlines()), 1)
        self.assertEqual(json.loads(run.stdout)["tick"], "0")
        self.assertIn("TypeError", run.stderr)


if __name__ == "__main__":
    unittest.main()
