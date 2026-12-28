import json
import subprocess
import unittest
from pathlib import Path
import gate

ROOT=Path(__file__).resolve().parents[2]
def load(path):
    return subprocess.check_output(["git","show","HEAD:"+path],cwd=ROOT)

class GateTests(unittest.TestCase):
    def setUp(self):
        self.matrix=json.loads(load(gate.DIR+'MATRIZ_T05.json'))
        self.evidence=json.loads(load(gate.DIR+'EVIDENCIA_CI_ENTRADA.json'))
        self.data={p:load(p) for p in (gate.PLAN,gate.RESPONSE,gate.CLOSE,gate.PROPOSAL)}
        self.before={'INICIO_SIGUIENTE_CHAT.md':('100644','blob','old'),'codigo/ain/common_query.py':('100644','blob','protected')}
        self.after={**self.before,**{p:('100644','blob','new') for p in gate.ADDED|gate.MODIFIED}}
    def test_diff(self):
        gate.validate_diff(self.before,self.after)
    def test_scope(self):
        for path,value in [('codigo/ain/common_query.py',('100644','blob','changed')),('extra',('100644','blob','new')),('INICIO_SIGUIENTE_CHAT.md',('100755','blob','new'))]:
            with self.assertRaises(ValueError):gate.validate_diff(self.before,{**self.after,path:value})
        missing=dict(self.after);missing.pop(next(iter(gate.ADDED)))
        with self.assertRaises(ValueError):gate.validate_diff(self.before,missing)
    def test_event(self):
        gate.validate_event('push','refs/heads/'+gate.BRANCH,gate.REPO,'sha',gate.MAIN,'sha')
        for args in [('pull_request','refs/heads/'+gate.BRANCH,gate.REPO,'sha',gate.MAIN,'sha'),('push','refs/heads/main',gate.REPO,'sha',gate.MAIN,'sha'),('push','refs/heads/'+gate.BRANCH,gate.REPO,'sha','wrong','sha')]:
            with self.assertRaises(ValueError):gate.validate_event(*args)
    def test_population(self):
        for mode,count in gate.POP.items():
            gate.validate_population(mode,'PASS: C01 — '+count+'; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError):gate.validate_population('salida','PASS: C01 — 82 lotes, 374 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
    def test_authorization(self):gate.validate_authorization(self.data)
    def test_literal(self):
        plan=json.loads(self.data[gate.PLAN]);plan['origen']+=' alterado'
        for path,changed,msg in ((gate.RESPONSE,self.data[gate.RESPONSE]+b'extra','respuesta literal alterada'),(gate.PROPOSAL,self.data[gate.PROPOSAL]+b'extra','propuesta original alterada'),(gate.PLAN,json.dumps(plan).encode(),'plan original alterado')):
            altered={**self.data,path:changed}
            with self.subTest(path=path),self.assertRaisesRegex(ValueError,msg):gate.validate_authorization(altered)
    def test_disposition(self):
        c=json.loads(self.data[gate.CLOSE]);c['resultados'][0]['estado']='pendiente'
        self.data[gate.CLOSE]=json.dumps(c).encode()
        with self.assertRaises(ValueError):gate.validate_authorization(self.data)
    def test_matrix(self):gate.validate_matrix(self.matrix)
    def test_reservation(self):
        self.matrix['reserva']['estado']='PASS'
        with self.assertRaises(ValueError):gate.validate_matrix(self.matrix)
    def test_matrix_evidence(self):
        self.matrix['casos'][0]['pruebas']=['test_inventado']
        with self.assertRaises(ValueError):gate.validate_matrix(self.matrix)
    def test_ci(self):gate.validate_ci(self.evidence,self.matrix)
    def test_ci_failed(self):
        self.evidence['jobs'][0]['conclusion']='failure'
        with self.assertRaises(ValueError):gate.validate_ci(self.evidence,self.matrix)
    def test_ci_lost_test(self):
        self.evidence['jobs'][0]['entries'].pop('test_fixture_commits_rolls_back_and_closes')
        with self.assertRaises(ValueError):gate.validate_ci(self.evidence,self.matrix)
    def test_profile(self):
        data={p:b'x' for p in gate.ADDED|gate.MODIFIED}
        profile=gate.expected_profile(data)
        gate.validate_profile(profile,data)
        data['INICIO_SIGUIENTE_CHAT.md']=b'y'
        with self.assertRaises(ValueError):gate.validate_profile(profile,data)
