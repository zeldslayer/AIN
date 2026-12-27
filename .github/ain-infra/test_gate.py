"""Regresión de la interfaz CLI del gate con objetos Git reales y sin tocar ramas."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / '.github/ain-infra/gate.py'
HEAD = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], text=True).strip()

def git(*args, env=None, data=None):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], env=env, input=data).decode().strip()

def run_gate(ref, env=None):
    return subprocess.run([sys.executable, '-B', str(GATE), '--repo', str(ROOT),
                           '--ref', ref, '--integrity-only'],
                          capture_output=True, text=True, encoding='utf-8', env=env)

def altered(*args):
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp)/'index'))
        git('read-tree', HEAD, env=env)
        git('update-index', *args, env=env)
        return git('write-tree', env=env)

class GateTests(unittest.TestCase):
    def test_exact_candidate_passes(self):
        result = run_gate(HEAD)
        self.assertEqual(result.returncode, 0, result.stdout+result.stderr)
        self.assertIn('PASS: 1051 archivos sellados intactos', result.stdout)

    def test_archive_preserves_bytes_with_autocrlf_enabled(self):
        env = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='core.autocrlf',
                   GIT_CONFIG_VALUE_0='true')
        result = run_gate(HEAD, env=env)
        self.assertEqual(result.returncode, 0, result.stdout+result.stderr)

    def test_protected_file_change_is_rejected(self):
        blob = git('hash-object', '-w', '--stdin', data=b'alterado\n')
        result = run_gate(altered('--cacheinfo', f'100644,{blob},codigo/requirements.txt'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('contenido sellado', result.stderr)

    def test_protected_file_deletion_is_rejected(self):
        result = run_gate(altered('--force-remove', 'codigo/requirements.txt'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('contenido sellado', result.stderr)

    def test_unlisted_file_is_rejected(self):
        blob = git('hash-object', '-w', '--stdin', data=b'extra\n')
        result = run_gate(altered('--add', '--cacheinfo', f'100644,{blob},.github/extra.txt'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('inventario de infraestructura', result.stderr)

    def test_missing_infrastructure_is_rejected(self):
        result = run_gate(altered('--force-remove', '.github/workflows/ain-ci.yml'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('inventario de infraestructura', result.stderr)

    def test_ratification_tamper_is_rejected(self):
        blob = git('hash-object', '-w', '--stdin', data=b'alterada\n')
        result = run_gate(altered('--cacheinfo', f'100644,{blob},continuidad/fuentes/WF-INFRA-01-CI_RESPUESTA.md'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('ratificación C01 alterada', result.stderr)

    def test_changed_mode_is_rejected(self):
        result = run_gate(altered('--chmod=+x', '.github/ain-infra/gate.py'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('modo de infraestructura', result.stderr)

if __name__ == '__main__':
    unittest.main(verbosity=2)
