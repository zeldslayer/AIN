import tempfile
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE


class DictionaryV13Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'catalog.sqlite3'

    def test_t06_exact_entity_case_unicode_and_duplicate_options(self):
        raw = ('property\tLane\tSample\tdesc\tDup\tDup\n'
               'property\tLaneProp\tSample\tdesc\n'
               'property\tLane\tsample\tdesc\n'
               'property\tLane\tCafé\tdesc\n'
               'property\tLane\tCafe\u0301\tdesc\n'
               'property\tLane\tSample\tdesc').encode('utf-8')
        with CatalogV3(self.path) as catalog:
            first = catalog.import_source(raw, PROVENANCE, 0)
            snapshot = catalog.query_revision(1)
            ids = {(d['entity'], d['native_literal']): d['property_id']
                   for d in snapshot['definitions']}
            self.assertEqual(set(ids), {('Lane', 'Sample'), ('LaneProp', 'Sample'),
                                       ('Lane', 'sample'), ('Lane', 'Café'), ('Lane', 'Cafe\u0301')})
            self.assertEqual(len(set(ids.values())), 5)
            self.assertEqual(len(snapshot['definitions']), 5)
            self.assertTrue(all(d['native_description'] == 'desc'
                                and d['discriminator_kind'] == 'none' and d['discriminator'] == ''
                                for d in snapshot['definitions']))
            lane = ids['Lane', 'Sample']
            self.assertEqual(tuple((b['record_no'], b['ordinal'], b['property_id'], b['binding_state'])
                                   for b in snapshot['bindings']),
                             ((1, 0, lane, 'linked'), (1, 1, lane, 'linked'), (1, 2, lane, 'linked'),
                              (2, 0, ids['LaneProp', 'Sample'], 'linked'),
                              (3, 0, ids['Lane', 'sample'], 'linked'),
                              (4, 0, ids['Lane', 'Café'], 'linked'),
                              (5, 0, ids['Lane', 'Cafe\u0301'], 'linked'),
                              (6, 0, lane, 'linked')))
            self.assertEqual(tuple((o['record_no'], o['ordinal'], o['parent_ordinal'], o['literal'],
                                    o['raw_text']) for o in snapshot['occurrences'] if o['kind'] == 'option'),
                             ((1, 1, 0, 'Dup', 'Dup'), (1, 2, 0, 'Dup', 'Dup')))
            self.assertEqual(len(snapshot['occurrences']), 8)
            self.assertTrue(all(b['source_id'] == first['source_id'] and b['reason']
                                for b in snapshot['bindings']))
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), snapshot)

    def test_t07_flag_and_conflicts_preserve_prior_definition(self):
        initial = (b'property\tRoad\tStable\tOriginal\n'
                   b'property\tRoad\tConflict\tA\tChoice\n'
                   b'property\tRoad\tConflict\tB\n'
                   b'flag_description\tRoad\tStable\tFlags\tBit')
        successor = (b'property\tRoad\tStable\tDifferent\tOption\n'
                     b'property\tRoad\tConflict\tA\n'
                     b'flag_description\tRoad\tStable\tFlags\tBit')
        with CatalogV3(self.path) as catalog:
            first = catalog.import_source(initial, PROVENANCE, 0)
            before = catalog.query_revision(1)
            self.assertEqual(len(before['definitions']), 1)
            definition = before['definitions'][0]
            self.assertEqual((definition['entity'], definition['native_literal'],
                              definition['native_description']), ('Road', 'Stable', 'Original'))
            known_id = definition['property_id']
            states = ((1, 0, known_id, 'linked'), (2, 0, None, 'ambiguous'),
                      (2, 1, None, 'ambiguous'), (3, 0, None, 'ambiguous'),
                      (4, 0, None, 'not_applicable'), (4, 1, None, 'not_applicable'))
            def dispositions(bindings):
                self.assertTrue(all(b['reason'] for b in bindings))
                return tuple((b['record_no'], b['ordinal'], b['property_id'], b['binding_state'])
                             for b in bindings)
            self.assertEqual(dispositions(before['bindings']), states)
            second = catalog.import_source(successor, dict(PROVENANCE, name='conflict.tsv'), 1)
            self.assertEqual(second['revision'], 2)
            after = catalog.query_revision(2)
            self.assertEqual(after['definitions'], before['definitions'])
            self.assertEqual({s['source_id']: s['raw_bytes'] for s in after['sources']},
                             {first['source_id']: initial, second['source_id']: successor})
            old_bindings = tuple(b for b in after['bindings'] if b['source_id'] == first['source_id'])
            self.assertEqual(old_bindings, before['bindings'])
            new_bindings = tuple(b for b in after['bindings'] if b['source_id'] == second['source_id'])
            self.assertEqual(dispositions(new_bindings),
                             ((1, 0, None, 'ambiguous'), (1, 1, None, 'ambiguous'),
                              (2, 0, None, 'ambiguous'), (3, 0, None, 'not_applicable'),
                              (3, 1, None, 'not_applicable')))
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual(catalog.query_revision('latest'), after)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual(catalog.query_revision(2), after)

    def test_t08_explicit_missing_empty_and_exact_revision_snapshots(self):
        initial = b'property\tLane\tOne\tFirst'
        successor = b'property\tRoad\tTwo\tSecond'
        with CatalogV3(self.path) as catalog:
            with self.assertRaisesRegex(KeyError, 'Diccionario vacío'):
                catalog.query_revision('latest')
            with self.assertRaisesRegex(KeyError, 'Revisión de diccionario inexistente'):
                catalog.query_revision(1)
            with self.assertRaises(ValueError):
                catalog.query_revision(0)
            first = catalog.import_source(initial, PROVENANCE, 0)
            before = catalog.query_revision(1)
            self.assertEqual(before['revision'], 1)
            self.assertEqual(catalog.query_revision('latest'), before)
            second = catalog.import_source(successor, dict(PROVENANCE, name='second.tsv'), 1)
            after = catalog.query_revision(2)
            self.assertEqual(after['revision'], 2)
            self.assertEqual(catalog.query_revision('latest'), after)
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual({s['source_id']: s['raw_bytes'] for s in before['sources']},
                             {first['source_id']: initial})
            self.assertEqual({s['source_id']: s['raw_bytes'] for s in after['sources']},
                             {first['source_id']: initial, second['source_id']: successor})
            expected_sources = (
                (first['source_id'], initial, PROVENANCE, 'Lane', 'One', 'First'),
                (second['source_id'], successor, dict(PROVENANCE, name='second.tsv'), 'Road', 'Two', 'Second'))
            ids = {(d['entity'], d['native_literal']): d['property_id'] for d in after['definitions']}
            self.assertEqual(set(ids), {('Lane', 'One'), ('Road', 'Two')})
            self.assertEqual(len(set(ids.values())), 2)
            for snapshot, expected in ((before, expected_sources[:1]), (after, expected_sources)):
                self.assertEqual(set(snapshot),
                                 {'revision', 'sources', 'members', 'occurrences', 'definitions', 'bindings'})
                self.assertCountEqual(snapshot['sources'], [
                    dict(source_id=sid, raw_bytes=raw, provenance=prov)
                    for sid, raw, prov, _, _, _ in expected])
                self.assertCountEqual(snapshot['members'], [
                    dict(source_id=sid, member_no=1, member_name=prov['name'])
                    for sid, _, prov, _, _, _ in expected])
                self.assertCountEqual(snapshot['occurrences'], [
                    dict(source_id=sid, member_no=1, record_no=1, ordinal=0,
                         parent_ordinal=None, kind='property', entity_literal=entity,
                         literal=literal, raw_text=raw.decode('utf-8'))
                    for sid, raw, _, entity, literal, _ in expected])
                self.assertCountEqual(snapshot['definitions'], [
                    dict(property_id=ids[entity, literal], entity=entity, native_literal=literal,
                         discriminator_kind='none', discriminator='', lifecycle='active',
                         native_description=description)
                    for _, _, _, entity, literal, description in expected])
                self.assertCountEqual(snapshot['bindings'], [
                    dict(source_id=sid, member_no=1, record_no=1, ordinal=0,
                         property_id=ids[entity, literal], binding_state='linked',
                         reason='documentary identity')
                    for sid, _, _, entity, literal, _ in expected])
            with self.assertRaisesRegex(KeyError, 'Revisión de diccionario inexistente'):
                catalog.query_revision(3)
            self.assertEqual(catalog.query_revision('latest'), after)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual(catalog.query_revision(2), after)
            self.assertEqual(catalog.query_revision('latest'), after)
