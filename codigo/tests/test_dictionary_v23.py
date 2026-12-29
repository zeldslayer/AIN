"""VT06–VT08: public CatalogV3 evidence and historical claims, synthetic only."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE, RAW


class DictionaryV23Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'
        self.context = {
            'ai': {'state': 'known', 'literal': 'SyntheticAI'},
            'family': {'state': 'known', 'literal': 'Roads'},
            'elevation': {'state': 'unknown', 'literal': None},
        }

    @staticmethod
    def evidence(source, purpose, note, record=1, ordinal=0):
        return dict(source_id=source, member_no=1, record_no=record,
                    ordinal=ordinal, purpose=purpose, note=note)

    def fixture(self, catalog):
        source = catalog.import_source(RAW, PROVENANCE, 0)['source_id']
        property_id = catalog.query_revision(1)['definitions'][0]['property_id']
        return source, dict(
            property_id=property_id, context=self.context, role='definition',
            availability='present', applicability='unknown', value_state='known',
            value_type='text', value_text='Synthetic fixture', native_unit=None,
            verification='hypothesis', effect_state='unknown', effect_text=None,
            observation=None, reason='  Explicit synthetic reason: Café\u0301  ',
            metric_state='unknown', evidence=(
                self.evidence(source, 'original', 'Synthetic definition anchor'),
                self.evidence(source, 'context', 'Explicit synthetic context'),
            ))

    def test_vt06_exact_locators_order_reason_and_original_bytes(self):
        raw = ('heading\tSynthetic context Café\r\n'
               'property\tRoad\tSyntheticWidth\tSynthetic description\tα\tα\r\n'
               '\n').encode('utf-8')
        provenance = dict(PROVENANCE, name='support.tsv')
        with CatalogV3(self.path) as catalog:
            original, claim = self.fixture(catalog)
            initial = catalog.query_revision(1)
            support = catalog.import_source(raw, provenance, 1)['source_id']
            source_snapshot = catalog.query_revision(2)
            evidence = (
                self.evidence(support, 'identity', '  Declaración sintética, no identidad CS1  ', 2),
                self.evidence(original, 'original', 'Original explícito'),
                self.evidence(support, 'context', 'Contexto explícito'),
                self.evidence(support, 'observation', 'α duplicada', 2, 2),
                self.evidence(support, 'observation', 'α duplicada', 2, 1),
                self.evidence(support, 'observation', 'α duplicada', 2, 2),
                self.evidence(support, 'verification', 'Verificación sintética declarada', 2),
            )
            claim = dict(claim, verification='verified', evidence=evidence)
            self.assertEqual(catalog.register_claims(2, [claim]), 3)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), initial)
            self.assertEqual(catalog.query_revision(2), source_snapshot)
            snapshot = catalog.query_revision(3)
            self.assertEqual(snapshot, dict(source_snapshot, revision=3))
            sources = {row['source_id']: row for row in snapshot['sources']}
            self.assertEqual(sources[original]['raw_bytes'], RAW)
            self.assertEqual(sources[support], dict(source_id=support, raw_bytes=raw, provenance=provenance))
            returned = catalog.query_claims(3, claim['property_id'], self.context)
            self.assertEqual(returned, dict(revision=3, claims=(dict(claim, claim_no=1),)))
            occurrences = {(row['source_id'], row['member_no'], row['record_no'], row['ordinal']): row
                           for row in snapshot['occurrences']}
            locations = tuple(occurrences[tuple(row[k] for k in ('source_id','member_no','record_no','ordinal'))]
                              for row in returned['claims'][0]['evidence'])
            self.assertEqual(tuple((row['kind'], row['literal']) for row in locations), (
                ('property', 'SyntheticWidth'), ('property', 'SyntheticWidth'),
                ('heading', 'Synthetic context Café'), ('option', 'α'), ('option', 'α'),
                ('option', 'α'), ('property', 'SyntheticWidth')))
            self.assertEqual(catalog.query_claims(2, claim['property_id'], self.context),
                             dict(revision=2, claims=()))

    def test_vt07_invalid_evidence_rejects_entire_lot(self):
        with CatalogV3(self.path.with_name('foreign.sqlite3')) as foreign:
            foreign_source = foreign.import_source(RAW, PROVENANCE, 0)['source_id']
        with CatalogV3(self.path) as catalog:
            original, claim = self.fixture(catalog)
            initial = catalog.query_revision(1)
            raw = (b'property\tRoad\tSyntheticWidth\tConflicting description\n'
                   b'property\tLane\tOtherProperty\tOther description\tOpt\n'
                   b'heading\tSynthetic heading\n')
            support = catalog.import_source(raw, dict(PROVENANCE, name='conflicting.tsv'), 1)['source_id']
            self.assertEqual(catalog.register_claims(2, [claim]), 3)
            current = catalog.query_claims(3, claim['property_id'], self.context)
            snapshot = catalog.query_revision(3)
            orig, context = claim['evidence']
            # A future source relative to the requested historical revision is
            # not usable there. The old revision cannot be written at all.
            self.assertNotIn(support, {row['source_id'] for row in initial['sources']})
            with self.assertRaises(ValueError):
                catalog.register_claims(1, [dict(claim, evidence=(
                    orig, self.evidence(support, 'context', 'Not visible in revision 1')))])
            partials = [dict((k, v) for k, v in orig.items() if k != field)
                        for field in ('source_id', 'member_no', 'record_no', 'ordinal', 'note', 'purpose')]
            invalid = [
                (), None, [orig], [context],
                [self.evidence(original, 'identity', 'Not a replacement for original'), context],
                [orig, self.evidence(original, 'identity', 'Not a replacement for context')],
                [orig, context, self.evidence(original, 'unrecognized', 'Invalid purpose')],
                [dict(orig, source_id=foreign_source), context],
                [dict(orig, source_id='nonexistent'), context],
                [dict(orig, record_no=100), context],
                [dict(orig, member_no=2), context],
                [dict(orig, ordinal=1), context],
                [dict(orig, member_no=True), context],
                [dict(orig, record_no=0), context],
                [dict(orig, ordinal=-1), context],
                *([orig, context, dict(self.evidence(support, 'identity', 'Out of SQLite range'), **{field: 2**63})]
                  for field in ('member_no', 'record_no', 'ordinal')),
                [dict(orig, note='  '), context],
                [orig, dict(context, source_id=foreign_source)],
                [orig, context, self.evidence(support, 'identity', 'Missing occurrence', 99)],
                [orig, context, self.evidence(support, 'identity', ' ')],
                [self.evidence(support, 'original', 'Ambiguous conflicting anchor'), context],
                [self.evidence(support, 'original', 'Other property', 2), context],
                [self.evidence(support, 'original', 'Option not a property', 2, 1), context],
                [self.evidence(support, 'original', 'Heading not a property', 3), context],
                *([partial, context] for partial in partials),
            ]
            for item in invalid:
                with self.subTest(evidence=item):
                    with self.assertRaises(ValueError):
                        catalog.register_claims(3, [claim, dict(claim, evidence=item)])
                    self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context), current)
                    self.assertEqual(catalog.query_revision('latest'), snapshot)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), initial)
            self.assertEqual(catalog.query_revision('latest'), snapshot)
            self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context), current)
            self.assertEqual(catalog.query_claims(2, claim['property_id'], self.context),
                             dict(revision=2, claims=()))

    def test_vt08_multiple_claims_survive_interleaved_source_and_reopen(self):
        additional_raw = (b'property\tRoad\tSyntheticWidth\tIncompatible description\n'
                          b'heading\tAdditional synthetic context\n')
        additional_provenance = dict(PROVENANCE, name='additional.tsv')
        with CatalogV3(self.path) as catalog:
            source, claim = self.fixture(catalog)
            snapshot1 = catalog.query_revision(1)
            contrary = dict(claim, value_text='Contrary synthetic declaration',
                            reason='Independent synthetic assertion')
            # Both conflicting and literally identical declarations remain distinct.
            self.assertEqual(catalog.register_claims(1, [claim, contrary, claim]), 2)
            expected = tuple(dict(item, claim_no=i) for i, item in enumerate((claim, contrary, claim), 1))
            snapshot2 = catalog.query_revision(2)
            self.assertEqual(catalog.query_claims(2, claim['property_id'], self.context),
                             dict(revision=2, claims=expected))
            imported = catalog.import_source(additional_raw, additional_provenance, 2)
            self.assertEqual(imported['revision'], 3)
            self.assertEqual(imported['state'], 'new')
            snapshot3 = catalog.query_revision(3)
            self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context),
                             dict(revision=3, claims=expected))
            # Conflicting documentary identity stays ambiguous, not linked by order.
            conflicting, = [row for row in snapshot3['bindings']
                           if row['source_id'] == imported['source_id'] and row['record_no'] == 1]
            self.assertEqual((conflicting['binding_state'], conflicting['property_id']), ('ambiguous', None))
            self.assertEqual(snapshot3['definitions'], snapshot2['definitions'])
            self.assertEqual(catalog.import_source(additional_raw, additional_provenance, 3),
                             dict(imported, state='unchanged'))
            self.assertEqual(catalog.query_revision('latest'), snapshot3)
            later = dict(claim, evidence=claim['evidence'] + (
                self.evidence(imported['source_id'], 'context', 'Additional visible context', 2),))
            self.assertEqual(catalog.register_claims(3, [later]), 4)
        with CatalogV3(self.path) as catalog:
            for number, snapshot, claims in ((1, snapshot1, ()), (2, snapshot2, expected),
                                             (3, snapshot3, expected)):
                with self.subTest(revision=number):
                    self.assertEqual(catalog.query_revision(number), snapshot)
                    self.assertEqual(catalog.query_claims(number, claim['property_id'], self.context),
                                     dict(revision=number, claims=claims))
            self.assertEqual(catalog.query_revision('latest'), dict(snapshot3, revision=4))
            self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context),
                             dict(revision=4, claims=expected + (dict(later, claim_no=4),)))
            self.assertEqual({r['source_id']: r['raw_bytes'] for r in
                              catalog.query_revision(4)['sources']},
                             {source: RAW, imported['source_id']: additional_raw})
