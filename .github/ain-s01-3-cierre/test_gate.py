import unittest
from gate import validate_diff, validate_event, validate_population, validate_authorization

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BRANCH='ain-s01/s01-3'
REPO='zeldslayer/AIN'
ADDED={'continuidad/fuentes/AIN-S01-3-CIERRE_RESPUESTA.md','continuidad/fuentes/AIN-S01-3-CIERRE_PROPUESTA.md',
       'continuidad/planes/AIN-S01-3-CIERRE.json','continuidad/cierres/AIN-S01-3-CIERRE.json',
       'especificacion/ux/AIN-S01_3_CIERRE.md',
       '.github/ain-s01-3-cierre/gate.py','.github/ain-s01-3-cierre/run_ci.py','.github/ain-s01-3-cierre/test_gate.py',
       '.github/ain-s01-3-cierre/README.md','.github/ain-s01-3-cierre/REGISTRO_REVISION.json',
       '.github/ain-s01-3-cierre/TDD.txt','.github/ain-s01-3-cierre/profile.json',
       '.github/ain-s01-3-cierre/MATRIZ_CA08.json','.github/ain-s01-3-cierre/EVIDENCIA_CI_ENTRADA.json','.github/ain-s01-3-cierre/LOCAL.txt'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml','.github/workflows/ain-s01-3.yml'}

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
        validate_population('PASS: C01 — 71 lotes, 357 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)','salida')
        with self.assertRaises(ValueError): validate_population('70 lotes, 356 registros, 0 pendientes','salida')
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


    def test_product_domain_protected(self):
        path='codigo/ain/domain.py'
        base={**self.base,path:('100644','blob','old')}
        candidate={**self.current,path:('100644','blob','change')}
        with self.assertRaises(ValueError): validate_diff(base,candidate)

    def test_matrix_and_evidence_valid(self):
        from gate import validate_audit
        import json
        from pathlib import Path
        root=Path(__file__).resolve().parent
        matrix=json.loads((root/'MATRIZ_CA08.json').read_text(encoding='utf-8'))
        evidence=json.loads((root/'EVIDENCIA_CI_ENTRADA.json').read_text(encoding='utf-8'))
        validate_audit(matrix,evidence)

    def test_matrix_missing_or_wrong_case_rejected(self):
        from gate import validate_audit
        import json
        from pathlib import Path
        root=Path(__file__).resolve().parent
        matrix=json.loads((root/'MATRIZ_CA08.json').read_text(encoding='utf-8'))
        evidence=json.loads((root/'EVIDENCIA_CI_ENTRADA.json').read_text(encoding='utf-8'))
        import copy
        for change in ('missing','wrong','pending','unrelated'):
            bad=copy.deepcopy(matrix)
            if change=='missing': bad['casos'].pop()
            elif change=='wrong': bad['casos'][0]['id']='T08-99'
            elif change=='pending': bad['casos'][0]['resultado']='PENDIENTE'
            else: bad['casos'][0]['pruebas']=['test_catalog.CatalogTests.test_identity_history_and_retirement']
            with self.subTest(change=change),self.assertRaises(ValueError):validate_audit(bad,evidence)

    def test_evidence_missing_job_or_test_or_marker_rejected(self):
        from gate import validate_audit
        import json
        from pathlib import Path
        root=Path(__file__).resolve().parent
        matrix=json.loads((root/'MATRIZ_CA08.json').read_text(encoding='utf-8'))
        evidence=json.loads((root/'EVIDENCIA_CI_ENTRADA.json').read_text(encoding='utf-8'))
        import copy
        for change in ('missing','test','marker','failed'):
            bad=copy.deepcopy(evidence)
            if change=='missing':bad['jobs'].pop()
            elif change=='test':bad['jobs'][0]['pruebas'].pop(next(iter(bad['jobs'][0]['pruebas'])))
            elif change=='marker':bad['jobs'][0]['marcadores'].pop(next(iter(bad['jobs'][0]['marcadores'])))
            else:bad['jobs'][0]['conclusion']='failure'
            with self.subTest(change=change),self.assertRaises(ValueError):validate_audit(matrix,bad)
