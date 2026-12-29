"""VT01–VT02 at the approved public CatalogV3 boundary; isolated synthetic files."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE, RAW


class DictionaryV21Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'
        self.context = {
            'ai': {'state': 'known', 'literal': 'SyntheticAI'},
            'family': {'state': 'known', 'literal': 'Roads'},
            'elevation': {'state': 'unknown', 'literal': None},
        }

    def import_fixture(self, catalog):
        source = catalog.import_source(RAW, PROVENANCE, 0)['source_id']
        snapshot = catalog.query_revision(1)
        property_id = snapshot['definitions'][0]['property_id']
        anchor = dict(source_id=source, member_no=1, record_no=1, ordinal=0)
        claim = dict(property_id=property_id, context=self.context,
                     role='definition', availability='present', applicability='unknown',
                     value_state='known', value_type='text', value_text='Synthetic literal',
                     native_unit=None, verification='hypothesis', effect_state='unknown',
                     effect_text=None, observation=None, reason='Synthetic test declaration',
                     metric_state='unknown',
                     evidence=(
                         dict(anchor, purpose='original', note='Synthetic definition anchor'),
                         dict(anchor, purpose='context', note='Explicit synthetic context'),
                     ))
        return property_id, claim, snapshot

    def test_vt01_register_and_reopen_snapshot(self):
        with CatalogV3(self.path) as catalog:
            property_id, claim, initial = self.import_fixture(catalog)
            self.assertEqual(catalog.query_claims(1, property_id, self.context),
                             dict(revision=1, claims=()))
            self.assertEqual(catalog.register_claims(1, [claim]), 2)
        with CatalogV3(self.path) as catalog:
            expected = dict(revision=2, claims=(dict(claim, claim_no=1),))
            self.assertEqual(catalog.query_claims('latest', property_id, self.context), expected)
            self.assertEqual(catalog.query_claims(2, property_id, self.context), expected)
            self.assertEqual(catalog.query_claims(1, property_id, self.context),
                             dict(revision=1, claims=()))
            self.assertEqual(catalog.query_revision(1), initial)
            self.assertEqual(catalog.query_revision(2), dict(initial, revision=2))
            with self.assertRaises(KeyError):
                catalog.query_claims(3, property_id, self.context)
            with self.assertRaises(KeyError):
                catalog.query_claims(2, 'nonexistent-property', self.context)
            # VP01: even a V1 append must preserve the snapshot, not erase claims.
            catalog.import_source(b'property\tLane\tSyntheticOther\tDescription\n',
                                  dict(PROVENANCE, name='second.tsv'), 2)
            self.assertEqual(catalog.query_claims('latest', property_id, self.context),
                             dict(expected, revision=3))
            self.assertEqual(catalog.query_claims(2, property_id, self.context), expected)

    def test_vt02_exact_context_axes_without_wildcards(self):
        with CatalogV3(self.path) as catalog:
            property_id, claim, _ = self.import_fixture(catalog)
            absent = dict(self.context, elevation={'state': 'absent'})
            not_applicable = dict(self.context, elevation={'state': 'not_applicable'})
            case = dict(self.context, ai={'state': 'known', 'literal': 'syntheticAI'})
            composed = dict(self.context, family={'state': 'known', 'literal': 'Café'})
            decomposed = dict(self.context, family={'state': 'known', 'literal': 'Cafe\u0301'})
            contexts = (self.context, absent, not_applicable, case, composed, decomposed)
            lot = [dict(claim, context=c, value_text=f'fixture {i}') for i, c in enumerate(contexts)]
            self.assertEqual(catalog.register_claims(1, lot), 2)
            for i, c in enumerate(contexts):
                with self.subTest(context=c):
                    result = catalog.query_claims(2, property_id, c)
                    self.assertEqual(tuple((row['claim_no'], row['value_text']) for row in result['claims']),
                                     ((i+1, f'fixture {i}'),))
            for axis in ('ai', 'family', 'elevation'):
                missing = {k: v for k, v in self.context.items() if k != axis}
                invalid = (missing, dict(self.context, **{axis: {'state': 'known', 'literal': ''}}),
                           dict(self.context, **{axis: {'state': 'unknown', 'literal': 'not allowed'}}))
                for context in invalid:
                    with self.subTest(axis=axis, invalid=context):
                        with self.assertRaises(ValueError):
                            catalog.register_claims(2, [dict(claim, context=context)])
                        with self.assertRaises(ValueError):
                            catalog.query_claims(2, property_id, context)
            unmatched = dict(self.context, ai={'state': 'known', 'literal': ' SYNTHETICAI '})
            self.assertEqual(catalog.query_claims('latest', property_id, unmatched),
                             dict(revision=2, claims=()))
