import unittest
import json
import hashlib
from gate import ADDED,MODIFIED,MAIN,BRANCH,REPO,validate_diff,validate_event,validate_authorization,validate_population,validate_profile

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
        validate_population('salida','PASS: C01 — 74 lotes, 363 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError): validate_population('salida','PASS: C01 — 73 lotes, 362 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
    def authorization_fixture(self):
        literal=("## **Siguiente ejecución**\n\n**AIN-S01.4.2 — Implementación mediante TDD de la primera vertical de selección contextual y aplicabilidad de las familias Roads y Quays, conforme a DP01–DP04, T04-02 y T04-04, con regresión acumulativa y PQA-01 sucesor.**\n").encode()
        path='continuidad/fuentes/AIN-S01-4-2_RESPUESTA.md'
        digest=hashlib.sha256(literal).hexdigest()
        ref=lambda start,end:{'ruta':path,'sha256':digest,'desde':start,'hasta':end}
        close={'version':1,'lote':'AIN-S01-4-2','texto_respuesta':literal.decode().rstrip('\n'),
               'respuesta':ref(1,3),'resultados':[{'id':'AIN-S01.4.2','estado':'aprobacion_explicita','evidencia':ref(3,3)}]}
        rat={'resultados':[{'id':ident,'estado':'aprobacion_explicita'} for ident in ('S01.4-DP01','S01.4-DP02','S01.4-DP03','S01.4-DP04')]}
        return {path:literal,'continuidad/planes/AIN-S01-4-2.json':json.dumps({'ids_esperados':['AIN-S01.4.2']}),
                'continuidad/cierres/AIN-S01-4-2.json':json.dumps(close),
                'continuidad/cierres/AIN-S01-4-PLAN.json':json.dumps(rat)}
    def test_authorization(self):
        validate_authorization(self.authorization_fixture())
    def test_literal_changed(self):
        data=self.authorization_fixture()
        path='continuidad/fuentes/AIN-S01-4-2_RESPUESTA.md'
        data[path]=data[path].replace(b'S01.4.2',b'S01.4.3')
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
        reference={'version':'AIN-S01-GIT-V3-S01.4.2','base_commit':'4be2bd2f4b814fd7c3acacb3de65009fca65161c','main_commit':MAIN,
                   'adiciones':sorted(ADDED),'modificaciones':['INICIO_SIGUIENTE_CHAT.md','codigo/ain/gui.py'],
                   'sha256_overlay':{p:fixed for p in ADDED|MODIFIED if p!='.github/ain-s01-4-2/profile.json'}}
        validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_4_2.md']=b'altered'
        with self.assertRaises(ValueError): validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_4_2.md']=b'abc'
        del reference['sha256_overlay']['especificacion/ux/AIN-S01_4_2.md']
        with self.assertRaises(ValueError): validate_profile(reference,data)
