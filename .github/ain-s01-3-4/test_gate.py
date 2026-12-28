import unittest
from gate import validate_diff, validate_event, validate_population, validate_authorization

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BRANCH='ain-s01/s01-3'
REPO='zeldslayer/AIN'
ADDED={'continuidad/fuentes/AIN-S01-3-4_RESPUESTA.md','continuidad/fuentes/AIN-S01-3-4_PROPUESTA.md',
       'continuidad/planes/AIN-S01-3-4.json','continuidad/cierres/AIN-S01-3-4.json',
       'codigo/tests/test_s01_nsw.py',
       '.github/ain-s01-3-4/gate.py','.github/ain-s01-3-4/run_ci.py','.github/ain-s01-3-4/test_gate.py',
       '.github/ain-s01-3-4/README.md','.github/ain-s01-3-4/REGISTRO_REVISION.json',
       '.github/ain-s01-3-4/TDD.txt','.github/ain-s01-3-4/profile.json'}
MODIFIED={'codigo/ain/domain.py','INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml','.github/workflows/ain-s01-3.yml'}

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
        validate_population('PASS: C01 — 70 lotes, 356 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)','salida')
        with self.assertRaises(ValueError): validate_population('69 lotes, 355 registros, 0 pendientes','salida')
    def test_authorization(self):
        with self.assertRaises(ValueError): validate_authorization(b'approval')
    def test_workflow_hashes(self):
        from gate import validate_workflows
        with self.assertRaises(ValueError):
            validate_workflows(b'workflow sin runner', b'push sin runner')

    def test_previous_profile_and_product_tests_protected(self):
        for path in ('.github/ain-s01-3/profile.json','codigo/tests/test_s01_variant.py'):
            base={**self.base,path:('100644','blob','old')}
            candidate={**self.current,path:('100644','blob','changed')}
            with self.subTest(path=path), self.assertRaises(ValueError):
                validate_diff(base,candidate)

    def test_approved_workflow_bytes(self):
        import os
        import subprocess
        from pathlib import Path
        from gate import validate_workflows
        # In CI and local projection the workflow files are the real candidates.
        root=Path(__file__).resolve().parents[2]
        def blob(path):
            if os.environ.get('GITHUB_ACTIONS') == 'true':
                return subprocess.check_output(['git','show','HEAD:'+path],cwd=root)
            return (root/path).read_bytes()
        validate_workflows(blob('.github/workflows/ain-ci.yml'),
                           blob('.github/workflows/ain-s01-3.yml'))

    def test_domain_history_only_corrects_omission_marker(self):
        from gate import validate_domain_history
        old=b"prefix: if not isinstance(datum, Datum) or not isinstance(datum.reason, str): suffix"
        expected=b"prefix: if not isinstance(datum, Datum) or isinstance(datum, _AbsentClassification) or not isinstance(datum.reason, str): suffix"
        validate_domain_history(old,expected+b"\nnew class")
        for modified in (old+b"\nnew class", expected.replace(b'prefix',b'changed')+b"\nnew class"):
            with self.subTest(modified=modified), self.assertRaises(ValueError):
                validate_domain_history(old,modified)

