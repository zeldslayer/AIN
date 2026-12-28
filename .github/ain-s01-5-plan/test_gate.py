import unittest
import json
import hashlib
from gate import ADDED,MODIFIED,MAIN,BRANCH,REPO,validate_diff,validate_event,validate_authorization,validate_population,validate_profile,validate_pending,validate_entry

class GateTests(unittest.TestCase):
    def setUp(self):
        self.base={**{p:('100644','blob','old') for p in MODIFIED},'codigo/ain/domain.py':('100644','blob','protected'),'continuidad/cierres/AIN-S01-3-CIERRE.json':('100644','blob','closed')}
        self.new={**self.base,**{p:('100644','blob','new') for p in ADDED|MODIFIED}}
    def test_exact_diff(self): validate_diff(self.base,self.new)
    def test_product_protected(self):
        self.new['codigo/ain/domain.py']=('100644','blob','edited')
        with self.assertRaises(ValueError): validate_diff(self.base,self.new)
    def test_history_protected(self):
        self.new['continuidad/cierres/AIN-S01-3-CIERRE.json']=('100644','blob','edited')
        with self.assertRaises(ValueError): validate_diff(self.base,self.new)
    def test_extra_or_missing(self):
        with self.assertRaises(ValueError): validate_diff(self.base,{**self.new,'extra':('100644','blob','new')})
        del self.new[next(iter(ADDED))]
        with self.assertRaises(ValueError): validate_diff(self.base,self.new)
    def test_mode(self):
        self.new[next(iter(ADDED))]=('100755','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.new)
    def test_event(self):
        validate_event('push','refs/heads/'+BRANCH,REPO,'abc',MAIN,'abc')
        for args in [('pull_request','refs/heads/'+BRANCH,REPO,'abc',MAIN,'abc'),('push','refs/heads/main',REPO,'abc',MAIN,'abc'),('push','refs/heads/'+BRANCH,REPO,'abc','other','abc'),('push','refs/heads/'+BRANCH,REPO,'abc',MAIN,'other')]:
            with self.assertRaises(ValueError): validate_event(*args)
    def test_population(self):
        validate_population('salida','PASS: C01 — 78 lotes, 370 registros, 4 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError): validate_population('salida','PASS: C01 — 76 lotes, 365 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
    def authorization_fixture(self):
        literal=("## **Siguiente ejecución**\n\n**AIN-S01.5.1 — Auditoría de requisitos y planificación de la integración de los cinco servicios comunes, conforme a CA09 y CA06, preservando el aislamiento de los contratos familiares y definiendo la frontera pública TDD.**\n").encode()
        path='continuidad/fuentes/AIN-S01-5-1_RESPUESTA.md'
        digest=hashlib.sha256(literal).hexdigest()
        ref=lambda start,end:{'ruta':path,'sha256':digest,'desde':start,'hasta':end}
        close={'version':1,'lote':'AIN-S01-5-1','texto_respuesta':literal.decode().rstrip('\n'),
               'respuesta':ref(1,3),'resultados':[{'id':'AIN-S01.5.1','estado':'aprobacion_explicita','evidencia':ref(3,3)}]}
        rat={'resultados':[{'id':ident,'estado':'aprobacion_explicita'} for ident in ('S01.4-DP01','S01.4-DP02','S01.4-DP03','S01.4-DP04')]}
        return {path:literal,'continuidad/planes/AIN-S01-5-1.json':json.dumps({'ids_esperados':['AIN-S01.5.1']}),
                'continuidad/cierres/AIN-S01-5-1.json':json.dumps(close),
                'continuidad/cierres/AIN-S01-4-PLAN.json':json.dumps(rat)}
    def test_authorization(self):
        validate_authorization(self.authorization_fixture())
    def test_literal_changed(self):
        data=self.authorization_fixture()
        path='continuidad/fuentes/AIN-S01-5-1_RESPUESTA.md'
        data[path]=data[path].replace(b'S01.5.1',b'S01.4.4')
        with self.assertRaises(ValueError): validate_authorization(data)
    def test_disposition_changed(self):
        data=self.authorization_fixture()
        path='continuidad/cierres/AIN-S01-4-PLAN.json'
        close=json.loads(data[path])
        close['resultados'][2]['estado']='pendiente'
        data[path]=json.dumps(close)
        with self.assertRaises(ValueError): validate_authorization(data)
    def test_profile(self):
        data={p:b'abc' for p in ADDED|MODIFIED}
        fixed='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
        reference={'version':'AIN-S01-GIT-V3-S01.5-PLAN-R2','base_commit':'faca3c637247439d1016910973b94c13003e91cf','main_commit':MAIN,
                   'adiciones':sorted(ADDED),'modificaciones':['INICIO_SIGUIENTE_CHAT.md'],
                   'sha256_overlay':{p:fixed for p in ADDED|MODIFIED if p!='.github/ain-s01-5-plan/profile.json'}}
        validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_5_PLAN.md']=b'altered'
        with self.assertRaises(ValueError): validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_5_PLAN.md']=b'abc'
        del reference['sha256_overlay']['especificacion/ux/AIN-S01_5_PLAN.md']
        with self.assertRaises(ValueError): validate_profile(reference,data)


    def pending_fixture(self):
        from pathlib import Path
        root=Path(__file__).resolve().parents[2]
        import subprocess
        # Git blobs are the normative bytes; checkout may translate line endings.
        return {k:subprocess.check_output(['git','show','HEAD:'+k],cwd=root) for k in ('continuidad/planes/AIN-S01-5-PLAN.json','continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md','.github/ain-s01-4-cierre/MATRIZ_T04.json')}
    def test_pending(self):
        data=self.pending_fixture()
        validate_pending(data)
        with self.assertRaises(ValueError):
            validate_pending({**data,'continuidad/cierres/AIN-S01-5-PLAN.json':b'{}'})
        path='continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md'
        data[path]=data[path].replace(b'DP01',b'DP99')
        with self.assertRaises(ValueError): validate_pending(data)
        data=self.pending_fixture()
        path='continuidad/planes/AIN-S01-5-PLAN.json'
        plan=json.loads(data[path]);plan['decisiones'][0]['referencia']='autoridad falsa'
        data[path]=json.dumps(plan).encode()
        with self.assertRaises(ValueError): validate_pending(data)
    def test_entry(self):
        from pathlib import Path
        info=json.loads(Path(__file__).with_name('EVIDENCIA_CI_ENTRADA.json').read_bytes())
        validate_entry(info)
        info['jobs'][0]['conclusion']='failure'
        with self.assertRaises(ValueError): validate_entry(info)
        info=json.loads(Path(__file__).with_name('EVIDENCIA_CI_ENTRADA.json').read_bytes())
        info['jobs'][0]['marcadores']['Ran 93 tests']='fabricated Ran 93 tests'
        with self.assertRaises(ValueError): validate_entry(info)
