"""Image and host-Kubernetes contracts; no Rust workflow launcher rebuild needed."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class PlatformContract(unittest.TestCase):
    def test_project_images_use_headless_cachyos(self):
        for name in ('services/Dockerfile', 'services/native/Dockerfile'):
            dockerfile = (ROOT / name).read_text()
            self.assertIn('FROM cachyos/cachyos:latest', dockerfile)
            self.assertNotIn('apt-get', dockerfile)
            self.assertNotIn('trixie-slim', dockerfile)
            for desktop in ('plasma-desktop', 'gnome-shell', 'xorg-server', 'tk-dev'):
                self.assertNotIn(desktop, dockerfile)

    def test_service_inherits_cachyos_native(self):
        self.assertIn('FROM ${NATIVE_IMAGE} AS service-runtime',
                      (ROOT / 'services/Dockerfile').read_text())
        self.assertIn('FROM runtime-deps AS native-runtime',
                      (ROOT / 'services/native/Dockerfile').read_text())

    def test_local_kubernetes_runs_as_host_service(self):
        setup = (ROOT / 'tools/Install-HostK3s.ps1').read_text()
        self.assertIn('systemctl enable --now k3s', setup)
        self.assertIn('systemd-detect-virt --container', setup)
        self.assertIn('/etc/rancher/k3s/k3s.yaml', setup)
        self.assertNotIn('kind create', setup)
        self.assertNotIn('docker run', setup)

    def test_ci_verifies_runtime_distro(self):
        workflow = (ROOT / '.github/workflows/destiny-shadow.yml').read_text()
        self.assertIn('Verify CachyOS runtime and absence of desktop packages', workflow)
        self.assertIn('cachyos-keyring', workflow)


if __name__ == '__main__':
    unittest.main()
