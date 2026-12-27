"""Regresión del control documental PQA-01/C01 (sin tocar fuentes originales)."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from verificar_continuidad import verify, compare_prior

ROOT = Path(__file__).resolve().parents[1]


class Continuidad(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        profile_path = 'continuidad/PERFIL_V1.json'
        profile = json.loads((ROOT/profile_path).read_text())
        for name in [profile_path, *profile['huellas']]:
            dest = self.root/name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT/name, dest)
        # Fixture inmutable de génesis: futuras decisiones no cambian expectativas.
        for folder in ('planes','cierres','fuentes'):
            (self.root/'continuidad'/folder).mkdir(parents=True, exist_ok=True)

    def validar(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            verify(self.root)
        return out.getvalue()

    def nuevo_lote(self):
        raw = b'Q900: Pregunta de prueba\nSi\n'
        path = 'continuidad/fuentes/PRUEBA.txt'
        (self.root/path).write_bytes(raw)
        ref = {'ruta':path,'sha256':hashlib.sha256(raw).hexdigest(),'desde':1,'hasta':1}
        answer = dict(ref,desde=2,hasta=2)
        plan = {'version':1,'lote':'PRUEBA','espacio':'TEST','origen':'fixture',
                'ids_esperados':['Q900'],
                'decisiones':[{'id':'Q900','referencia':'TEST-REQ','forma':'pregunta_individual',
                               'pregunta':ref,'ancla':'Q900'}]}
        close = {'version':1,'lote':'PRUEBA','origen':'fixture','respuesta':answer,
                 'texto_respuesta':'Si','resultados':[{'id':'Q900','estado':'aprobacion_explicita',
                                                        'evidencia':answer}]}
        return plan, close

    def put(self, kind, data):
        (self.root/f'continuidad/{kind}/PRUEBA.json').write_text(json.dumps(data))

    def test_original_115(self):
        self.assertIn('DO 115/115 (85 explícitos, 30 contextuales)', self.validar())

    def test_loss_literal(self):
        path = self.root/'continuidad/fuentes/RI11_RATIFICACIONES_DO001_DO115_LITERAL.md'
        path.write_bytes(path.read_bytes().replace(b'Apruebo DO001', b'Acepto DO001',1))
        with self.assertRaisesRegex(ValueError,'huella C01 alterada'):
            self.validar()

    def test_pending_plan_is_visible(self):
        plan,_ = self.nuevo_lote()
        self.put('planes',plan)
        self.assertIn('1 pendientes',self.validar())

    def test_closure_without_plan(self):
        _,close = self.nuevo_lote()
        self.put('cierres',close)
        with self.assertRaisesRegex(ValueError,'cierre sin plan previo'):
            self.validar()

    def test_lost_id(self):
        plan,close=self.nuevo_lote()
        self.put('planes',plan)
        close['resultados']=[]
        self.put('cierres',close)
        with self.assertRaisesRegex(ValueError,'cierre incompleto'):
            self.validar()

    def test_wrong_answer(self):
        plan,close=self.nuevo_lote()
        self.put('planes',plan)
        close['texto_respuesta']='No'
        self.put('cierres',close)
        with self.assertRaisesRegex(ValueError,'literal de respuesta alterado'):
            self.validar()

    def test_wrong_reference(self):
        plan,close=self.nuevo_lote()
        self.put('planes',plan)
        close['resultados'][0]['evidencia']=plan['decisiones'][0]['pregunta']
        self.put('cierres',close)
        with self.assertRaisesRegex(ValueError,'evidencia fuera de la respuesta'):
            self.validar()

    def test_previous_checkpoint_cannot_lose_plan(self):
        old={'continuidad/planes/PRUEBA.json':'abc'}
        with self.assertRaisesRegex(ValueError,'registro histórico alterado o ausente'):
            compare_prior(old,{})

    def test_previous_checkpoint_cannot_edit_source(self):
        old={'continuidad/fuentes/PRUEBA.md':'abc'}
        with self.assertRaisesRegex(ValueError,'registro histórico alterado o ausente'):
            compare_prior(old,{'continuidad/fuentes/PRUEBA.md':'xyz'})

    def test_previous_checkpoint_can_append(self):
        old={'continuidad/planes/PRUEBA.json':'abc'}
        compare_prior(old,dict(old,**{'continuidad/cierres/PRUEBA.json':'xyz'}))
