import json
import unittest
from gate import ADDED, MODIFIED, BASE, AUTH, AUTH_TEXT, CLOSE, verify_authorization, validate_diff, route

class GateTests(unittest.TestCase):
    def setUp(self):
        self.before={p:("100644","blob","a") for p in MODIFIED|{"codigo/ain/domain.py","continuidad/PERFIL_V1.json"}}
        self.after={**self.before,**{p:("100644","blob","b") for p in ADDED|MODIFIED}}
    def test_exact(self):
        validate_diff(self.before,self.after)
    def test_protected(self):
        self.after["codigo/ain/domain.py"]=("100644","blob","bad")
        with self.assertRaises(ValueError): validate_diff(self.before,self.after)
    def test_missing(self):
        self.after.pop(next(iter(ADDED)))
        with self.assertRaises(ValueError): validate_diff(self.before,self.after)
    def test_extra(self):
        self.after["extra"]=("100644","blob","x")
        with self.assertRaises(ValueError): validate_diff(self.before,self.after)
    def test_route(self):
        env=dict(GITHUB_EVENT_NAME="pull_request",GITHUB_REPOSITORY="zeldslayer/AIN",GITHUB_HEAD_REF="ain-s02/s02-0-auditoria",GITHUB_BASE_REF="main",S02_PR_BASE=BASE,S02_PR_HEAD="head")
        route(env,"head")
        env["S02_PR_BASE"]="bad"
        with self.assertRaises(ValueError): route(env,"head")
    def test_closure(self):
        c={"texto_respuesta":AUTH_TEXT,"respuesta":{"ruta":AUTH},"resultados":[{"id":"AIN-S02.0","estado":"aprobacion_explicita"}]}
        data={AUTH:(AUTH_TEXT+"\n").encode(),CLOSE:json.dumps(c).encode()}
        verify_authorization(data)
        c["resultados"][0]["estado"]="rechazo"
        data[CLOSE]=json.dumps(c).encode()
        with self.assertRaises(ValueError): verify_authorization(data)
