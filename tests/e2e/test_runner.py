"""Regression checks for the external test driver. Run with unittest discovery."""

import sys
import tempfile
import unittest
from pathlib import Path

from runtime import Context, ProtocolError, RemoteError, Unavailable


class AdapterContract(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)

    def context(self, code, **settings):
        channel = {"argv": [sys.executable, "-u", "-c", code], **settings}
        ctx = Context({"channels": {"probe": channel}}, self.directory)
        self.addCleanup(ctx.close)
        return ctx

    def test_persistent_session_delivers_raw_observations_and_preserves_large_ids(self):
        code = """import json,sys
for n,line in enumerate(sys.stdin):
    req=json.loads(line)
    print(json.dumps({"result":[n,req["id"]]}),flush=True)
"""
        ctx = self.context(code)
        self.assertEqual(
            ctx.call("probe", "read", id="9007199254740993"), [0, "9007199254740993"]
        )
        self.assertEqual(
            ctx.call("probe", "read", id="9007199254740994"), [1, "9007199254740994"]
        )

    def test_missing_channel_is_unavailable(self):
        with self.assertRaises(Unavailable):
            Context({}, self.directory).call("absent", "read")

    def test_adapter_failing_on_shutdown_invalidates_its_successful_reply(self):
        ctx = self.context("import sys; input(); print('{\"result\":42}',flush=True); sys.stdin.read(); sys.exit(7)")
        self.assertEqual(ctx.call("probe","read"),42)
        with self.assertRaisesRegex(ProtocolError,"7"):
            ctx.close()

    def test_an_instrument_without_the_requested_capability_is_reported_as_unavailable(self):
        from run import execute
        ctx = self.context('input(); print(\'{"error":{"code":"UNSUPPORTED_CAPABILITY","message":"no fault injector"}}\')')
        result=execute(lambda test: test.call("probe","inject"),ctx.config,False)
        self.assertEqual((result["status"],result["detail"]),("unavailable","no fault injector"))

    def test_overlay_profiles_preserve_other_channels_and_replace_argument_vectors(self):
        from run import load_profiles
        first,second=self.directory/"a.json",self.directory/"b.json"
        first.write_text('{"channels":{"original":{"argv":["original"]},"candidate":{"argv":["old","--flag"],"timeoutSeconds":10}}}')
        second.write_text('{"channels":{"candidate":{"argv":["new"]}}}')
        self.assertEqual(load_profiles([first,second])["channels"],
                         {"original":{"argv":["original"]},"candidate":{"argv":["new"],"timeoutSeconds":10}})

    def test_malformed_peer_never_supplies_a_successful_observation(self):
        ctx = self.context("input(); print('garbage')")
        with self.assertRaises(ProtocolError):
            ctx.call("probe", "read")

    def test_operation_error_keeps_its_public_status(self):
        ctx = self.context(
            'input(); print(\'{"error":{"code":"NOT_FOUND","message":"no ship"}}\')'
        )
        with self.assertRaises(RemoteError) as error:
            ctx.call("probe", "read")
        self.assertEqual(error.exception.code, "NOT_FOUND")

    def test_missing_response_expires_and_cannot_be_consumed_by_the_next_request(self):
        ctx = self.context("import time; input(); time.sleep(10)", timeoutSeconds=0.1)
        with self.assertRaises(ProtocolError):
            ctx.call("probe", "read")
        with self.assertRaises(ProtocolError):
            ctx.call("probe", "read")
