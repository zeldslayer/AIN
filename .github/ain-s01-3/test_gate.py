import unittest
from gate import validate_diff, validate_event, validate_population, validate_authorization

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BRANCH='ain-s01/s01-3'
REPO='zeldslayer/AIN'
ADDED={'continuidad/fuentes/AIN-S01-3-3_RESPUESTA.md','continuidad/fuentes/AIN-S01-3-3_PROPUESTA.md',
       'continuidad/planes/AIN-S01-3-3.json','continuidad/cierres/AIN-S01-3-3.json',
       'codigo/tests/test_s01_variant.py','.github/workflows/ain-s01-3.yml',
       '.github/ain-s01-3/gate.py','.github/ain-s01-3/run_ci.py','.github/ain-s01-3/test_gate.py',
       '.github/ain-s01-3/README.md','.github/ain-s01-3/REGISTRO_REVISION.json',
       '.github/ain-s01-3/TDD.txt','.github/ain-s01-3/profile.json'}
MODIFIED={'codigo/ain/domain.py','INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml'}

class GateTests(unittest.TestCase):
    def setUp(self):
        self.base={**{p:('100644','blob','old') for p in MODIFIED},'codigo/ain/catalog.py':('100644','blob','protected')}
        self.current={**self.base,**{p:('100644','blob','new') for p in ADDED|MODIFIED}}
        self.pr={'pull_request':{'head':{'repo':{'full_name':REPO},'ref':BRANCH,'sha':'abc'},'base':{'repo':{'full_name':REPO},'ref':'main','sha':MAIN}}}
    def test_exact_diff(self):
        validate_diff(self.base,self.current)
    def test_persistence_protected(self):
        self.current['codigo/ain/catalog.py']=('100644','blob','changed')
        with self.assertRaises(ValueError): validate_diff(self.base,self.current)
    def test_unknown_or_missing_or_mode(self):
        for mutation in ({'new':('100644','blob','bad')},{next(iter(ADDED)):('100755','blob','bad')}):
            with self.assertRaises(ValueError): validate_diff(self.base,{**self.current,**mutation})
        del self.current[next(iter(ADDED))]
        with self.assertRaises(ValueError): validate_diff(self.base,self.current)
    def test_push_route(self):
        validate_event('push','refs/heads/'+BRANCH,REPO,'abc',MAIN,'abc',{})
        for ref,head,main in [('refs/heads/other','abc',MAIN),('refs/heads/'+BRANCH,'wrong',MAIN),('refs/heads/'+BRANCH,'abc','wrong')]:
            with self.assertRaises(ValueError): validate_event('push',ref,REPO,head,main,'abc',{})
    def test_pr_route(self):
        validate_event('pull_request','refs/pull/7/merge',REPO,'abc',MAIN,'merge',self.pr)
        self.pr['pull_request']['head']['repo']['full_name']='fork/AIN'
        with self.assertRaises(ValueError): validate_event('pull_request','refs/pull/7/merge',REPO,'abc',MAIN,'merge',self.pr)
    def test_pr_base_and_head(self):
        for key,value in [('sha','wrong'),('ref','other')]:
            pr=self.pr['pull_request']['base']
            old=pr[key];pr[key]=value
            with self.assertRaises(ValueError): validate_event('pull_request','refs/pull/7/merge',REPO,'abc',MAIN,'merge',self.pr)
            pr[key]=old
        with self.assertRaises(ValueError): validate_event('pull_request','refs/pull/7/merge',REPO,'wrong',MAIN,'merge',self.pr)
    def test_population(self):
        validate_population('PASS: C01 — 69 lotes, 355 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)','salida')
        with self.assertRaises(ValueError): validate_population('68 lotes, 354 registros, 0 pendientes','salida')
    def test_authorization(self):
        with self.assertRaises(ValueError): validate_authorization(b'approval')
    def test_workflow_hashes(self):
        from gate import validate_workflows
        with self.assertRaises(ValueError):
            validate_workflows(b'workflow sin runner', b'push sin runner')
