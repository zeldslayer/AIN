import tempfile
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import RAW, PROVENANCE


class DictionaryV12Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'catalog.sqlite3'

    def test_t03_reimport_same_source_canonical_provenance(self):
        with CatalogV3(self.path) as catalog:
            first = catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_revision(1)
            reordered = dict(reversed(tuple(PROVENANCE.items())))
            repeated = catalog.import_source(RAW, reordered, 1)
            self.assertEqual(repeated, {'revision': 1, 'source_id': first['source_id'],
                                        'state': 'unchanged'})
            self.assertEqual(catalog.query_revision('latest'), before)
            self.assertEqual(catalog.query_revision(1), before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision('latest'), before)

    def test_t04_distinct_provenance_new_revision_same_property(self):
        with CatalogV3(self.path) as catalog:
            first = catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_revision(1)
            alternate = dict(PROVENANCE, name='alternate.tsv')
            second = catalog.import_source(RAW, alternate, 1)
            self.assertEqual(second['revision'], 2)
            self.assertEqual(second['state'], 'new')
            self.assertNotEqual(second['source_id'], first['source_id'])
            after = catalog.query_revision('latest')
            self.assertEqual(after['revision'], 2)
            self.assertEqual(after['definitions'], before['definitions'])
            self.assertEqual({s['source_id']: (s['raw_bytes'], s['provenance'])
                              for s in after['sources']},
                             {first['source_id']: (RAW, PROVENANCE),
                              second['source_id']: (RAW, alternate)})
            expected_member = dict(before['members'][0], source_id=second['source_id'],
                                   member_name='alternate.tsv')
            expected_occurrence = dict(before['occurrences'][0], source_id=second['source_id'])
            self.assertEqual({m['source_id']: m for m in after['members']},
                             {first['source_id']: before['members'][0],
                              second['source_id']: expected_member})
            self.assertEqual(len(after['members']), 2)
            self.assertEqual({o['source_id']: o for o in after['occurrences']},
                             {first['source_id']: before['occurrences'][0],
                              second['source_id']: expected_occurrence})
            self.assertEqual(len(after['occurrences']), 2)
            self.assertEqual({b['source_id']: (b['property_id'], b['binding_state'])
                              for b in after['bindings']},
                             {sid: (before['definitions'][0]['property_id'], 'linked')
                              for sid in (first['source_id'], second['source_id'])})
            self.assertEqual(catalog.query_revision(1), before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual(catalog.query_revision(2), after)

    def test_t05_seven_physical_records_exact_occurrences_and_bytes(self):
        import hashlib
        import sqlite3
        from contextlib import closing

        lines = (
            'heading\tSYNTHETIC',
            'property\tLane\tSample\tdesc\tDup\tDup',
            'property\tLaneProp\tSample\tdesc',
            'flag_description\tLane\tSyntheticFlags\tdesc\tFlag0',
            '',
            'property\tRoad\tConflict\tA',
            'property\tRoad\tConflict\tB',
        )
        # Literal source oracle: locations, hierarchy, kinds and tokens.
        expected = (
            (1, 0, None, 'heading', None, 'SYNTHETIC', lines[0]),
            (2, 0, None, 'property', 'Lane', 'Sample', lines[1]),
            (2, 1, 0, 'option', 'Lane', 'Dup', 'Dup'),
            (2, 2, 0, 'option', 'Lane', 'Dup', 'Dup'),
            (3, 0, None, 'property', 'LaneProp', 'Sample', lines[2]),
            (4, 0, None, 'flag_description', 'Lane', 'SyntheticFlags', lines[3]),
            (4, 1, 0, 'option', 'Lane', 'Flag0', 'Flag0'),
            (5, 0, None, 'blank', None, None, ''),
            (6, 0, None, 'property', 'Road', 'Conflict', lines[5]),
            (7, 0, None, 'property', 'Road', 'Conflict', lines[6]),
        )
        for number, (separator, terminal) in enumerate(
                (('\n', True), ('\r\n', False), ('\n', False), ('\r\n', True))):
            with self.subTest(separator=repr(separator), terminal=terminal):
                raw = (separator.join(lines) + (separator if terminal else '')).encode('utf-8')
                provenance = dict(PROVENANCE, name='seven.tsv')
                path = self.path.with_name(f'seven-{number}.sqlite3')
                with CatalogV3(path) as catalog:
                    result = catalog.import_source(raw, provenance, 0)
                    sid = result['source_id']
                    snapshot = catalog.query_revision(1)
                    self.assertEqual(snapshot['sources'], (
                        dict(source_id=sid, raw_bytes=raw, provenance=provenance),))
                    self.assertEqual(snapshot['members'], (
                        dict(source_id=sid, member_no=1, member_name='seven.tsv'),))
                    self.assertEqual(len(snapshot['occurrences']), 10)
                    self.assertEqual(tuple(tuple(o[k] for k in (
                        'record_no', 'ordinal', 'parent_ordinal', 'kind',
                        'entity_literal', 'literal', 'raw_text'))
                        for o in snapshot['occurrences']), expected)
                    self.assertTrue(all(o['source_id'] == sid and o['member_no'] == 1
                                        for o in snapshot['occurrences']))
                    ids = {(d['entity'], d['native_literal']): d['property_id']
                           for d in snapshot['definitions']}
                    self.assertEqual(len(snapshot['definitions']), 2)
                    self.assertEqual(set(ids), {('Lane', 'Sample'), ('LaneProp', 'Sample')})
                    self.assertNotEqual(ids['Lane', 'Sample'], ids['LaneProp', 'Sample'])
                    self.assertEqual({d['native_description'] for d in snapshot['definitions']}, {'desc'})
                    lane, prop = ids['Lane', 'Sample'], ids['LaneProp', 'Sample']
                    self.assertEqual(tuple((b['record_no'], b['ordinal'], b['binding_state'],
                                            b['property_id']) for b in snapshot['bindings']),
                                     ((1, 0, 'not_applicable', None), (2, 0, 'linked', lane),
                                      (2, 1, 'linked', lane), (2, 2, 'linked', lane),
                                      (3, 0, 'linked', prop), (4, 0, 'not_applicable', None),
                                      (4, 1, 'not_applicable', None), (5, 0, 'not_applicable', None),
                                      (6, 0, 'ambiguous', None), (7, 0, 'ambiguous', None)))
                    self.assertTrue(all(b['reason'] and b['source_id'] == sid and b['member_no'] == 1
                                        for b in snapshot['bindings']))
                with CatalogV3(path) as catalog:
                    self.assertEqual(catalog.query_revision('latest'), snapshot)
                # Corrupt only a synthetic fixture, then observe the public query.
                # Restore the known hash of the original input between two probes.
                digest = hashlib.sha256(raw).hexdigest()
                for table, column, message in (
                        ('dict_member', 'member_sha256', 'Miembro no íntegro'),
                        ('dict_source', 'content_sha256', 'Fuente no íntegra')):
                    with closing(sqlite3.connect(path)) as fixture:
                        fixture.execute(f'UPDATE {table} SET {column}=?', ('0' * 64,))
                        fixture.commit()
                    with CatalogV3(path) as catalog:
                        with self.assertRaisesRegex(ValueError, message):
                            catalog.query_revision(1)
                    with closing(sqlite3.connect(path)) as fixture:
                        fixture.execute(f'UPDATE {table} SET {column}=?', (digest,))
                        fixture.commit()
                with CatalogV3(path) as catalog:
                    self.assertEqual(catalog.query_revision(1), snapshot)
