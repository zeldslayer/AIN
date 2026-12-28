from contextlib import closing
import sqlite3
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from ain.catalog import Catalog
from ain.domain import Candidate, Datum
from ain.evidence import Source


# Independent synthetic v2 payload, before S01.2. No new fields.
HISTORICAL = '{"adaptation":{"candidate":null,"reason":"Sin decisión","state":"pendiente","value":null},"code":"","geometry":{"synthetic":true},"name":"legacy","original":{"candidate":null,"reason":"Sin fuente","state":"desconocido","value":null},"provenance":"fixture","references":["fixture:old"],"regions":[],"width":{"candidate":null,"reason":"Sin determinar","state":"desconocido","value":null}}'


class PersistenceTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'catalog.sqlite3'

    def historical(self):
        with Catalog(self.path):
            pass
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO assets(id, division) VALUES (1,'Roads')")
            db.execute("INSERT INTO revisions(asset_id,revision,payload) VALUES (1,1,?)", (HISTORICAL,))
            db.execute("INSERT INTO publication_refs VALUES (1,1,'fixture:publication')")

    def historical_payload(self):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT payload FROM revisions WHERE asset_id=1 AND revision=1").fetchone()[0]

    def test_historical_absence_and_noop_preserve_bytes(self):
        self.historical()
        with Catalog(self.path) as catalog:
            old = catalog.get('AS-000001')
            for field in ('family', 'ai', 'shader'):
                datum = getattr(old.candidate, field)
                self.assertEqual(datum.state, 'desconocido')
                self.assertIsNone(datum.value)
                self.assertTrue(datum.reason)
                self.assertTrue(old.candidate.classification_field_absent(field))
            self.assertEqual(catalog.confirm(old.as_id, 1, old.candidate), old)
            self.assertEqual(catalog.publication_references(old.as_id), ((1, 'fixture:publication'),))
        self.assertEqual(self.historical_payload(), HISTORICAL)
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute('PRAGMA user_version').fetchone()[0], 2)
            self.assertEqual(db.execute('SELECT count(*) FROM revisions').fetchone()[0], 1)

    def test_first_assignment_requires_reference_and_compatible_family(self):
        self.historical()
        with Catalog(self.path) as catalog:
            old = catalog.get('AS-000001')
            for family, ref in ((Datum('conocido', 'Roads'), ''),
                                (Datum('conocido', 'Quays', 'fixture'), 'fixture:class')):
                with self.assertRaises(ValueError):
                    replace(old.candidate, family=family, family_reference=ref)
            assigned = replace(old.candidate, family=Datum('conocido', 'Roads', 'Explicit classification'),
                               family_reference='fixture:class')
            new = catalog.confirm(old.as_id, 1, assigned)
            self.assertEqual((new.as_id, new.revision), (old.as_id, 2))
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(old.as_id, 1), old)
            self.assertEqual(catalog.get(old.as_id), new)
            self.assertEqual(new.candidate.family_reference, 'fixture:class')
        self.assertEqual(self.historical_payload(), HISTORICAL)

    def test_reject_family_reclassification_and_explicit_downgrade(self):
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Auxiliary Networks', 'fixture', 'fixture',
                family=Datum('conocido', 'Quays', 'assignment'), family_reference='fixture:class'))
            for family, reference in ((Datum('conocido', 'Canals', 'other'), 'fixture:other'),
                                      (Datum('desconocido', reason='erase'), '')):
                with self.assertRaises(ValueError):
                    catalog.confirm(a.as_id, 1, replace(a.candidate, family=family, family_reference=reference))
            self.assertEqual(catalog.get(a.as_id), a)
            with self.assertRaises(ValueError):
                catalog.create(Candidate('Props', 'fixture', 'fixture',
                    family=Datum('conocido', 'Quays', 'assignment'), family_reference='fixture:class'))

    def test_legacy_writer_omissions_preserve_independent_classification(self):
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Auxiliary Networks', 'fixture', 'fixture',
                family=Datum('conocido', 'Quays', 'assignment'), family_reference='fixture:class',
                ai=Datum('conocido', 'QuayAI'), shader=Datum('conocido', 'Bridge')))
            # Same public constructor used by the existing GUI, with new fields omitted.
            legacy_edit = Candidate('Auxiliary Networks', 'renamed', 'fixture')
            b = catalog.confirm(a.as_id, 1, legacy_edit)
            self.assertEqual((b.as_id, b.revision), (a.as_id, 2))
            self.assertEqual(b.candidate.family, a.candidate.family)
            self.assertEqual(b.candidate.family_reference, a.candidate.family_reference)
            self.assertEqual(b.candidate.ai, a.candidate.ai)
            self.assertEqual(b.candidate.shader, a.candidate.shader)
            c = catalog.confirm(a.as_id, 2, replace(b.candidate, ai=Datum('desconocido', reason='review')))
            self.assertEqual(c.candidate.shader, b.candidate.shader)
            self.assertEqual(c.candidate.family, b.candidate.family)
            self.assertEqual(c.candidate.ai.state, 'desconocido')
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(a.as_id, 1), a)
            self.assertEqual(catalog.get(a.as_id), c)
            self.assertFalse(c.candidate.classification_field_absent('ai'))

    def test_observed_donors_are_separate_from_proposed_classification(self):
        from ain.domain import AIObservation
        donors = (('Roads', 'Roads', 'Basic Road', 'RoadAI'),
                  ('Auxiliary Networks', 'Quays', 'Quay', 'QuayAI'),
                  ('Auxiliary Networks', 'Flood Walls', 'Flood Wall', 'FloodWallAI'),
                  ('Auxiliary Networks', 'Canals', 'Canal', 'CanalAI'),
                  ('Auxiliary Networks', 'Fences', 'Suburban Fence', 'DecorationWallAI'))
        saved = []
        with Catalog(self.path) as catalog:
            for division, family, prefab, literal in donors:
                source = Source('G7', 'NetInfo_AI_current.tsv', 'R3', prefab,
                                'observation', '2026-12-28')
                observation = AIObservation(prefab, Datum('conocido', literal), source)
                candidate = Candidate(division, prefab, 'fixture',
                    family=Datum('conocido', family, 'explicit'), family_reference='fixture:class',
                    observations=(observation,))
                saved.append(catalog.create(candidate))
        with Catalog(self.path) as catalog:
            self.assertEqual(len(set(x.as_id for x in saved)), 5)
            for prior, donor in zip(saved, donors):
                current = catalog.get(prior.as_id)
                self.assertEqual(current, prior)
                self.assertEqual(current.candidate.observations[0].ai.value, donor[3])
                self.assertEqual(current.candidate.ai.state, 'desconocido')
                self.assertEqual(current.candidate.shader.state, 'desconocido')
            first = saved[0]
            discrepant = catalog.confirm(first.as_id, 1, replace(first.candidate,
                ai=Datum('conocido', 'DifferentAI')))
            self.assertEqual(discrepant.candidate.observations, first.candidate.observations)
            self.assertEqual(discrepant.candidate.ai.value, 'DifferentAI')
            self.assertEqual(catalog.get(first.as_id, 1), first)

    def test_absent_observation_is_not_zero_or_known_and_survives_legacy_edit(self):
        from ain.domain import AIObservation
        source = Source('fixture', 'Test source', '1', 'row 1', 'synthetic', '2026-12-28')
        for wrong in (Datum('conocido', 'RoadAI'), Datum('conocido', 0)):
            with self.assertRaises(ValueError):
                AIObservation('fixture', wrong, source, field_absent=True)
        observation = AIObservation('fixture', Datum('desconocido', reason='FIELD_ABSENT'),
                                    source, field_absent=True)
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'fixture', 'fixture', observations=(observation,)))
            b = catalog.confirm(a.as_id, 1, Candidate('Roads', 'renamed', 'fixture'))
            self.assertEqual(b.candidate.observations, (observation,))
            self.assertEqual(b.candidate.family.state, 'desconocido')
            self.assertEqual(b.candidate.ai.state, 'desconocido')
        with Catalog(self.path) as catalog:
            saved = catalog.get(a.as_id).candidate.observations[0]
            self.assertTrue(saved.field_absent)
            self.assertIsNone(saved.ai.value)
            self.assertEqual(saved.source, source)

    def test_explicit_unknown_and_independent_shader_revision_and_stale_write(self):
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'fixture', 'fixture',
                ai=Datum('conocido', 'RoadAI')))
            missing = a.candidate.shader
            b = catalog.confirm(a.as_id, 1, replace(a.candidate,
                shader=Datum('desconocido', reason=missing.reason)))
            self.assertEqual(b.revision, 2)  # intentionally recorded unknown vs omitted
            self.assertFalse(b.candidate.classification_field_absent('shader'))
            self.assertEqual(b.candidate.ai, a.candidate.ai)
            c = catalog.confirm(a.as_id, 2, replace(b.candidate, shader=Datum('conocido', 'Basic')))
            self.assertEqual(c.candidate.ai, a.candidate.ai)
            self.assertEqual(c.candidate.family, a.candidate.family)
            with self.assertRaises(ValueError):
                catalog.confirm(a.as_id, 2, b.candidate)
            with self.assertRaises(ValueError):
                catalog.confirm(a.as_id, 3, replace(c.candidate, division='Auxiliary Networks'))
            self.assertEqual(catalog.get(a.as_id), c)
            self.assertEqual(catalog.confirm(a.as_id, 3, c.candidate), c)
        with Catalog(self.path) as catalog:
            self.assertTrue(catalog.get(a.as_id, 1).candidate.classification_field_absent('shader'))
            self.assertFalse(catalog.get(a.as_id, 2).candidate.classification_field_absent('shader'))
            self.assertEqual(catalog.get(a.as_id), c)

    def test_rollback_preserves_prior_revision_with_extended_payload(self):
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'fixture', 'fixture', ai=Datum('conocido', 'RoadAI')))
            edit = replace(a.candidate, shader=Datum('conocido', 'Basic'))
            edit.geometry['non_json'] = 1.2
            with self.assertRaises(ValueError):
                catalog.confirm(a.as_id, 1, edit)
            # geometry is a legacy mutable dict; read back from DB rather than compare to mutated object
            current = catalog.get(a.as_id)
            self.assertEqual(current.revision, 1)
            self.assertEqual(current.candidate.geometry, {})
            self.assertTrue(current.candidate.classification_field_absent('shader'))

    def test_copy_of_historical_draft_does_not_materialize_absent_fields(self):
        from copy import deepcopy
        self.historical()
        with Catalog(self.path) as catalog:
            old = catalog.get('AS-000001')
            copied = deepcopy(old.candidate)
            self.assertTrue(copied.classification_field_absent('family'))
            self.assertEqual(catalog.confirm(old.as_id, 1, copied), old)
        self.assertEqual(self.historical_payload(), HISTORICAL)
