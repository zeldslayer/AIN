"""S01.5.3: public integrated query; synthetic SQLite fixtures only."""
from contextlib import closing, contextmanager
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import sqlite3

from ain.catalog import Catalog
from ain.common_query import query_network
from ain.domain import Candidate, Datum, AIObservation, VariantDeclarations, VariantDescriptor, NSWApplicability
from ain.evidence import Source, Measure
from ain.ground import Ground, Strip

FAMILIES = ('Roads', 'Quays', 'Flood Walls', 'Canals', 'Fences')
SOURCE = Source('fixture', 'Synthetic', '1', 'row', 'fixture', '2026-12-28')


@contextmanager
def _fixture_transaction(path):
    with closing(sqlite3.connect(path)) as db, db:
        yield db


class IntegratedQueryTests(unittest.TestCase):
    def setUp(self):
        tmp = self.enterContext(TemporaryDirectory())
        self.path = Path(tmp) / 'synthetic.sqlite3'
        self.catalog = self.enterContext(Catalog(self.path))

    def query(self, saved=None, **kwargs):
        if saved is not None:
            kwargs.update(as_id=saved.as_id, revision=saved.revision)
        return query_network(self.catalog, **kwargs)

    def test_five_contracts_and_dimensions(self):
        expected = [('semiancho', 'applicable', 'applicable', 'applicable'),
                    ('Corner Radius', 'raw_only', 'not_applicable', 'not_applicable'),
                    ('semiancho', 'raw_only', 'not_applicable', 'not_applicable'),
                    ('semiancho', 'raw_only', 'not_applicable', 'not_applicable'),
                    (None, 'unknown', 'unknown', 'unknown')]
        for family, rules in zip(FAMILIES, expected):
            with self.subTest(family=family):
                result = self.query(family_context=family)
                self.assertEqual(result.contract.name, family)
                self.assertEqual((result.contract.parameter('HW').meaning,
                                  result.contract.parameter('PW').applicability,
                                  result.contract.parameter('W').applicability,
                                  result.contract.parameter('C').applicability), rules)
                self.assertIsNone(result.revision)
                self.assertIsNone(result.ground)
        self.assertEqual(self.query(family_context='Fences').contract.parameter('HW').applicability, 'unknown')
        self.assertEqual(self.catalog.divisions(), ('Roads', 'Auxiliary Networks', 'Props', 'Decals'))
        self.assertEqual(self.catalog.active(), ())

    def test_classification_explicit_states_and_historical_absence(self):
        legacy = self.catalog.create(Candidate('Roads', 'legacy', 'fixture'))
        current = self.catalog.confirm(legacy.as_id, 1, replace(
            legacy.candidate, family=Datum('desconocido', reason='sin fuente'),
            ai=Datum('pendiente', reason='por decidir', candidate='SyntheticAI'),
            shader=Datum('no aplicable', reason='fixture')))
        old = self.query(legacy, family_context='Roads').classification
        new = self.query(current, family_context='Roads').classification
        self.assertEqual((old.family_state, old.ai_state, old.shader_state),
                         ('historical_absent',) * 3)
        self.assertEqual((new.family_state, new.ai_state, new.shader_state),
                         ('desconocido', 'pendiente', 'no aplicable'))
        self.assertEqual(new.ai, current.candidate.ai)
        self.assertEqual(new.shader, current.candidate.shader)
        self.assertEqual(new.family, current.candidate.family)
        self.assertEqual((old.ai_gate, new.ai_gate), ('historical_absent', 'pendiente'))
        self.assertFalse(old.certified)
        self.assertFalse(new.certified)
        for datum in (Datum('desconocido', reason='sin fuente'),
                      Datum('no aplicable', reason='fixture')):
            saved = self.catalog.create(Candidate('Roads', 'synthetic', 'fixture', ai=datum))
            classification = self.query(saved, family_context='Roads').classification
            self.assertEqual(classification.ai_gate, datum.state)
            self.assertFalse(classification.certified)
        self.assertIsNone(self.query(family_context='Roads').classification)

    def test_ai_observation_gate_preserves_conflicts_and_context(self):
        absent = AIObservation('prefab', Datum('desconocido', reason='FIELD_ABSENT'), SOURCE, True)
        same = AIObservation('prefab', Datum('conocido', 'SyntheticAI'), SOURCE)
        other = AIObservation('prefab', Datum('conocido', 'syntheticAI'), SOURCE)
        for observations, states, expected_gate in (
                (None, (), 'declared_unconfirmed'), ((), (), 'declared_unconfirmed'),
                ((absent,), ('field_absent',), 'declared_unconfirmed'),
                ((same,), ('concordant',), 'concordant'),
                ((other,), ('discrepant',), 'discrepant'),
                ((same, other, absent), ('concordant', 'discrepant', 'field_absent'), 'discrepant')):
            saved = self.catalog.create(Candidate(
                'Roads', 'synthetic', 'fixture', family=Datum('conocido', 'Roads', 'fixture'),
                family_reference='assigned', ai=Datum('conocido', 'SyntheticAI'),
                observations=observations))
            for context in ('Roads', 'Quays', None):
                result = self.query(saved, family_context=context).classification
                self.assertEqual(result.observations, observations)
                self.assertEqual(result.observation_states, states)
                self.assertEqual(result.ai, saved.candidate.ai)
                self.assertEqual(result.family_reference, 'assigned')
                self.assertEqual(result.family_matches_context, context == 'Roads')
                self.assertFalse(result.certified)
                self.assertEqual(result.ai_gate, expected_gate)
        unknown = self.catalog.create(Candidate('Roads', 'unknown', 'fixture',
                                                ai=Datum('desconocido', reason='unclassified'),
                                                observations=(same,)))
        gate = self.query(unknown, family_context='Roads').classification
        self.assertEqual(gate.observation_states, ('unclassified',))
        self.assertEqual(gate.ai_gate, 'desconocido')
        self.assertFalse(gate.family_matches_context)
        for kwargs in ({}, {'family': Datum('desconocido', reason='no clasificación')}):
            saved = self.catalog.create(Candidate('Roads', 'synthetic', 'fixture',
                ai=Datum('conocido', 'SyntheticAI'), observations=(same,), **kwargs))
            classification = self.query(saved, family_context='Roads').classification
            self.assertEqual(classification.ai_gate, 'concordant')
            self.assertFalse(classification.family_matches_context)
            self.assertFalse(classification.certified)
            self.assertEqual(classification.family_reference, '')
            self.assertEqual(self.catalog.get(saved.as_id, 1), saved)

    def test_variant_and_nsw_declarations_require_authoritative_revision(self):
        saved = self.catalog.create(Candidate('Roads', 'one', 'fixture'))
        latest = self.catalog.confirm(saved.as_id, 1, replace(saved.candidate, name='two'))
        other = self.catalog.create(Candidate('Roads', 'other', 'fixture'))
        a = VariantDescriptor(Datum('conocido', 'v1'), Datum('conocido', 'Ground'))
        b = VariantDescriptor(Datum('conocido', 'v2'), Datum('conocido', 'Bridge'))
        variants = VariantDeclarations(saved, (a, b))
        nsw = NSWApplicability(saved, 'fixture/rule', 'applicable', Datum('conocido', 'S'))
        result = self.query(saved, family_context='Roads', variants=variants, nsw=nsw)
        self.assertEqual((result.variants, result.nsw), (variants, nsw))
        self.assertIsNone(self.query(latest).variants)
        self.assertIsNone(self.query(latest).nsw)
        self.assertEqual(self.query(saved, variants=VariantDeclarations(saved, ())).variants.descriptors, ())
        for fake in (latest, other, replace(saved, production_state='inventado'),
                     replace(saved, candidate=replace(saved.candidate, name='fabricado')),
                     replace(saved, revision=True),
                     replace(saved, candidate=replace(saved.candidate, family=Datum(
                         'desconocido', reason='Campo ausente en la revisión histórica')))):
            with self.subTest(fake=fake):
                with self.assertRaises(ValueError):
                    self.query(saved, variants=VariantDeclarations(fake, (a,)))
                with self.assertRaises(ValueError):
                    self.query(saved, nsw=NSWApplicability(fake, 'fixture/rule', 'applicable', Datum('conocido', 'S')))
        with self.assertRaises(ValueError):
            self.query(variants=variants)
        with self.assertRaises(ValueError):
            self.query(nsw=nsw)
        with self.assertRaises(ValueError):
            self.query(saved, family_context='Quays', nsw=nsw)
        for key in ('variants', 'nsw'):
            with self.assertRaises(ValueError):
                self.query(saved, **{key: ()})
        aux = self.catalog.create(Candidate('Auxiliary Networks', 'aux', 'fixture'))
        with self.assertRaises(ValueError):
            VariantDeclarations(aux, (a, b))
        with self.assertRaises(ValueError):
            NSWApplicability(aux, 'fixture/rule', 'applicable', Datum('conocido', 'S'))
        aux_variant = VariantDeclarations(aux, (a,))
        aux_nsw = NSWApplicability(aux, 'fixture/rule', 'not_applicable', Datum('no aplicable', reason='aux'))
        result = self.query(aux, family_context='Quays', variants=aux_variant, nsw=aux_nsw)
        self.assertEqual((result.variants, result.nsw), (aux_variant, aux_nsw))

    def test_availability_manual_production_and_owner_destinations(self):
        expected = {'Roads': ('AIN-18', 'AIN-26A', 'S02', 'S05'),
                    'Quays': ('AIN-18', 'AIN-26A', 'S02', 'S05', '07B'),
                    'Flood Walls': ('AIN-18', 'AIN-26A', 'S02', 'S05', '07C'),
                    'Canals': ('AIN-18', 'AIN-26A', 'S02', 'S05', '07D'),
                    'Fences': ('AIN-18', 'AIN-26A', 'S02', 'S05', '07E')}
        common_scopes = ('curaduría de familias y N/S/W en su ámbito',
                         'revisiones, dependencias y producción en su ámbito',
                         'diccionario y evidencia de propiedades/AI',
                         'infraestructura visual específica')
        family_scopes = {'Roads': (), 'Quays': ('AI y Bridge',),
                         'Flood Walls': ('colisión, bloqueo de agua, Basic no generalizable',),
                         'Canals': ('terreno, agua, AI y donante',),
                         'Fences': ('evidencia nativa pendiente',)}
        for family in FAMILIES:
            division = 'Roads' if family == 'Roads' else 'Auxiliary Networks'
            saved = self.catalog.create(Candidate(division, family, 'fixture'))
            result = self.query(saved, family_context=family).availability
            self.assertEqual(result.road_editor_available, family == 'Roads')
            self.assertEqual(result.production_state, 'Propuesto')
            self.assertEqual(result.production_mode, 'manual_future')
            self.assertFalse(result.certified)
            self.assertEqual(tuple(owner for owner, _ in result.destinations), expected[family])
            self.assertEqual(tuple(scope for _, scope in result.destinations), common_scopes + family_scopes[family])
            contract_only = self.query(family_context=family).availability
            self.assertIsNone(contract_only.production_state)
            self.assertFalse(contract_only.certified)
        self.assertIsNone(self.query().availability)
        self.assertFalse(self.query(saved, family_context='Roads').availability.road_editor_available)
        self.assertEqual(self.query(saved).availability.production_state, 'Propuesto')

    def test_five_assets_historical_queries_preserve_real_publication_references(self):
        revisions = []
        for family in FAMILIES:
            division = 'Roads' if family == 'Roads' else 'Auxiliary Networks'
            measure = Measure(SOURCE, '2', 'm', 'huella', 'fixture', False, 'sin adaptación', 'literal')
            candidate = Candidate(division, family, 'fixture', references=('resource-fixture',),
                                  evidence=(measure,), geometry={'raw': family})
            if division == 'Roads':
                candidate = candidate.with_ground(Ground('1.5', (Strip('A', 'A', '8'),)))
            first = self.catalog.create(candidate)
            latest = self.catalog.confirm(first.as_id, 1, replace(
                candidate, family=Datum('conocido', family, 'fixture'), family_reference='fixture',
                ai=Datum('conocido', 'AI-' + family), shader=Datum('conocido', 'shader-fixture')))
            revisions.extend((first, latest))
        # SQL only seeds a fixture for a legacy publication reference; public Catalog is the oracle.
        with _fixture_transaction(self.path) as db:
            for first in revisions[::2]:
                db.execute('INSERT INTO publication_refs(asset_id,revision,reference) VALUES (?,?,?)',
                           (int(first.as_id.split('-')[1]), 1, 'fixture-publication'))
                db.execute('UPDATE revisions SET production_state=? WHERE asset_id=? AND revision=1',
                           ('Calificado', int(first.as_id.split('-')[1])))
        before = tuple(self.catalog.get(r.as_id, r.revision) for r in revisions)
        active = self.catalog.active()
        for _ in range(2):
            for record in before:
                for context in (*FAMILIES, None):
                    result = self.query(record, family_context=context)
                    self.assertEqual(result.revision, record)
                    self.assertEqual(result.revision.candidate.payload(), record.candidate.payload())
                    self.assertEqual(result.availability.production_state, record.production_state)
                    self.assertEqual(result.ground is not None,
                                     context == 'Roads' and record.candidate.division == 'Roads')
                    if record.revision == 1:
                        self.assertEqual(result.classification.family_state, 'historical_absent')
                        self.assertEqual(result.availability.production_state, 'Calificado')
        self.assertEqual(tuple(self.catalog.get(r.as_id, r.revision) for r in revisions), before)
        self.assertEqual(self.catalog.active(), active)
        for first in revisions[::2]:
            self.assertEqual(self.catalog.publication_references(first.as_id), ((1, 'fixture-publication'),))
        for division in ('Props', 'Decals'):
            record = self.catalog.create(Candidate(division, division, 'fixture'))
            for context in (*FAMILIES, None):
                self.assertEqual(self.query(record, family_context=context).revision, record)
                self.assertIsNone(self.query(record, family_context=context).ground)

    def test_declaration_rejects_equal_python_values_with_different_json_payload(self):
        saved = self.catalog.create(Candidate('Roads', 'fixture', 'fixture', geometry={'raw': 1}))
        fake = replace(saved, candidate=replace(saved.candidate, geometry={'raw': True}))
        self.assertEqual(fake, saved)  # Python bool/int equality must not authorize a changed payload.
        with self.assertRaises(ValueError):
            self.query(saved, variants=VariantDeclarations(fake, ()))
        with self.assertRaises(ValueError):
            self.query(saved, nsw=NSWApplicability(fake, 'fixture/rule', 'applicable', Datum('conocido', 'N')))
