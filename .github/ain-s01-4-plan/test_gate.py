import unittest
import json
from gate import ADDED,MODIFIED,MAIN,BRANCH,REPO,validate_diff,validate_event,validate_pending,validate_population,validate_profile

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
        validate_population('salida','PASS: C01 — 73 lotes, 362 registros, 4 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError): validate_population('salida','PASS: C01 — 73 lotes, 362 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
    def test_pending(self):
        p='continuidad/planes/AIN-S01-4-PLAN.json'
        data={p:json.dumps({'ids_esperados':['S01.4-DP01','S01.4-DP02','S01.4-DP03','S01.4-DP04']})}
        validate_pending(data)
        with self.assertRaises(ValueError): validate_pending({**data,'continuidad/cierres/AIN-S01-4-PLAN.json':'{}'})
        with self.assertRaises(ValueError): validate_pending({p:json.dumps({'ids_esperados':['S01.4-DP01']})})
    def test_profile(self):
        data={p:b'abc' for p in ADDED|MODIFIED}
        fixed='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
        reference={'version':'AIN-S01-GIT-V3-S01.4-PLAN','base_commit':'9f003800b40be2a495c2cd0a46ef0a1a12b77147','main_commit':MAIN,
                   'adiciones':sorted(ADDED),'modificaciones':['INICIO_SIGUIENTE_CHAT.md'],
                   'sha256_overlay':{p:fixed for p in ADDED|MODIFIED if p!='.github/ain-s01-4-plan/profile.json'}}
        validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_4_PLAN.md']=b'altered'
        with self.assertRaises(ValueError): validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_4_PLAN.md']=b'abc'
        del reference['sha256_overlay']['especificacion/ux/AIN-S01_4_PLAN.md']
        with self.assertRaises(ValueError): validate_profile(reference,data)
