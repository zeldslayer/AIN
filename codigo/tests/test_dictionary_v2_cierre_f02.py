"""FT01–FT05: ratified negative observation and evidence at CatalogV3."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE, RAW


class DictionaryV2CierreF02Tests(unittest.TestCase):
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

    def fixture(self, catalog, raw=RAW):
        source = catalog.import_source(raw, PROVENANCE, 0)['source_id']
        property_id = catalog.query_revision(1)['definitions'][0]['property_id']
        claim = dict(property_id=property_id, context=self.context,
                     role='definition', availability='present', applicability='unknown',
                     value_state='known', value_type='text', value_text='Synthetic value',
                     native_unit=None, verification='hypothesis', effect_state='unknown',
                     effect_text=None, observation=None, reason='Synthetic fixture only',
                     metric_state='unknown', evidence=(
                         self.evidence(source, 'original', 'Synthetic definition anchor'),
                         self.evidence(source, 'context', 'Explicit synthetic context'),
                     ))
        return source, claim

    def assert_revision(self, catalog, revision, claim, snapshot, claims):
        self.assertEqual(catalog.query_revision(revision), snapshot)
        self.assertEqual(catalog.query_claims(revision, claim['property_id'], self.context),
                         dict(revision=snapshot['revision'], claims=claims))

    def test_ft01_h02_reject_unobserved_negative_and_preserve_revision(self):
        with CatalogV3(self.path) as catalog:
            source, claim = self.fixture(catalog)
            initial = catalog.query_revision(1)
            invalid = dict(claim, effect_state='no_effect_observed',
                           observation='scope: synthetic run A\nNo observation performed',
                           evidence=claim['evidence'] + (
                               self.evidence(source, 'observation', 'No observation performed'),))
            with self.assertRaisesRegex(ValueError, 'Ausencia de efecto exige alcance y resultado'):
                catalog.register_claims(1, [invalid])
            self.assert_revision(catalog, 'latest', claim, initial, ())
            self.assertEqual(catalog.register_claims(1, [claim]), 2)
            current = catalog.query_revision(2)
            expected = (dict(claim, claim_no=1),)
            with self.assertRaisesRegex(ValueError, 'Ausencia de efecto exige alcance y resultado'):
                catalog.register_claims(2, [claim, invalid])
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)
        with CatalogV3(self.path) as catalog:
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)

    def test_ft02_exact_negative_grammar_and_literal_roundtrip(self):
        with CatalogV3(self.path) as catalog:
            source, claim = self.fixture(catalog)
            initial = catalog.query_revision(1)
            observed = claim['evidence'] + (
                self.evidence(source, 'observation', 'Literal note; no semantic inference'),)
            positive = [
                f'scope: synthetic run A{separator}{result}{ending}'
                for separator in ('\n', '\r\n')
                for result in ('result: no_effect_observed', 'No effect observed')
                for ending in ('', '\n', '\r\n')
            ]
            lot = [dict(claim, effect_state='no_effect_observed', observation=value,
                        evidence=observed) for value in positive]
            self.assertEqual(catalog.register_claims(1, lot), 2)
            current = catalog.query_revision(2)
            expected = tuple(dict(item, claim_no=i) for i, item in enumerate(lot, 1))
            invalid = (
                'scope: synthetic run A', 'scope: synthetic run A\nresult: observed_effect',
                'scope: synthetic run A\nresult: no_effect_observed\nresult: no_effect_observed',
                'scope: \nNo effect observed', 'scope: \t \nNo effect observed',
                'scope: A\nNo effect observed\n\n', 'scope: A\nNo effect observed\nextra',
                'No effect observed', 'scope: A\nno effect observed',
                'scope: A\nNo effect observed ', 'scope: A\n result: no_effect_observed',
                'scope: A\nresult: NO_EFFECT_OBSERVED', 'scope: A\nresult: no_effect_observed ',
                'scope: A\n\nNo effect observed', 'scope: A\nscope: B\nNo effect observed',
                'scope: A\rNo effect observed', 'scope: A\u2028No effect observed',
                'scope: A\u2028B\nNo effect observed', 'scope: A\rB\nNo effect observed',
                'scope: A\nNo effect observed\r', '\nscope: A\nNo effect observed',
                'scope: A\nNo observation performed',
            )
            for value in invalid:
                with self.subTest(observation=value):
                    with self.assertRaises(ValueError):
                        catalog.register_claims(2, [dict(lot[0], observation=value)])
                    self.assert_revision(catalog, 'latest', claim, current, expected)
            with self.assertRaises(ValueError):
                catalog.register_claims(2, [dict(lot[0], evidence=claim['evidence'])])
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)
        with CatalogV3(self.path) as catalog:
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)

    def test_ft03_effect_and_verification_remain_independent(self):
        with CatalogV3(self.path) as catalog:
            source, claim = self.fixture(catalog)
            initial = catalog.query_revision(1)
            observed = claim['evidence'] + (
                self.evidence(source, 'observation', 'Synthetic observation, unrelated to effect'),)
            verified = claim['evidence'] + (
                self.evidence(source, 'verification', 'Synthetic verification'),)
            lot = [
                dict(claim, effect_state='unknown', verification='observed',
                     observation='Unrelated observation', evidence=observed),
                dict(claim, effect_state='pending', verification='hypothesis',
                     observation='Not investigated', evidence=observed),
                dict(claim, effect_state='not_applicable', verification='unknown',
                     observation='Independent observation', evidence=observed),
                dict(claim, effect_state='observed_effect', verification='pending',
                     effect_text='Synthetic effect', observation='Unstructured positive', evidence=observed),
                dict(claim, effect_state='no_effect_observed', verification='hypothesis',
                     observation='scope: A\nresult: no_effect_observed', evidence=observed),
                dict(claim, effect_state='unknown', verification='verified', evidence=verified),
            ]
            self.assertEqual(catalog.register_claims(1, lot), 2)
            current = catalog.query_revision(2)
            expected = tuple(dict(item, claim_no=i) for i, item in enumerate(lot, 1))
            for change in (dict(lot[3], effect_text=None), dict(lot[3], observation=None),
                           dict(lot[3], evidence=claim['evidence']),
                           dict(lot[0], evidence=claim['evidence']),
                           dict(lot[5], evidence=claim['evidence'])):
                with self.assertRaises(ValueError):
                    catalog.register_claims(2, [change])
                self.assert_revision(catalog, 'latest', claim, current, expected)
        with CatalogV3(self.path) as catalog:
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)

    def test_ft04_native_unit_original_exact_literal_no_conversion(self):
        with CatalogV3(self.path) as catalog:
            source, claim = self.fixture(catalog)
            initial = catalog.query_revision(1)
            context = claim['evidence'][1]
            valid = dict(claim, native_unit='fixture-unit', value_type='decimal', value_text='-00.0100',
                         evidence=(self.evidence(source, 'original', 'Declaration\r\nnative_unit: fixture-unit'),
                                   context))
            self.assertEqual(catalog.register_claims(1, [valid]), 2)
            current = catalog.query_revision(2)
            expected = (dict(valid, claim_no=1),)
            for note in ('native_unit: fixture-unit-other', ' native_unit: fixture-unit',
                         'native_unit: fixture-unit ', 'Native_unit: fixture-unit'):
                with self.subTest(note=note):
                    with self.assertRaises(ValueError):
                        catalog.register_claims(2, [dict(valid, evidence=(
                            self.evidence(source, 'original', note), context))])
            for purpose in ('observation', 'identity'):
                with self.subTest(purpose=purpose):
                    with self.assertRaises(ValueError):
                        catalog.register_claims(2, [dict(valid, evidence=claim['evidence'] + (
                            self.evidence(source, purpose, 'native_unit: fixture-unit'),))])
            self.assert_revision(catalog, 'latest', claim, current, expected)
            self.assertFalse({'metric_unit', 'metric_text', 'factor_num', 'factor_den'} &
                             catalog.query_claims(2, claim['property_id'], self.context)['claims'][0].keys())
        with CatalogV3(self.path) as catalog:
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)

    def test_ft05_original_property_not_linked_option_or_heading(self):
        raw = b'property\tRoad\tSyntheticWidth\tSynthetic description\tOption A\nheading\tContext\n'
        with CatalogV3(self.path) as catalog:
            source, claim = self.fixture(catalog, raw)
            initial = catalog.query_revision(1)
            bindings = {(row['record_no'], row['ordinal']): row for row in initial['bindings']}
            self.assertEqual((bindings[1, 1]['binding_state'], bindings[1, 1]['property_id']),
                             ('linked', claim['property_id']))
            option = self.evidence(source, 'identity', 'Additional visible option, no inference', ordinal=1)
            heading = self.evidence(source, 'context', 'Additional visible heading', record=2)
            valid = dict(claim, evidence=claim['evidence'] + (option, heading))
            self.assertEqual(catalog.register_claims(1, [valid]), 2)
            current = catalog.query_revision(2)
            expected = (dict(valid, claim_no=1),)
            for bad_anchor in (dict(option, purpose='original'), dict(heading, purpose='original')):
                with self.subTest(anchor=bad_anchor):
                    with self.assertRaises(ValueError):
                        catalog.register_claims(2, [valid, dict(claim, evidence=(
                            bad_anchor, claim['evidence'][1]))])
                    self.assert_revision(catalog, 'latest', claim, current, expected)
        with CatalogV3(self.path) as catalog:
            self.assert_revision(catalog, 1, claim, initial, ())
            self.assert_revision(catalog, 'latest', claim, current, expected)
