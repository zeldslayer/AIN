import copy
import json
import os
from pathlib import Path
import subprocess
import unittest
import gate as g

def fixtures():
    paths=g.MODIFIED|{g.M,g.AUTH,g.CLOSE,g.E}
    local=os.getenv("S01_LOCAL_FIXTURES")
    if local:
        if os.getenv("GITHUB_ACTIONS")=="true": raise RuntimeError("fixture local prohibida en CI")
        folder=Path(local)
        return ({p:(folder/"base"/p).read_bytes() for p in g.MODIFIED},
                {p:(folder/("base" if p==g.M else "out")/p).read_bytes() for p in paths})
    def read(ref,p): return subprocess.check_output(["git","show",ref+":"+p],cwd=g.ROOT)
    return {p:read(g.BASE,p) for p in g.MODIFIED},{p:read("HEAD",p) for p in paths}

class GateTests(unittest.TestCase):
    def setUp(self):
        self.before,self.data=fixtures()
    def mutate(self,p,fn):
        value=json.loads(self.data[p]);fn(value)
        self.data[p]=json.dumps(value,ensure_ascii=False).encode()
    def test_exact_acceptance(self):
        g.semantics(self.before,self.data)
    def test_other_ticket_not_closed(self):
        self.mutate(g.G,lambda x:next(t for t in x["tickets"] if t["id"]=="AIN-04").update(status="closed"))
        with self.assertRaisesRegex(ValueError,"grafo distinto"):g.semantics(self.before,self.data)
    def test_dependency_not_removed(self):
        self.mutate(g.G,lambda x:next(t for t in x["tickets"] if t["id"]=="AIN-04")["blocked_by"].remove("AIN-S04"))
        with self.assertRaisesRegex(ValueError,"grafo distinto"):g.semantics(self.before,self.data)
    def test_no_false_manual_pass(self):
        self.mutate(g.M,lambda x:x["manual"][3].update(resultado="PASS"))
        with self.assertRaisesRegex(ValueError,"matriz R3"):g.semantics(self.before,self.data)
    def test_owner_authorization(self):
        self.data[g.AUTH]=b"Autorizo fusionar"
        with self.assertRaisesRegex(ValueError,"autorización literal"):g.semantics(self.before,self.data)
    def test_no_ci_failure_promoted(self):
        self.mutate(g.E,lambda x:x["jobs"][1].update(conclusion="failure"))
        with self.assertRaisesRegex(ValueError,"CI bilateral"):g.semantics(self.before,self.data)
    def test_history_preserved(self):
        self.data[g.P]=b"historia eliminada"
        with self.assertRaisesRegex(ValueError,"historia continuidad"):g.semantics(self.before,self.data)
    def test_route_exact(self):
        env=dict(GITHUB_EVENT_NAME="pull_request",GITHUB_REPOSITORY="zeldslayer/AIN",GITHUB_HEAD_REF=g.BRANCH,GITHUB_BASE_REF="main",S01_PR_BASE=g.MAIN,S01_PR_HEAD="head")
        g.route(env,"head")
        for k in env:
            bad=copy.copy(env);bad[k]="incorrecto"
            with self.assertRaisesRegex(ValueError,"ruta PR"):g.route(bad,"head")
    def test_immutable_product_and_inventory(self):
        before={p:("100644","blob","a") for p in g.MODIFIED|{"codigo/ain/domain.py"}}
        after={**before,**{p:("100644","blob","b") for p in g.MODIFIED|g.ADDED}}
        g.validate_diff(before,after)
        after["codigo/ain/domain.py"]=("100644","blob","other")
        with self.assertRaisesRegex(ValueError,"blob protegido"):g.validate_diff(before,after)
    def test_unexpected_new_file(self):
        before={p:("100644","blob","a") for p in g.MODIFIED}
        after={p:("100644","blob","b") for p in g.MODIFIED|g.ADDED|{"unexpected"}}
        with self.assertRaisesRegex(ValueError,"inventario"):g.validate_diff(before,after)
