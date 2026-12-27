"""Regresión documental M01–M03, no prueba de producto."""
import unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
UX=ROOT/'especificacion/ux'
T=ROOT/'.scratch/ain-vanilla-edition/revision_ux'
def read(p):return p.read_text(encoding='utf8')
CASES={'RC-055':'AIN-08A','US-048':'AIN-10','P101.02':'AIN-15','P101.18':'AIN-14','P101.23':'AIN-15','P101.26':'AIN-15','US-038':'AIN-10','US-043':'AIN-12C','Capacidad sin ID 07E':'AIN-07E','Capacidad sin ID 25B':'AIN-25B','Capacidad sin ID 25C':'AIN-25C','Capacidad sin ID 25D':'AIN-25D','CV-11':'AIN-23','CV-12':'AIN-24'}
class Integral(unittest.TestCase):
 def test_m01(self):
  s=read(ROOT/'INICIO_SIGUIENTE_CHAT.md')
  self.assertTrue(s.startswith('# RI-11 — estado operativo único'))
  self.assertNotRegex(s,r'(?m)^#+ .*Apuntador vigente (?:exclusivo|único)')
  for p in [ROOT/'especificacion/AIN_SPEC_v1.1.md',T/'INDICE.md',ROOT/'tickets/SPEC-001.md',ROOT/'especificacion/PRECEDENCIA_NORMATIVA.md']:
   self.assertIn('RI11_G6_01_VIGENTE.json',read(p))
   self.assertIn('RI11_PROPAGACION_FINAL_G2_G6.md',read(p))
 def test_m02(self):
  d=json.loads(read(UX/'RI11_G6_01_VIGENTE.json'))
  self.assertEqual(len(d['casos']),129)
  self.assertTrue(all(c['obligacion_vigente'] and not c['aceptacion_funcional'] and not c['reserva_vigente'] for c in d['casos']))
  for k,owner in CASES.items():
   c=next(c for c in d['casos'] if c['id']==k)
   self.assertEqual(c['owner'],owner)
   s=read(T/'issues'/f'{owner}.md')
   self.assertIn(f'Propagación RI-11 — {k}',s)
   self.assertIn(c['ratificacion'],s)
   self.assertIn(f'Propagación RI-11 — {k}',read(UX/'RI11_PROPAGACION_FINAL_G2_G6.md'))
 def test_m03_brt(self):
  for p in [ROOT/'especificacion/AIN_SPEC_v1.1.md',T/'issues/AIN-15.md']:
   s=read(p)
   self.assertIn('sin requisito funcional de modelo ni lado de puertas',s)
   self.assertIn('verificar carriles, paradas, conectividad peatonal y embarque/desembarque',s)
   for l in s.splitlines():
    if any(x in l for x in ['puertas compatibles','acreditar modelo concreto de vehículo','puertas lado plataforma','verificar vehículo concreto si corresponde','plataforma/puertas/peatón']):
     self.assertIn('HISTÓRICO',l)
 def test_m03_tooltip(self):
  for p in [ROOT/'especificacion/AIN_SPEC_v1.1.md',T/'issues/AIN-23.md',T/'issues/AIN-24.md']:
   s=read(p)
   self.assertIn('tooltip: indicadores laterales de velocidad por calzada',s)
   self.assertIn('thumbnail: sin velocidad',s)
   for l in s.splitlines():
    if any(x in l for x in ['sin velocidad o nivel','sin velocidad/nivel','sin overlays/velocidad/nivel','sin overlay/velocidad/nivel','sin velocidad/elevación']):
     self.assertIn('HISTÓRICO',l)
