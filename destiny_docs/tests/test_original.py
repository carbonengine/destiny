"""Acceptance examples drawn from actual, hash-pinned original Destiny files."""
import unittest

from destiny_docs.extract import extract_source
from destiny_docs.inventory import inventory_sources, original_tree
from destiny_docs.validation import validate_extraction


class OriginalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = inventory_sources()

    def source(self, path):
        result = extract_source(path, (original_tree() / path).read_bytes())
        validate_extraction(result)
        return result["records"]

    def test_original_file_denominator(self):
        self.assertEqual(len(self.files), 77)
        self.assertIn("src/IBall.h", {f["path"] for f in self.files})
        self.assertNotIn("include/destiny_bevy_compat.hpp", {f["path"] for f in self.files})

    def test_vector_fields_quaternion_overloads_and_interfaces(self):
        records = self.source("src/Vector3d.h")
        self.assertTrue({"x", "y", "z"} <= {r["name"] for r in records if r["kind"] == "field"})
        self.assertTrue(any(r["name"] == "operator const double*" for r in records))
        q = self.source("src/Quaternion.h")
        self.assertEqual(len([r for r in q if r["kind"] == "constructor"]), 4)
        interface = self.source("include/IEveBallpark.h")
        self.assertTrue({"IEveBallpark", "Delta", "DeltaVel", "GetUnitBase", "SetUnitBase"} <= {r["name"] for r in interface})

    def test_disabled_macros_and_cpp_test_definitions(self):
        version = self.source("src/version.h")
        self.assertEqual(len([r for r in version if r["name"] == "EVEFILENAME" and r["kind"] == "macro_definition"]), 2)
        resources = self.source("src/resource.h")
        self.assertTrue(any(r["name"] == "_APS_NEXT_RESOURCE_VALUE" for r in resources))
        tests = self.source("tests/TestPartition.cpp")
        self.assertTrue(any(r["name"] == "PartitionKeyHash.SeparatesCoordinatesThatPreviouslyCollided" for r in tests))

    def test_settings_macro_declared_types(self):
        records = self.source("src/Settings.h")
        self.assertTrue({"SettingsConfiguration", "GlobalSettings"} <= {r["name"] for r in records if r["kind"] == "class"})

    def test_reviewed_original_source_fidelity(self):
        records = self.source("src/OrientedBox.cpp")
        self.assertEqual(next(r for r in records if r["name"] == "corner")["kind"], "local")
        records = self.source("src/Partition.h")
        self.assertEqual(next(r for r in records if r["name"] == "combine")["kind"], "local")
        records = self.source("src/Ballpark.cpp")
        self.assertFalse(any(r["kind"] == "local" and r.get("type") == "else" for r in records))
        records = self.source("src/Ball.h")
        tracking = next(r for r in records if r["name"] == "mTrackingPtr")
        self.assertFalse(any("pointer to ball owner" in c["text"] for c in tracking["comments"]))
        self.source("src/Partition.cpp")
        self.source("tests/StdAfx.cpp")
    def test_python_macro_candidates_across_original_snapshot(self):
        records = [r for f in self.files for r in self.source(f["path"])]
        for name, count in {"Py_RETURN_NONE": 12, "PyTuple_SET_ITEM": 37, "PyList_SET_ITEM": 9, "Py_DECREF": 73, "Py_INCREF": 68}.items():
            self.assertEqual(len([r for r in records if r["kind"] == "macro_use" and r["name"] == name]), count, name)
