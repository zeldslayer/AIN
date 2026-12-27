import unittest
from ain.ground import Ground, Strip

class GroundTests(unittest.TestCase):
    def test_exact_asymmetric_section(self):
        ground = Ground('1.5', (Strip('a','acera','1.5'), Strip('b','calzada','3.7'), Strip('c','calzada','3.7'), Strip('d','mobiliario','1.5')))
        self.assertEqual(ground.dimensions(), {'W':'10.4','HW':'5.2','PW':'1.5','C':'7.4'})
        self.assertEqual([p['X'] for p in ground.parts()], ['-4.45','-1.85','1.85','4.45'])

    def test_crossing_partition_and_invalid_draft(self):
        g = Ground('1', (Strip('a','acera','2'), Strip('m','marca','0',marking=True), Strip('b','calzada','4')))
        self.assertEqual([(p['zone'],p['width']) for p in g.parts()], [('PW izquierdo','1'),('C','1'),('C','0'),('C','3'),('PW derecho','1')])
        self.assertEqual(g.diagnostics(), ['W_FUERA_RANGO', 'PW_SUBMINIMO'])
        self.assertIn('PW_INVALIDO', Ground('4',g.strips).diagnostics())
        self.assertIn('ANCHO_NEGATIVO:a', Ground('1',(Strip('a','acera','-2'),)).diagnostics())

    def test_edit_order_and_roundtrip(self):
        g = Ground('1',(Strip('a','acera','2'),Strip('b','calzada','4')))
        edited = g.insert(1,Strip('c','separador','0.2')).move('c',0).modify('b',width='4.1').remove('a')
        self.assertEqual([s.id for s in edited.strips], ['c','b'])
        self.assertEqual(edited.dimensions()['W'],'4.3')
        self.assertEqual(Ground.from_dict(edited.to_dict()),edited)
        self.assertEqual(g.dimensions()['W'],'6')

    def test_catalog_ground_revision_preserves_evidence(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from ain.catalog import Catalog
        from ain.domain import Candidate
        from test_evidence import measure
        with TemporaryDirectory() as directory:
            path = Path(directory)/'catalog.sqlite3'
            with Catalog(path) as catalog:
                first = catalog.create(Candidate('Roads','SYNTHETIC Ground','fixture',geometry={'legacy':True},evidence=(measure('3.750'),)))
                g = Ground('1',(Strip('a','acera','2'),Strip('b','calzada','4')))
                second = catalog.confirm(first.as_id,1,first.candidate.with_ground(g))
            with Catalog(path) as catalog:
                restored = catalog.get(first.as_id).candidate
                self.assertEqual(restored.ground(),g)
                self.assertEqual(restored.width.value,'6')
                self.assertEqual(restored.evidence,first.candidate.evidence)
                self.assertTrue(restored.geometry['legacy'])
                self.assertEqual(catalog.get(first.as_id,1),first)

    def test_insert_by_zone_preserves_physical_order(self):
        g = Ground('1.5', (Strip('a','acera','1.5'), Strip('b','calzada','4'), Strip('c','acera','1.5')))
        edited = g.insert_in_zone('C', 1, Strip('d','separador','0.2'))
        self.assertEqual([s.id for s in edited.strips], ['a','b','d','c'])
        self.assertEqual(edited.dimensions()['W'], '7.2')
        with self.assertRaises(ValueError):
            g.insert_in_zone('otra', 0, Strip('e','otro','1'))

    def test_ground_minimum_and_empty_draft_diagnostics(self):
        strips = (Strip('a','acera','2'), Strip('b','calzada','4'))
        self.assertIn('PW_SUBMINIMO', Ground('1.49', strips).diagnostics())
        self.assertNotIn('PW_SUBMINIMO', Ground('1.5', strips).diagnostics())
        self.assertIn('W_NO_POSITIVO', Ground('0').diagnostics())
        self.assertIn('ANCHO_UTIL_RESGUARDO:a', Ground('1.5', (Strip('a','acera','2','1.8','0.3'), Strip('b','calzada','4'))).diagnostics())

    def test_complete_component_center_and_integrated_curb(self):
        g = Ground('1.5', (Strip('a','acera','2'), Strip('k','bordillo','0', integrated_curb=True), Strip('b','calzada','4')))
        self.assertEqual(g.dimensions(), {'W':'6','HW':'3','PW':'1.5','C':'3'})
        self.assertEqual(g.components(), [
            dict(id='a', left='-3', right='-1', width='2', X='-2'),
            dict(id='k', left='-1', right='-1', width='0', X='-1'),
            dict(id='b', left='-1', right='3', width='4', X='1')])
        self.assertEqual([p['width'] for p in g.parts() if p['id']=='a'], ['1.5','0.5'])
        self.assertEqual(Ground.from_dict(g.to_dict()), g)
        invalid = g.modify('k', width='0.15')
        self.assertEqual(invalid.dimensions()['W'], '6')
        self.assertIn('BORDILLO_INTEGRADO_CON_ANCHO:k', invalid.diagnostics())

    def test_zone_insertion_rejects_displaced_component(self):
        g = Ground('1.5', (Strip('a','acera','1.5'), Strip('b','calzada','4'), Strip('c','acera','1.5')))
        with self.assertRaises(ValueError):
            g.insert_in_zone('PW izquierdo', 1, Strip('d','separador','0.2'))
        edited = g.insert_in_zone('PW izquierdo', 0, Strip('d','separador','0.2'))
        self.assertEqual([p['zone'] for p in edited.parts() if p['id']=='d'], ['PW izquierdo'])
        self.assertEqual(g.dimensions()['W'], '7')

    def test_ground_width_range_diagnostic_preserves_exact_draft(self):
        for width in ('7.99', '8', '64', '64.01'):
            with self.subTest(width=width):
                g = Ground('1.5', (Strip('a', 'fixture sintético', width),))
                self.assertEqual(g.dimensions()['W'], width)
                self.assertEqual('W_FUERA_RANGO' in g.diagnostics(), width in ('7.99', '64.01'))

    def test_contextual_positions_after_recalculation(self):
        g = Ground('1.5', (Strip('a','A','3'), Strip('b','B','5'), Strip('c','C','1')))
        s = Strip('new','Franja','1')
        self.assertEqual(g.valid_insertions('PW izquierdo', s), (0,))
        self.assertEqual(g.valid_insertions('PW derecho', s), (2,3))
        self.assertEqual(g.valid_insertions('C', s), (1,2))
        self.assertEqual(g.valid_insertions('PW izquierdo', Strip('new','Franja','4')), (0,))
