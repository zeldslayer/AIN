"""VT03–VT05: explicit synthetic claim semantics at the public CatalogV3 seam."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE, RAW


class DictionaryV22Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'
        self.context = {
            'ai': {'state': 'known', 'literal': 'SyntheticAI'},
            'family': {'state': 'known', 'literal': 'Roads'},
            'elevation': {'state': 'unknown', 'literal': None},
        }

    def fixture(self, catalog):
        source = catalog.import_source(RAW, PROVENANCE, 0)['source_id']
        property_id = catalog.query_revision(1)['definitions'][0]['property_id']
        self.anchor = dict(source_id=source, member_no=1, record_no=1, ordinal=0)
        return dict(property_id=property_id, context=self.context,
                    role='definition', availability='present', applicability='unknown',
                    value_state='known', value_type='text', value_text='synthetic',
                    native_unit=None, verification='hypothesis', effect_state='unknown',
                    effect_text=None, observation=None, reason='Synthetic fixture only',
                    metric_state='unknown', evidence=(
                        self.evidence('original', 'Synthetic definition anchor'),
                        self.evidence('context', 'Explicit synthetic context'),
                    ))

    def evidence(self, purpose, note):
        return dict(self.anchor, purpose=purpose, note=note)

    def test_vt03_typed_lexemes_and_distinct_null_states_reopen(self):
        cases = (
            ('present', 'known', 'int', '0'),
            ('present', 'known', 'bool', 'false'),
            ('present', 'known', 'bool', 'true'),
            ('present', 'known', 'decimal', '0.0'),
            ('present', 'known', 'text', '0'),
            ('present', 'known', 'text', ''),
            ('present', 'known', 'int', '-0007'),
            ('present', 'known', 'decimal', '-00.0100'),
            ('present', 'known', 'text', '  Café\u0301  '),
            ('present', 'native_none', None, None),
            ('field_absent', 'absent', None, None),
            ('unknown', 'unknown', None, None),
            ('unknown', 'not_applicable', None, None),
            ('present', 'pending', None, None),
        )
        with CatalogV3(self.path) as catalog:
            claim = self.fixture(catalog)
            lot = [dict(claim, availability=a, value_state=s, value_type=t, value_text=v)
                   for a, s, t, v in cases]
            self.assertEqual(catalog.register_claims(1, lot), 2)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_claims(2, claim['property_id'], self.context),
                             dict(revision=2, claims=tuple(dict(c, claim_no=i)
                                                          for i, c in enumerate(lot, 1))))
            self.assertEqual(catalog.query_claims(1, claim['property_id'], self.context),
                             dict(revision=1, claims=()))

    def test_vt04_independent_axes_and_explicit_support_without_conversion(self):
        with CatalogV3(self.path) as catalog:
            claim = self.fixture(catalog)
            observed = claim['evidence'] + (
                self.evidence('observation', 'Synthetic one-run observation only'),)
            verified = claim['evidence'] + (
                self.evidence('verification', 'Synthetic verification declaration only'),)
            unit = (
                self.evidence('original', 'Explicit synthetic unit declaration\nnative_unit: fixture-unit'),
                claim['evidence'][1],
            )
            lot = [
                # Applicability is neither derived from value nor verification.
                dict(claim, applicability='not_applicable', metric_state='not_applicable'),
                dict(claim, applicability='applicable', verification='hypothesis',
                     effect_state='unknown', metric_state='pending'),
                dict(claim, applicability='pending', verification='pending',
                     effect_state='pending'),
                dict(claim, verification='unknown', effect_state='not_applicable'),
                dict(claim, verification='observed', effect_state='unknown',
                     observation='One synthetic observation; effect not investigated', evidence=observed),
                dict(claim, verification='hypothesis', effect_state='no_effect_observed',
                     observation='scope: synthetic run A only\nNo effect observed', evidence=observed),
                dict(claim, verification='observed', effect_state='observed_effect',
                     effect_text='Exact synthetic response, not CS1', observation='Synthetic run B only',
                     evidence=observed),
                dict(claim, verification='verified', effect_state='unknown', evidence=verified),
                dict(claim, value_type='decimal', value_text='0.00', native_unit='fixture-unit',
                     metric_state='unknown', evidence=unit),
            ]
            self.assertEqual(catalog.register_claims(1, lot), 2)
        with CatalogV3(self.path) as catalog:
            returned = catalog.query_claims('latest', claim['property_id'], self.context)
            self.assertEqual(returned, dict(revision=2, claims=tuple(
                dict(item, claim_no=i) for i, item in enumerate(lot, 1))))
            for item in returned['claims']:
                self.assertFalse({'metric_unit', 'metric_text', 'factor_num', 'factor_den'} & item.keys())

    def test_vt05_contradictions_rejected_without_partial_revision(self):
        with CatalogV3(self.path) as catalog:
            claim = self.fixture(catalog)
            self.assertEqual(catalog.register_claims(1, [claim]), 2)
            old = catalog.query_claims(1, claim['property_id'], self.context)
            current = catalog.query_claims(2, claim['property_id'], self.context)
            observed = claim['evidence'] + (self.evidence('observation', 'One synthetic run'),)
            invalid = [
                dict(verification='observed', observation='Synthetic run'),
                dict(verification='observed', evidence=observed),
                dict(verification='verified'),
                dict(verification='verified', evidence=claim['evidence'] +
                     (self.evidence('verification', '  '),)),
                dict(effect_state='no_effect_observed', observation='One synthetic run'),
                dict(effect_state='no_effect_observed', evidence=observed),
                dict(effect_state='no_effect_observed', observation='No observation performed', evidence=observed),
                dict(effect_state='no_effect_observed', observation='scope: ', evidence=observed),
                dict(effect_state='no_effect_observed', observation='scope: synthetic run A', evidence=observed),
                dict(effect_state='observed_effect', effect_text='Synthetic effect', observation='Run'),
                dict(effect_state='observed_effect', observation='Run', evidence=observed),
                dict(native_unit='fixture-unit'),
                dict(native_unit='fixture-unit', evidence=claim['evidence'] +
                     (self.evidence('observation', 'native_unit: fixture-unit'),)),
                dict(native_unit='fixture-unit', evidence=(
                     self.evidence('original', 'native_unit: fixture-unit-other'), claim['evidence'][1])),
                dict(native_unit=' '), dict(native_unit=1),
                dict(value_type='bool', value_text='False'),
                dict(value_type='int', value_text='+1'),
                dict(value_type='int', value_text='1e2'),
                dict(value_type='int', value_text='١'),
                dict(value_type='decimal', value_text='.5'),
                dict(value_type='decimal', value_text='1.'),
                dict(value_type='decimal', value_text='NaN'),
                dict(value_type='decimal', value_text='1e2'),
                dict(value_type='decimal', value_text=0.5),
                dict(value_type='bool', value_text=False),
                dict(value_type='int', value_text=0),
                dict(value_type='text', value_text=None),
                dict(value_type='invalid'), dict(value_type=None),
                dict(value_state='unknown'),
                dict(value_state='native_none', value_type=None, value_text=None, availability='unknown'),
                dict(value_state='absent', value_type=None, value_text=None),
                dict(value_state='pending', value_type=None, value_text=None, availability='field_absent'),
                dict(availability='unknown'), dict(availability='invalid'),
                dict(value_state='invalid', value_type=None, value_text=None),
                dict(reason=' '), dict(role='adaptation'),
                dict(applicability='invalid'), dict(verification='invalid'),
                dict(effect_state='invalid'), dict(metric_state='converted'),
                dict(metric_unit='m'), dict(metric_text='1.0'), dict(factor_num=1), dict(factor_den=2),
                dict(effect_text=1), dict(observation=False),
            ]
            invalid.extend(dict(evidence=claim['evidence'] + (self.evidence(p, 'Synthetic'),))
                           for p in ('donor', 'adaptation', 'conversion'))
            for change in invalid:
                with self.subTest(change=change):
                    with self.assertRaises(ValueError):
                        catalog.register_claims(2, [dict(claim, **change)])
                    self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context), current)
                    self.assertEqual(catalog.query_claims(1, claim['property_id'], self.context), old)
