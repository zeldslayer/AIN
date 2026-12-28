"""Exercise the actual historical test under a Git checkout configured for CRLF."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from replay import exact_checkout

ROOT = Path(__file__).resolve().parents[2]
FILES = (
    '.github/ain-s01-5-plan/gate.py',
    '.github/ain-s01-5-plan/test_gate.py',
    'continuidad/planes/AIN-S01-5-PLAN.json',
    'continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md',
    '.github/ain-s01-4-cierre/MATRIZ_T04.json',
)

class ReplayTests(unittest.TestCase):
    def test_pending_with_crlf_config_preserves_sealed_blob_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'repo'
            root.mkdir()
            def git(*args):
                return subprocess.check_output(['git', *args], cwd=root)
            git('init', '-q')
            git('config', 'core.autocrlf', 'true')
            git('config', 'user.name', 'AIN test')
            git('config', 'user.email', 'ain-test@example.invalid')
            for path in FILES:
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(subprocess.check_output(['git', 'show', 'HEAD:'+path], cwd=ROOT))
            git('add', '.')
            git('commit', '-qm', 'sealed historical fixture')
            sha = git('rev-parse', 'HEAD').decode().strip()
            with exact_checkout(root, sha) as (view, env):
                result = subprocess.run([sys.executable, '-B', '-m', 'unittest',
                                         'test_gate.GateTests.test_pending'],
                                        cwd=view / '.github/ain-s01-5-plan', env=env,
                                        capture_output=True, text=True, encoding='utf-8')
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                for path in FILES:
                    self.assertEqual((view / path).read_bytes(), git('show', 'HEAD:'+path))
            self.assertEqual(git('config', '--local', 'core.autocrlf').strip(), b'true')
            self.assertFalse(view.exists())

if __name__ == '__main__':
    unittest.main()
