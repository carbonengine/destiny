"""Compatibility fixtures for the v1 binary protocol. Requires only protoc."""

import struct
import subprocess
import tempfile
import unittest
from pathlib import Path


PROTO_ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "carbon.destiny.v1"


class WireContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        cls.descriptor = Path(scratch.name) / "destiny.pb"
        subprocess.run(
            [
                "protoc",
                f"--proto_path={PROTO_ROOT}",
                "--fatal_warnings",
                "--include_imports",
                f"--descriptor_set_out={cls.descriptor}",
                *sorted((PROTO_ROOT / "carbon/destiny/v1").glob("*.proto")),
            ],
            check=True,
        )

    def convert(self, operation, message, data):
        return subprocess.run(
            [
                "protoc",
                f"--descriptor_set_in={self.descriptor}",
                f"--{operation}={PACKAGE}.{message}",
            ],
            input=data,
            stdout=subprocess.PIPE,
            check=True,
        ).stdout

    def test_match_can_bind_multiple_affinities(self):
        request = self.convert(
            "decode", "PlaceTogetherRequest",
            b"\x08\x2a\x12\x06public\x12\x08fleet-42",
        )
        self.assertIn(b"solar_system_id: 42", request)
        self.assertEqual(
            [line for line in request.splitlines() if line.startswith(b"affinity_keys:")],
            [b'affinity_keys: "public"', b'affinity_keys: "fleet-42"'],
        )

    def test_legacy_ball_id_and_astronomical_position(self):
        # A negative ID outside int32 and sub-metre precision at one AU.
        state = self.convert(
            "decode", "BallState",
            bytes.fromhex("0a 08 08 81 80 80 80 20 10 02 12 09 09")
            + struct.pack("<d", 149_597_870_700.125)
            + bytes.fromhex("1a 00 28 03"),
        )
        self.assertIn(b"ball_id: -4294967297", state)
        self.assertIn(b"generation: 2", state)
        self.assertIn(b"x: 149597870700.125", state)
        self.assertIn(b"mode: BALL_MODE_STOP", state)

    def test_explicit_zero_command_values(self):
        # Wire fragments pin field presence, independently of RPC validation.
        self.assertEqual(
            self.convert("encode", "SpawnBall", b"object_id: 0"),
            bytes.fromhex("10 00"),
        )
        self.assertEqual(
            self.convert("encode", "ControlBall", b"set_speed_fraction: 0"),
            bytes.fromhex("4d 00 00 00 00"),
        )
        self.assertEqual(
            self.convert("encode", "ControlBall", b"set_global: false"),
            bytes.fromhex("50 00"),
        )
        self.assertEqual(
            self.convert("encode", "WarpTo", b"min_range_m: 0"),
            bytes.fromhex("11 00 00 00 00 00 00 00 00"),
        )

    def test_resume_from_tick_zero_is_distinct_from_snapshot(self):
        for request, zero_cursor in (
            ("WatchBallparkRequest", b"\x10\x00"),
            ("WatchViewRequest", b"\x18\x00"),
        ):
            with self.subTest(request=request):
                self.assertEqual(self.convert("encode", request, b""), b"")
                self.assertEqual(self.convert("encode", request, b"after_tick: 0"), zero_cursor)

    def test_relocation_identifies_the_exact_owner_epoch(self):
        request = self.convert(
            "decode", "RelocateMatchRequest",
            bytes.fromhex("0a 07 08 2a 12 01 6d 18 03"),
        )
        self.assertIn(b'expected_authority { solar_system_id: 42 match_id: "m" epoch: 3 }',
                      b" ".join(request.split()))

    def test_binding_discovery_preserves_original_grpc_fields(self):
        legacy = b'''
            simulation_target: "http://[fd00::7]:50051"
            replication_target: "http://replication:50051"
        '''
        full = legacy + b'''
            simulation_endpoints { binding: "grpc" uri: "http://[fd00::7]:50051" }
            simulation_endpoints { binding: "http-protojson" uri: "http://[fd00::7]:8081" }
            replication_endpoints { binding: "grpc" uri: "http://replication:50051" }
            replication_endpoints { binding: "http-protojson" uri: "https://replication.example.com" }
        '''
        encoded = self.convert("encode", "Placement", full)
        self.assertTrue(encoded.startswith(self.convert("encode", "Placement", legacy)))
        decoded = b" ".join(self.convert("decode", "Placement", encoded).split())
        self.assertIn(
            b'simulation_endpoints { binding: "http-protojson" uri: "http://[fd00::7]:8081" }',
            decoded,
        )
        self.assertIn(
            b'replication_endpoints { binding: "http-protojson" uri: "https://replication.example.com" }',
            decoded,
        )

    def test_internal_visibility_and_public_removal(self):
        record = self.convert(
            "decode", "BallRecord", bytes.fromhex("0a 06 0a 04 08 03 10 01 10 00 18 01 20 01"),
        )
        self.assertIn(b"ball_id: -2", record)
        self.assertIn(b"bubble_id: 0", record)
        self.assertIn(b"is_cloaked: true", record)
        frame = self.convert(
            "decode", "WatchViewResponse",
            bytes.fromhex("0a 06 10 02 20 02 30 01 12 04 08 54 10 03 22 04 08 03 10 01"),
        )
        self.assertIn(b"kind: FRAME_KIND_DELTA", frame)
        self.assertIn(b"final_chunk: true", frame)
        fields = b" ".join(frame.split())
        self.assertIn(b"ego { ball_id: 42 generation: 3 }", fields)
        self.assertIn(b"removals { ball_id: -2 generation: 1 }", fields)

    def test_returning_item_has_a_new_lifetime_in_the_same_tick(self):
        frame = self.convert(
            "decode", "WatchViewResponse",
            bytes.fromhex("1a 06 0a 04 08 54 10 02 22 04 08 54 10 01"),
        )
        fields = b" ".join(frame.split())
        self.assertIn(b"upserts { ball { ball_id: 42 generation: 2 } }", fields)
        self.assertIn(b"removals { ball_id: 42 generation: 1 }", fields)
