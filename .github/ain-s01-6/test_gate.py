import copy
import json
from pathlib import Path
import unittest
import gate

HERE=Path(__file__).resolve().parent
class GateTests(unittest.TestCase):
    def setUp(self):
        self.matrix=json.loads((HERE/'MATRIZ_CA.json').read_text(encoding='utf-8'))
        self.evidence=json.loads((HERE/'EVIDENCIA_CI_ENTRADA.json').read_text(encoding='utf-8'))
    def test_real_matrix_and_evidence(self):
        gate.validate_matrix(self.matrix);gate.validate_evidence(self.evidence,self.matrix)
    def test_false_manual_pass(self):
        self.matrix['rows'][6]['estado']='PASS_AUTOMATIZADO'
        with self.assertRaises(ValueError): gate.validate_matrix(self.matrix)
    def test_missing_ca(self):
        self.matrix['rows'].pop()
        with self.assertRaises(ValueError): gate.validate_matrix(self.matrix)
    def test_failed_platform(self):
        self.evidence['jobs'][1]['conclusion']='failure'
        with self.assertRaises(ValueError): gate.validate_evidence(self.evidence,self.matrix)
    def test_missing_test(self):
        self.evidence['jobs'][0]['entries'].clear()
        with self.assertRaises(KeyError): gate.validate_evidence(self.evidence,self.matrix)
    def test_protected_product(self):
        before={'codigo/ain/gui.py':('100644','blob','original'),'INICIO_SIGUIENTE_CHAT.md':('100644','blob','old')}
        after={**before,**{p:('100644','blob','new') for p in gate.ADDED|gate.MODIFIED}}
        gate.validate_diff(before,after)
        after['codigo/ain/gui.py']=('100644','blob','correction')
        with self.assertRaises(ValueError): gate.validate_diff(before,after)
