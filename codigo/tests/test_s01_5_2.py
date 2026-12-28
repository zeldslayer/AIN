"""S01.5.2 public query; synthetic fixtures, not native donor evidence."""
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from ain.catalog import Catalog
from ain.domain import Candidate, Datum
from ain.ground import Ground, Strip


class CommonQueryTests(unittest.TestCase):
    def setUp(self):
        tmp = self.enterContext(TemporaryDirectory())
        self.catalog = self.enterContext(Catalog(Path(tmp) / 'synthetic.sqlite3'))

    def query(self, **kwargs):
        from ain.common_query import query_network
        return query_network(self.catalog, **kwargs)

    def test_contract_only_roads_and_quays(self):
        road = self.query(family_context='Roads')
        quay = self.query(family_context='Quays')
        self.assertEqual(road.contract.name, 'Roads')
        self.assertEqual(road.contract.division, 'Roads')
        self.assertEqual(quay.contract.name, 'Quays')
        self.assertEqual(quay.contract.division, 'Auxiliary Networks')
        self.assertEqual([(r.contract.parameter('HW').meaning,
                           r.contract.parameter('PW').applicability,
                           r.contract.parameter('W').applicability,
                           r.contract.parameter('C').applicability)
                          for r in (road, quay)],
                         [('semiancho', 'applicable', 'applicable', 'applicable'),
                          ('Corner Radius', 'raw_only', 'not_applicable', 'not_applicable')])
        for result in (road, quay):
            self.assertIsNone(result.revision)
            self.assertIsNone(result.ground)
        self.assertEqual(self.catalog.active(), ())

    def test_neutral_context_and_invalid_contract(self):
        result = self.query()
        self.assertIsNone(result.contract)
        self.assertIsNone(result.revision)
        self.assertIsNone(result.ground)
        for invalid in ('Props', 'Decals', 'invalid', '', 'Flood Walls', 'Canals', 'Fences'):
            with self.subTest(context=invalid), self.assertRaises(ValueError):
                self.query(family_context=invalid)
        self.assertEqual(self.catalog.divisions(), ('Roads', 'Auxiliary Networks', 'Props', 'Decals'))
        self.assertEqual(self.catalog.active(), ())

    def test_revision_is_explicit_and_historical(self):
        old = self.catalog.create(Candidate('Roads', 'Sintético 1', 'fixture'))
        current = self.catalog.confirm(old.as_id, 1, replace(old.candidate, name='Sintético 2'))
        self.assertEqual(current.revision, 2)
        historical = self.query(family_context='Quays', as_id=old.as_id, revision=1)
        self.assertEqual(historical.revision, old)
        self.assertEqual(historical.contract.name, 'Quays')
        self.assertEqual(historical.revision.candidate.division, 'Roads')
        self.assertTrue(historical.revision.candidate.classification_field_absent('family'))
        self.assertEqual(self.query(as_id=old.as_id, revision=2).revision, current)
        self.assertEqual(self.catalog.active(), (current,))

    def test_rejects_missing_and_fabricated_revision_selection(self):
        real = self.catalog.create(Candidate('Roads', 'Sintético', 'fixture'))
        for invalid in (None, 0, -1, True, 1.0, '1', 2**63, real,
                        replace(real, candidate=replace(real.candidate, name='contradictoria'))):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.query(as_id=real.as_id, revision=invalid)
        with self.assertRaises(ValueError):
            self.query(revision=1)
        with self.assertRaises(KeyError):
            self.query(as_id='AS-999999', revision=1)
        with self.assertRaises(KeyError):
            self.query(as_id=real.as_id, revision=999)
        with self.assertRaises(ValueError):
            self.query(as_id='AS-9999999999999999999999999', revision=1)
        self.assertEqual(self.catalog.active(), (real,))

    def test_ground_only_for_real_road_in_road_context(self):
        ground = Ground('0.5', (Strip('A', 'Sintética A', '4'), Strip('B', 'Sintética B', '6')))
        candidate = Candidate('Roads', 'Vial sintética', 'fixture').with_ground(ground)
        road = self.catalog.create(candidate)
        aux = self.catalog.create(Candidate('Auxiliary Networks', 'Muelle sintético', 'fixture',
                                            geometry={'ground': {'raw': 'NO ES GROUND'}}))
        for context in ('Roads', 'Quays', None):
            for saved in (road, aux):
                with self.subTest(context=context, division=saved.candidate.division):
                    result = self.query(family_context=context, as_id=saved.as_id, revision=1)
                    self.assertEqual(result.revision, saved)
                    if context == 'Roads' and saved == road:
                        self.assertEqual(result.ground, ground)
                        self.assertEqual(result.ground.dimensions(),
                                         {'W': '10', 'HW': '5', 'PW': '0.5', 'C': '9'})
                        self.assertEqual(result.ground.diagnostics(), ['PW_SUBMINIMO'])
                        self.assertEqual(result.revision.candidate.width.value, '10')
                        self.assertTrue(result.revision.candidate.classification_field_absent('family'))
                    else:
                        self.assertIsNone(result.ground)
        self.assertEqual(self.catalog.active(), (road, aux))

    def test_alternation_and_no_write_preserve_classification_and_history(self):
        original = Candidate('Roads', 'Vial sintética', 'fixture',
                             references=('fixture referencia',),
                             family=Datum('conocido', 'Roads', 'fixture'),
                             family_reference='fixture asignación',
                             ai=Datum('conocido', 'AI ficticia'))
        r1 = self.catalog.create(original)
        r2 = self.catalog.confirm(r1.as_id, 1, original.with_ground(Ground('1.5', (Strip('A', 'A', '8'),))))
        quay = self.catalog.create(Candidate('Auxiliary Networks', 'Quay sintético', 'fixture',
                                             family=Datum('conocido', 'Quays', 'fixture'),
                                             family_reference='fixture asignación'))
        saved = (r1, r2, quay)
        active = self.catalog.active()
        refs = tuple(self.catalog.publication_references(s.as_id) for s in saved)
        for _ in range(2):
            for s in saved:
                for context in ('Quays', None, 'Roads'):
                    result = self.query(family_context=context, as_id=s.as_id, revision=s.revision)
                    self.assertEqual(result.revision, s)
                    self.assertEqual(result.revision.candidate.payload(), s.candidate.payload())
                    if s == r2 and context == 'Roads':
                        self.assertEqual(result.ground.dimensions()['W'], '8')
                    else:
                        self.assertIsNone(result.ground)
        self.assertEqual(tuple(self.catalog.get(s.as_id, s.revision) for s in saved), saved)
        self.assertEqual(self.catalog.active(), active)
        self.assertEqual(tuple(self.catalog.publication_references(s.as_id) for s in saved), refs)

    def test_props_and_decals_are_not_reclassified_in_neutral_context(self):
        for division in ('Props', 'Decals'):
            saved = self.catalog.create(Candidate(division, 'Sintético', 'fixture'))
            for context in (None, 'Roads', 'Quays'):
                with self.subTest(division=division, context=context):
                    result = self.query(family_context=context, as_id=saved.as_id, revision=1)
                    self.assertEqual(result.revision, saved)
                    self.assertIsNone(result.ground)
                    self.assertTrue(result.revision.candidate.classification_field_absent('family'))
            self.assertIsNone(self.query(as_id=saved.as_id, revision=1).contract)
