"""Regresiones de la frontera de inventario de PQA; no pruebas de producto."""
import unittest
import pathlib
import subprocess
import tempfile
from gate import ADDED, MODIFIED, validate_diff, inventory, export

class DocumentaryGateTests(unittest.TestCase):
    def setUp(self):
        self.base = {p: ('100644','blob','before') for p in MODIFIED}
        self.base['codigo/ain/domain.py'] = ('100644','blob','protected')
        self.base['continuidad/fuentes/historica.md'] = ('100644','blob','protected')
        self.candidate = dict(self.base)
        self.candidate.update({p:('100644','blob','new') for p in MODIFIED|ADDED})
    def test_exact_overlay(self):
        validate_diff(self.base,self.candidate)
    def test_code_change_rejected(self):
        self.candidate['codigo/ain/domain.py']=('100644','blob','changed')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_history_change_rejected(self):
        self.candidate['continuidad/fuentes/historica.md']=('100644','blob','changed')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_missing_file_rejected(self):
        del self.candidate[next(iter(ADDED))]
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_unexpected_file_rejected(self):
        self.candidate['extra.txt']=('100644','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_mode_change_rejected(self):
        self.candidate[next(iter(ADDED))]=('100755','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_archive_preserves_blob_bytes_with_autocrlf(self):
        with tempfile.TemporaryDirectory() as d:
            repo=pathlib.Path(d)
            def git(*args):
                return subprocess.check_output(['git','-C',d,*args],stderr=subprocess.STDOUT)
            git('init','-q')
            git('config','user.name','PQA fixture')
            git('config','user.email','fixture@example.invalid')
            git('config','core.autocrlf','true')
            (repo/'readme.md').write_bytes(b'first\nsecond\n')
            git('add','readme.md')
            git('commit','-qm','fixture')
            data=export(repo,'HEAD',inventory(repo,'HEAD'),repo)
            self.assertEqual(data['readme.md'],b'first\nsecond\n')
if __name__=='__main__':
    unittest.main()
