#!/usr/bin/env python3
"""Offline regression tests for the Josh binary Cargo installation contract."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent

class InstallerContract(unittest.TestCase):
    def test_test_runner_installs_cli_binary_not_library(self):
        data = (ROOT / 'Test-CarbonGrpc.ps1').read_text()
        lines = [line.strip() for line in data.splitlines() if '& cargo install ' in line]
        self.assertEqual(len(lines), 1)
        self.assertIn('install josh-cli ', lines[0])
        self.assertIn('--bin josh-filter', lines[0])
        self.assertIn('--locked', lines[0])
        self.assertIn('--tag $JoshTag', lines[0])

    def test_migration_pipeline_installs_cli_binary_not_library(self):
        data = (ROOT / 'Import-CarbonGrpc.ps1').read_text()
        lines = [line.strip() for line in data.splitlines() if "'install'," in line and "'--git'," in line]
        self.assertEqual(len(lines), 1)
        self.assertIn("'josh-cli'", lines[0])
        self.assertIn("'--bin', 'josh-filter'", lines[0])
        self.assertIn("'--locked'", lines[0])
        self.assertIn('$JoshTag', lines[0])


    def test_publish_pipeline_mode_supported(self):
        data = (ROOT / 'Import-CarbonGrpc.ps1').read_text()
        self.assertIn('[switch]$PublishPipeline', data)
        self.assertIn('Publish-Pipeline', data)
        self.assertIn("'--only'", data)

    def test_source_backup_auto_recovery_and_fault_injection(self):
        data = (ROOT / 'Import-CarbonGrpc.ps1').read_text()
        self.assertIn('Restore-SourceIfSafe', data)
        self.assertIn('Invoke-FaultPoint', data)
        self.assertIn('DESTINY_JOSH_TEST_FAULTS', data)

    def test_no_inside_checkout_rejection(self):
        data = (ROOT / 'Import-CarbonGrpc.ps1').read_text()
        self.assertNotIn('Pipeline scripts are inside the Destiny repository', data)
        self.assertNotIn('Existing migration package is still inside Destiny', data)

    def test_publish_whitelists_files(self):
        data = (ROOT / 'Import-CarbonGrpc.ps1').read_text()
        for name in ['Import-CarbonGrpc.Tests.ps1','Test-CarbonGrpc.ps1','InstallerContract.Tests.py','GitMechanics.Tests.py','README.md','AUDIT.md']:
            self.assertIn(name, data)
        self.assertIn('PUBLISH_PIPELINE', data)

    def test_fails_closed_on_sensitive_checkpoint_files(self):
        data = (ROOT / 'Import-CarbonGrpc.ps1').read_text()
        self.assertIn('Assert-NoSensitiveStaging', data)



if __name__ == '__main__':
    unittest.main(verbosity=2)
