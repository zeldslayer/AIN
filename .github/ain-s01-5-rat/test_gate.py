import unittest
import json
import hashlib
from gate import ADDED,MODIFIED,MAIN,BRANCH,REPO,validate_diff,validate_event,validate_ratification,validate_population,validate_profile

class GateTests(unittest.TestCase):
    def setUp(self):
        self.base={**{p:('100644','blob','old') for p in MODIFIED},'codigo/ain/gui.py':('100644','blob','protected'),'continuidad/cierres/AIN-S01-3-CIERRE.json':('100644','blob','closed')}
        self.new={**self.base,**{p:('100644','blob','new') for p in ADDED|MODIFIED}}
    def test_exact_diff(self): validate_diff(self.base,self.new)
    def test_product_protected(self):
        self.new['codigo/ain/gui.py']=('100644','blob','edited')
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
        validate_population('salida','PASS: C01 — 79 lotes, 371 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError): validate_population('salida','PASS: C01 — 79 lotes, 371 registros, 4 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
    def ratification_fixture(self):
        literal="Ratifico S01.5-DP01 Sí, DP02 A, DP03 A y DP04 Sí. Materializa las cuatro decisiones aprobadas, aplica C01, PQA-01 y regresión integral. No inicies S01.5.2 ni AIN-04 ni integres en main.\n".encode('utf-8')
        ids=['S01.5-DP01','S01.5-DP02','S01.5-DP03','S01.5-DP04']
        path='continuidad/fuentes/AIN-S01-5_PLAN_RESPUESTA.md'
        digest=hashlib.sha256(literal).hexdigest()
        ref=lambda start,end:{'ruta':path,'sha256':digest,'desde':start,'hasta':end}
        close={'version':1,'lote':'AIN-S01-5-PLAN','texto_respuesta':literal.decode().rstrip('\n'),
               'respuesta':ref(1,1),'resultados':[{'id':id,'estado':'aprobacion_explicita','evidencia':ref(1,1)} for id in ids]}
        from pathlib import Path
        import subprocess
        root=Path(__file__).resolve().parents[2]
        original=lambda p: subprocess.check_output(['git','show','HEAD:'+p],cwd=root)
        return {path:literal,'continuidad/planes/AIN-S01-5-PLAN.json':original('continuidad/planes/AIN-S01-5-PLAN.json'),
                'continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md':original('continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md'),
                'continuidad/cierres/AIN-S01-5-PLAN.json':json.dumps(close)}
    def test_ratification(self):
        validate_ratification(self.ratification_fixture())
    def test_literal_changed(self):
        data=self.ratification_fixture()
        path='continuidad/fuentes/AIN-S01-5_PLAN_RESPUESTA.md'
        data[path]=data[path].replace(b'DP03 A',b'DP03 B')
        with self.assertRaises(ValueError): validate_ratification(data)
    def test_disposition_changed(self):
        data=self.ratification_fixture()
        path='continuidad/cierres/AIN-S01-5-PLAN.json'
        close=json.loads(data[path])
        close['resultados'][2]['estado']='pendiente'
        data[path]=json.dumps(close)
        with self.assertRaises(ValueError): validate_ratification(data)
    def test_plan_changed(self):
        data=self.ratification_fixture()
        data['continuidad/planes/AIN-S01-5-PLAN.json']+=b' '
        with self.assertRaises(ValueError): validate_ratification(data)
    def test_source_changed(self):
        data=self.ratification_fixture()
        data['continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md']+=b' '
        with self.assertRaises(ValueError): validate_ratification(data)
    def test_profile(self):
        data={p:b'abc' for p in ADDED|MODIFIED}
        fixed='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
        reference={'version':'AIN-S01-GIT-V3-S01.5-RAT','base_commit':'d949011a5565d0e43003c0d18667862f00971711','main_commit':MAIN,
                   'adiciones':sorted(ADDED),'modificaciones':['INICIO_SIGUIENTE_CHAT.md'],
                   'sha256_overlay':{p:fixed for p in ADDED|MODIFIED if p!='.github/ain-s01-5-rat/profile.json'}}
        validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_5_RATIFICACION.md']=b'altered'
        with self.assertRaises(ValueError): validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_5_RATIFICACION.md']=b'abc'
        del reference['sha256_overlay']['especificacion/ux/AIN-S01_5_RATIFICACION.md']
        with self.assertRaises(ValueError): validate_profile(reference,data)
