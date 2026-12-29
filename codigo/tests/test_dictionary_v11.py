import sqlite3
from contextlib import closing
import tempfile
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3


RAW = b'property\tRoad\tSyntheticWidth\tSynthetic description\n'
PROVENANCE = {
    'version': 1, 'name': 'synthetic.tsv', 'source_kind': 'property_document',
    'format': 'tsv', 'dialect': 'synthetic-tsv-v1', 'encoding': 'utf-8',
    'edition': None, 'tool': None, 'tool_version': None, 'origin_date': None,
    'method': 'synthetic test fixture',
}


class DictionaryV11Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'catalog.sqlite3'

    def test_t01_import_minimal_source_and_query_latest(self):
        with CatalogV3(self.path) as catalog:
            result = catalog.import_source(RAW, PROVENANCE, expected_revision=0)
            self.assertEqual(result['revision'], 1)
            self.assertEqual(result['state'], 'new')
            snapshot = catalog.query_revision('latest')
            self.assertEqual(snapshot['revision'], 1)
            source, = snapshot['sources']
            self.assertEqual(source, {'source_id': result['source_id'],
                                      'raw_bytes': RAW, 'provenance': PROVENANCE})
            self.assertEqual(snapshot['members'], ({
                'source_id': result['source_id'], 'member_no': 1,
                'member_name': 'synthetic.tsv',
            },))
            occurrence, = snapshot['occurrences']
            self.assertEqual(occurrence, {
                'source_id': result['source_id'], 'member_no': 1, 'record_no': 1,
                'ordinal': 0, 'parent_ordinal': None, 'kind': 'property',
                'entity_literal': 'Road', 'literal': 'SyntheticWidth',
                'raw_text': 'property\tRoad\tSyntheticWidth\tSynthetic description',
            })
            definition, = snapshot['definitions']
            property_id = definition['property_id']
            self.assertIsInstance(property_id, str)
            self.assertTrue(property_id)
            self.assertEqual(definition, {
                'property_id': property_id, 'entity': 'Road',
                'native_literal': 'SyntheticWidth', 'discriminator_kind': 'none',
                'discriminator': '', 'lifecycle': 'active',
                'native_description': 'Synthetic description',
            })
            binding, = snapshot['bindings']
            self.assertEqual(binding, {
                'source_id': result['source_id'], 'member_no': 1, 'record_no': 1,
                'ordinal': 0, 'property_id': property_id, 'binding_state': 'linked',
                'reason': 'documentary identity',
            })
            self.assertEqual(set(snapshot), {
                'revision', 'sources', 'members', 'occurrences', 'definitions', 'bindings',
            })

    def test_t02_reopen_exact_revision_and_preserve_asset_history(self):
        from dataclasses import replace
        from ain.domain import Candidate

        with CatalogV3(self.path) as catalog:
            first = catalog.create(Candidate('Roads', 'SYNTHETIC first', 'fixture',
                                             references=('fixture:source',)))
            second = catalog.confirm(first.as_id, first.revision,
                                     replace(first.candidate, name='SYNTHETIC revised'))
            # Synthetic fixture only: no public publication writer exists here.
            with closing(sqlite3.connect(self.path)) as fixture:
                fixture.execute('PRAGMA foreign_keys=ON')
                fixture.execute('INSERT INTO publication_refs VALUES (1,1,?)',
                                ('fixture:publication',))
                fixture.commit()
            def asset_snapshot(current):
                return (current.divisions(), current.active(), current.get(first.as_id, 1),
                        current.get(first.as_id, 2), current.publication_references(first.as_id))
            before = asset_snapshot(catalog)
            self.assertEqual(before[-1], ((1, 'fixture:publication'),))
            catalog.import_source(RAW, PROVENANCE, expected_revision=0)
            snapshot = catalog.query_revision('latest')
            self.assertEqual(asset_snapshot(catalog), before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), snapshot)
            self.assertEqual(catalog.query_revision('latest'), snapshot)
            self.assertEqual(asset_snapshot(catalog), before)
            self.assertEqual(catalog.get(first.as_id), second)
            self.assertEqual(catalog.create(Candidate('Props', 'SYNTHETIC next', 'fixture')).as_id,
                             'AS-000002')
