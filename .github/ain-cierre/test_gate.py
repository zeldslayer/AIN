"""Pruebas negativas V2 mediante árboles temporales, nunca ramas."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
GATE=ROOT/'.github/ain-cierre/gate.py'
def git(*args,env=None,data=None):
    return subprocess.check_output(['git','-C',str(ROOT),*args],env=env,input=data).decode().strip()
HEAD=git('rev-parse','HEAD')

def run(ref,env=None):
    return subprocess.run([sys.executable,'-B',str(GATE),'salida','--repo',str(ROOT),
                           '--ref',ref,'--integrity-only'],
                          capture_output=True,text=True,encoding='utf-8',env=env)
def altered(*args):
    with tempfile.TemporaryDirectory() as temp:
        env=dict(os.environ,GIT_INDEX_FILE=str(Path(temp)/'index'))
        git('read-tree',HEAD,env=env)
        git('update-index',*args,env=env)
        return git('write-tree',env=env)
def changed(path):
    blob=git('hash-object','-w','--stdin',data=b'alterado\n')
    return altered('--add','--cacheinfo',f'100644,{blob},{path}')

class GateV2Tests(unittest.TestCase):
    def test_exact_candidate(self):
        r=run(HEAD)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertIn('PASS: diff exacto',r.stdout)
    def test_checkout_crlf_does_not_change_export(self):
        env=dict(os.environ,GIT_CONFIG_COUNT='1',GIT_CONFIG_KEY_0='core.autocrlf',GIT_CONFIG_VALUE_0='true')
        r=run(HEAD,env)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
    def rejects(self,ref,expected):
        r=run(ref)
        self.assertNotEqual(r.returncode,0,r.stdout)
        self.assertIn(expected,r.stderr)
    def test_product_change(self):
        self.rejects(changed('codigo/requirements.txt'),'diff V2')
    def test_original_gate_change(self):
        self.rejects(changed('.github/ain-infra/gate.py'),'diff V2')
    def test_extra_path(self):
        self.rejects(changed('.github/unauthorized.txt'),'inventario V2')
    def test_missing_source(self):
        self.rejects(altered('--force-remove','continuidad/fuentes/AIN-03-CIERRE_RESPUESTA.md'),'inventario V2')
    def test_response_tampered(self):
        self.rejects(changed('continuidad/fuentes/AIN-03-CIERRE_RESPUESTA.md'),'perfil/huellas V2')
    def test_graph_tampered(self):
        self.rejects(changed('.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json'),'perfil/huellas V2')
    def test_mode_change(self):
        self.rejects(altered('--chmod=+x','.github/ain-cierre/gate.py'),'modo V2')
    def test_modified_path_restored_to_base(self):
        blob=git('rev-parse','6e124bfa5db8540fc75d47920dc55406dd79fac0:INICIO_SIGUIENTE_CHAT.md')
        self.rejects(altered('--cacheinfo',f'100644,{blob},INICIO_SIGUIENTE_CHAT.md'),'diff V2')
if __name__=='__main__':
    unittest.main(verbosity=2)
