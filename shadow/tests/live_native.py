"""Compatibility checks to run under the packaged Carbon interpreter."""

import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import destiny
from destiny.net.server import Actions, BubbleUpdater, ParkUpdateBatcher, Ticker

from shadow.capture import read
from shadow.contract import ContractError
from shadow.live_ticker import TickerCapture


class Network:
    def singlecast(self, _):
        pass

    def narrowcast(self, _):
        pass


class Interest:
    def get_interested_client_ids_for_ball(self, _):
        return []

    def get_interested_character_ids_for_ball(self, _):
        return []


class TestServerCapture(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.path = Path(self.directory.name) / "live.ndjson"
        self.park = destiny.Ballpark()
        self.park.isMaster = True
        self.park.solarsystemID = 42
        self.actions = Actions(self.park)
        self.capture = TickerCapture(self.path, "ticker integration test", "test", self.park)
        self.updates = ParkUpdateBatcher(
            self.park, Network(), Interest(), Interest(), BubbleUpdater(self.park),
        )
        self.ticker = Ticker(self.park, object(), self.actions, self.updates, self.capture)

    def tearDown(self):
        self.capture.capture.abort()
        self.capture.capture.thread.join(1)
        self.park.ClearAll()
        self.directory.cleanup()

    def spawn(self, observed=True):
        args = (9007199254740993, 13000000.0, 3.0, 50.0, True, False, False, True,
                False, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.9, 0.75)
        if observed:
            return self.ticker.shadow_native_call("AddBall", self.park.AddBall, *args)
        return self.park.AddBall(*args)

    def tick(self):
        self.ticker.tick()
        self.park.Evolve()
        self.updates.send_batch()

    def test_existing_ticker_observes_committed_actions_and_native_state(self):
        original = self.spawn()
        self.actions.go_to_point(original.id, 1000.0, 40.0, 10.0)
        self.actions.set_speed_fraction(original.id, 0.62)
        self.tick()
        self.tick()
        self.actions.remove_ball(original.id)
        replacement = self.spawn()
        self.actions.go_to_direction(replacement.id, 0.0, 1.0, 0.0)
        self.tick()
        self.capture.seal()
        header, frames, _, coverage = read(self.path)
        self.assertEqual(header["source"], "live")
        self.assertEqual(coverage["ticks"], 3)
        self.assertEqual(coverage["commands"], 6)
        self.assertEqual(frames[1][1]["outcomes"][0]["ball"]["ballId"], "9007199254740993")
        self.assertEqual(frames[3][1]["outcomes"][1]["ball"]["generation"], "2")
        if evidence := os.environ.get("DESTINY_SHADOW_TEST_CAPTURE"):
            shutil.copyfile(self.path, evidence)

    def test_unobserved_native_mutation_discards_capture_and_tick_still_runs(self):
        ball = self.spawn(observed=False)
        self.actions.go_to_point(ball.id, 1000.0, 40.0, 10.0)
        self.tick()
        self.assertEqual(ball.mode, destiny.DSTBALL_GOTO)
        self.assertEqual(self.park.currentTime, 1)
        with self.assertRaisesRegex(ContractError, "outside the observed action boundary"):
            self.capture.seal()
        self.assertFalse(self.path.exists())

    def test_unsupported_queued_mutation_does_not_change_action_behavior(self):
        ball = self.spawn()
        self.actions.set_ball_mass(ball.id, 4_000_000.0)
        self.tick()
        self.assertEqual(ball.mass, 4_000_000.0)
        with self.assertRaisesRegex(ContractError, "unsupported native action SetBallMass"):
            self.capture.seal()
        self.assertFalse(self.path.exists())

    def test_untracked_property_update_invalidates_even_with_same_live_inventory(self):
        ball = self.spawn()
        ball.maxVelocity = 11.0
        self.tick()
        self.assertEqual(ball.maxVelocity, 11.0)
        with self.assertRaisesRegex(ContractError, "outside the observed action boundary"):
            self.capture.seal()
        self.assertFalse(self.path.exists())

    def test_missing_post_tick_discards_capture(self):
        self.spawn()
        self.ticker.tick()
        self.park.Evolve()
        with self.assertRaisesRegex(ContractError, "missing post-tick"):
            self.capture.seal()
        self.assertFalse(self.path.exists())


if __name__ == "__main__":
    unittest.main()
