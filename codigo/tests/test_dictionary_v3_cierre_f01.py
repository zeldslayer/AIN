"""V3-CIERRE/H02: atomic cross-action evidence integrity at CatalogV3."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE
from test_dictionary_v31 import evidence, locator, synthetic_claim
from test_dictionary_v32 import CONTEXT
from test_dictionary_v33 import reconcile
from test_dictionary_v34 import canonical


class DictionaryV3CloseF01Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def seed(self, catalog, ordinal=0, *, existing=False, independent=False):
        raw = b'property\tRoad\tA\toriginal\n'
        if existing:
            raw += b'property\tRoad\tB\tOld\n'
        source = catalog.import_source(raw, PROVENANCE, 0)['source_id']
        pids = {d['native_literal']: d['property_id']
                for d in catalog.query_revision(1)['definitions']}
        conflict = catalog.import_source(
            b'property\tRoad\tB\tSelected\tx\nproperty\tRoad\tB\tOther\nheading\tproof\n',
            dict(PROVENANCE, name='conflict'), 1)['source_id']
        declaration = dict(property_id=pids['A'], context=CONTEXT, native_unit='u',
                           metric_unit='m', factor_num='3', factor_den='2')
        factor = catalog.import_source(
            ('heading\tconversion: ' + canonical(declaration) + '\n').encode(),
            dict(PROVENANCE, name='factor'), 2)['source_id']
        claim = dict(synthetic_claim(pids['A'], source, CONTEXT),
                     value_type='decimal', value_text='0.50', native_unit='u',
                     evidence=[dict(evidence(source), note='native_unit: u'),
                               evidence(conflict, 'context', 3 if independent else 1, ordinal)])
        catalog.register_claims(3, [claim])
        conversion = dict(action='convert_dimension', **declaration,
                          anchor=dict(revision=4, claim_no=1), evidence=locator(factor))
        selection = reconcile(conflict)
        if existing:
            selection = dict(action='correct_metadata', property_id=pids['B'],
                             selected_root=locator(conflict),
                             changes=dict(native_description='Selected'),
                             evidence=[evidence(source, record=2), *selection['evidence']])
        return conversion, selection

    def assert_rejected(self, catalog, revision, actions):
        history = [catalog.query_semantic_revision(i) for i in range(1, revision+1)]
        for batch in (actions, actions[::-1]):
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(revision, batch, 'mixed')
            self.assertEqual(catalog.query_semantic_revision('latest'), history[-1])
            for i, snapshot in enumerate(history, 1):
                self.assertEqual(catalog.query_semantic_revision(i), snapshot)
            with self.assertRaises(KeyError):
                catalog.query_semantic_revision(revision+1)
        return history

    def test_h02_root_conflict_both_orders(self):
        with CatalogV3(self.path) as catalog:
            conversion, selection = self.seed(catalog)
            history = self.assert_rejected(catalog, 4, [conversion, selection])
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'), history[-1])
            self.assertEqual(catalog.publish_semantic_revision(4,[selection],'select'),
                             dict(revision=5,state='new'))
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(5,[conversion],'derive')
            self.assertEqual(catalog.query_semantic_revision('latest')['revision'], 5)

    def test_h02_child_option_conflict_both_orders(self):
        with CatalogV3(self.path) as catalog:
            conversion, selection = self.seed(catalog, ordinal=1)
            self.assert_rejected(catalog, 4, [conversion, selection])

    def test_h02_indivisible_metadata_correction_conflict(self):
        with CatalogV3(self.path) as catalog:
            conversion, correction = self.seed(catalog, ordinal=1, existing=True)
            self.assert_rejected(catalog, 4, [conversion, correction])

    def test_h02_conversion_noop_cannot_hide_changed_support(self):
        with CatalogV3(self.path) as catalog:
            conversion, selection = self.seed(catalog)
            self.assertEqual(catalog.publish_semantic_revision(4,[conversion],'mixed'),
                             dict(revision=5,state='new'))
            self.assertEqual(catalog.publish_semantic_revision(5,[conversion],'mixed'),
                             dict(revision=5,state='unchanged'))
            history = self.assert_rejected(catalog, 5, [conversion, selection])
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'), history[-1])

    def test_h02_independent_batch_and_exact_retries(self):
        with CatalogV3(self.path) as catalog:
            conversion, selection = self.seed(catalog, independent=True)
            before = catalog.query_semantic_revision(4)
            self.assertEqual(catalog.publish_semantic_revision(4,[selection,conversion],'mixed'),
                             dict(revision=5,state='new'))
            after = catalog.query_semantic_revision(5)
            self.assertEqual(after['claims'][0], before['claims'][0])
            self.assertEqual(after['claims'][1]['metric_text'], '0.75')
            self.assertEqual(after['claims'][1]['evidence'][:-1],before['claims'][0]['evidence'])
            self.assertEqual(catalog.publish_semantic_revision(5,[conversion,selection],'mixed'),
                             dict(revision=5,state='unchanged'))
            self.assertEqual(catalog.query_semantic_revision(4),before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'),after)

    def test_h02_same_location_unchanged_selection_and_current_anchor(self):
        with CatalogV3(self.path) as catalog:
            conversion, selection = self.seed(catalog)
            self.assertEqual(catalog.publish_semantic_revision(4,[selection],'mixed'),
                             dict(revision=5,state='new'))
            before = catalog.query_semantic_revision(5)
            current = dict(conversion, anchor=dict(revision=5, claim_no=1))
            self.assertEqual(catalog.publish_semantic_revision(5,[current,selection],'mixed'),
                             dict(revision=6,state='new'))
            after = catalog.query_semantic_revision(6)
            self.assertEqual(after['bindings'],before['bindings'])
            self.assertEqual(after['claims'][1]['metric_text'],'0.75')
            self.assertEqual(catalog.publish_semantic_revision(6,[selection,current],'mixed'),
                             dict(revision=6,state='unchanged'))
