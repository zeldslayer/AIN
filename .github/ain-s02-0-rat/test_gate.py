import json
import unittest
from gate import (ADDED,MODIFIED,AUTH,AUTH_TEXT,CLOSE,PLAN,IDS,sha,validate_diff,verify_ratification,route)

class GateTests(unittest.TestCase):
    def setUp(self):
        self.before={p:("100644","blob","a") for p in MODIFIED|{"codigo/ain/domain.py",PLAN}}
        self.after={**self.before,**{p:("100644","blob","b") for p in ADDED|MODIFIED}}
        raw=(AUTH_TEXT+"\n").encode()
        ref={"ruta":AUTH,"sha256":sha(raw),"desde":1,"hasta":1}
        self.closure={"lote":"AIN-S02-0-RAT","texto_respuesta":AUTH_TEXT,"respuesta":ref,
                      "resultados":[{"id":i,"estado":"aprobacion_explicita","evidencia":ref} for i in IDS]}
        self.data={AUTH:raw,CLOSE:json.dumps(self.closure).encode(),
                   PLAN:json.dumps({"lote":"AIN-S02-0-RAT","ids_esperados":IDS,"decisiones":[{"id":i} for i in IDS]}).encode()}
    def test_exact(self):
        validate_diff(self.before,self.after)
        verify_ratification(self.data)
    def test_protected(self):
        self.after[PLAN]=("100644","blob","bad")
        with self.assertRaises(ValueError): validate_diff(self.before,self.after)
    def test_extra(self):
        self.after["extra"]=("100644","blob","bad")
        with self.assertRaises(ValueError): validate_diff(self.before,self.after)
    def test_missing(self):
        self.after.pop(CLOSE)
        with self.assertRaises(ValueError): validate_diff(self.before,self.after)
    def test_partial_or_rejected(self):
        self.closure["resultados"].pop()
        self.data[CLOSE]=json.dumps(self.closure).encode()
        with self.assertRaises(ValueError): verify_ratification(self.data)
        self.closure["resultados"].append({"id":"S02.5","estado":"rechazo","evidencia":self.closure["respuesta"]})
        self.data[CLOSE]=json.dumps(self.closure).encode()
        with self.assertRaises(ValueError): verify_ratification(self.data)
    def test_route(self):
        env=dict(GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",GITHUB_REF="refs/heads/ain-s02/s02-0-rat",GITHUB_SHA="head")
        route(env,"head")
        env["GITHUB_REF"]="refs/heads/main"
        with self.assertRaises(ValueError): route(env,"head")
