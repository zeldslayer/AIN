import unittest
import json
import hashlib
from gate import ADDED,MODIFIED,MAIN,BRANCH,REPO,validate_diff,validate_event,validate_authorization,validate_population,validate_profile,validate_matrix,validate_ci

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
        validate_population('salida','PASS: C01 — 76 lotes, 365 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError): validate_population('salida','PASS: C01 — 75 lotes, 364 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
    def authorization_fixture(self):
        literal=("## **Siguiente ejecución**\n\n**AIN-S01.4-CIERRE — Auditoría integral de suficiencia de CA07, CA02 y CA05, conciliación de T04-01–T04-09 y formalización del cierre documental de S01.4, preservando la reserva de validación manual para S01.6, con PQA-01 y C01 acumulativos.**\n").encode()
        path='continuidad/fuentes/AIN-S01-4-CIERRE_RESPUESTA.md'
        digest=hashlib.sha256(literal).hexdigest()
        ref=lambda start,end:{'ruta':path,'sha256':digest,'desde':start,'hasta':end}
        close={'version':1,'lote':'AIN-S01-4-CIERRE','texto_respuesta':literal.decode().rstrip('\n'),
               'respuesta':ref(1,3),'resultados':[{'id':'AIN-S01.4-CIERRE','estado':'aprobacion_explicita','evidencia':ref(3,3)}]}
        rat={'resultados':[{'id':ident,'estado':'aprobacion_explicita'} for ident in ('S01.4-DP01','S01.4-DP02','S01.4-DP03','S01.4-DP04')]}
        return {path:literal,'continuidad/planes/AIN-S01-4-CIERRE.json':json.dumps({'ids_esperados':['AIN-S01.4-CIERRE']}),
                'continuidad/cierres/AIN-S01-4-CIERRE.json':json.dumps(close),
                'continuidad/cierres/AIN-S01-4-PLAN.json':json.dumps(rat)}
    def test_authorization(self):
        validate_authorization(self.authorization_fixture())
    def test_literal_changed(self):
        data=self.authorization_fixture()
        path='continuidad/fuentes/AIN-S01-4-CIERRE_RESPUESTA.md'
        data[path]=data[path].replace(b'S01.4-CIERRE',b'S01.4.4')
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
        reference={'version':'AIN-S01-GIT-V3-S01.4-CIERRE','base_commit':'7997459115033d7547cbd9fdb81fd22e22292bd4','main_commit':MAIN,
                   'adiciones':sorted(ADDED),'modificaciones':['INICIO_SIGUIENTE_CHAT.md'],
                   'sha256_overlay':{p:fixed for p in ADDED|MODIFIED if p!='.github/ain-s01-4-cierre/profile.json'}}
        validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_4_CIERRE.md']=b'altered'
        with self.assertRaises(ValueError): validate_profile(reference,data)
        data['especificacion/ux/AIN-S01_4_CIERRE.md']=b'abc'
        del reference['sha256_overlay']['especificacion/ux/AIN-S01_4_CIERRE.md']
        with self.assertRaises(ValueError): validate_profile(reference,data)

    def read_fixture(self,name):
        from pathlib import Path
        return json.loads(Path(__file__).with_name(name).read_text(encoding='utf-8'))
    def test_matrix_exact(self):
        matrix=self.read_fixture('MATRIZ_T04.json')
        validate_matrix(matrix)
        matrix['casos'].pop(2)
        with self.assertRaises(ValueError): validate_matrix(matrix)
    def test_manual_reservation(self):
        matrix=self.read_fixture('MATRIZ_T04.json')
        matrix['casos'][-1]['resultado']='PASS'
        with self.assertRaises(ValueError): validate_matrix(matrix)
        matrix=self.read_fixture('MATRIZ_T04.json')
        matrix['reserva']['criterio_fallo']='Ninguno'
        with self.assertRaises(ValueError): validate_matrix(matrix)
        matrix=self.read_fixture('MATRIZ_T04.json')
        matrix['reserva']['destino']='S01.4'
        with self.assertRaises(ValueError): validate_matrix(matrix)
    def test_matrix_wrong_evidence(self):
        matrix=self.read_fixture('MATRIZ_T04.json')
        matrix['casos'][0]['pruebas']=['test_auxiliary_rules_and_neutral']
        with self.assertRaises(ValueError): validate_matrix(matrix)
        for key in ('autoridad','obligacion'):
            matrix=self.read_fixture('MATRIZ_T04.json')
            matrix['casos'][0][key]='Contenido semánticamente falso'
            with self.assertRaises(ValueError): validate_matrix(matrix)
    def test_ci_exact(self):
        evidence=self.read_fixture('EVIDENCIA_CI_ENTRADA.json')
        validate_ci(evidence)
        evidence['jobs'][1]['id']=evidence['jobs'][0]['id']
        with self.assertRaises(ValueError): validate_ci(evidence)
    def test_ci_missing_or_failed(self):
        evidence=self.read_fixture('EVIDENCIA_CI_ENTRADA.json')
        evidence['jobs'][0]['pruebas']['test_all_five_contracts_and_four_divisions']['resultado']='FAIL'
        with self.assertRaises(ValueError): validate_ci(evidence)
        evidence=self.read_fixture('EVIDENCIA_CI_ENTRADA.json')
        evidence['jobs'][0]['pruebas']['test_all_five_contracts_and_four_divisions']['resultado']='unrelated case ok'
        with self.assertRaises(ValueError): validate_ci(evidence)
        evidence=self.read_fixture('EVIDENCIA_CI_ENTRADA.json')
        evidence['jobs'][0]['marcadores'].pop('Ran 93 tests')
        with self.assertRaises(ValueError): validate_ci(evidence)
