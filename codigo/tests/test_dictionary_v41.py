"""V4-T01–T02: isolated synthetic PropertiesC public import contract."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import RAW, PROVENANCE


TEXT = dict(PROVENANCE, name='synthetic.txt', format='text', dialect='propertiesc-text-v1')


class DictionaryV41Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'catalog.sqlite3'

    def test_t01_explicit_dialect_exact_source_and_reopen(self):
        raw = '#ROAD PROPERTIES\r\nSyntheticWidth: Descripción: exacta\n'.encode()
        with CatalogV3(self.path) as catalog:
            result = catalog.import_source(raw, TEXT, 0)
            self.assertEqual(result['revision'], 1)
            self.assertEqual(result['state'], 'new')
            snapshot = catalog.query_revision(1)
            self.assertEqual(snapshot['sources'], (dict(source_id=result['source_id'],
                                                        raw_bytes=raw, provenance=TEXT),))
            self.assertEqual(snapshot['members'][0]['member_name'], TEXT['name'])
            self.assertEqual([(o['record_no'], o['ordinal'], o['kind'], o['entity_literal'], o['literal'],
                               o['raw_text']) for o in snapshot['occurrences']],
                             [(1, 0, 'heading', None, '#ROAD PROPERTIES', '#ROAD PROPERTIES'),
                              (2, 0, 'property', 'Road', 'SyntheticWidth', 'SyntheticWidth: Descripción: exacta')])
            definition, = snapshot['definitions']
            self.assertEqual(definition['native_description'], 'Descripción: exacta')
            self.assertEqual([b['binding_state'] for b in snapshot['bindings']], ['not_applicable', 'linked'])
            self.assertEqual(snapshot['bindings'][1]['property_id'], definition['property_id'])
            semantic = catalog.query_semantic_revision(1)
            self.assertEqual(semantic['sources'], snapshot['sources'])
            self.assertEqual(semantic['occurrences'], snapshot['occurrences'])
            self.assertIsNone(semantic['definitions'][0]['translation'])
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision('latest'), snapshot)
            self.assertEqual(catalog.query_semantic_revision(1), semantic)

    def test_t01_scopes_raw_options_order_and_flags(self):
        lines = [
            '', '#ROAD PROPERTIES', '  Test: a, b: c ', '#LANES',
            'Example: Texto.Tiene estas opciones: A1,B2, A1.', '#LANE PROPERTIES PROPS',
            'Thing: RGB 1, 2, 3', '#SEGMENT PROPERTIES', 'Thing: Shader a,b',
            '#NODE PROPERTIES', 'Thing: literal', '##Lane flags can be used to control when lane props are visible.',
            'Visible: flag text', '##Segment flags are used to determine when certain segments appear or how they appear.',
            'Visible: flag text', '##Node flags are used to determine when certain nodes or lane props appear.',
            'Visible: flag text', '',
        ]
        raw = ('\r\n'.join(lines) + '\r\n').encode()
        with CatalogV3(self.path) as catalog:
            catalog.import_source(raw, TEXT, 0)
            snapshot = catalog.query_revision(1)
            roots = [o for o in snapshot['occurrences'] if o['ordinal'] == 0]
            self.assertEqual([o['raw_text'] for o in roots], lines)
            self.assertEqual([o['record_no'] for o in roots], list(range(1, len(lines)+1)))
            self.assertEqual([(o['kind'],o['entity_literal'],o['literal']) for o in roots],
                             [('blank',None,None), ('heading',None,lines[1]),
                              ('property','Road','  Test'), ('heading',None,lines[3]),
                              ('property','Lane','Example'), ('heading',None,lines[5]),
                              ('property','LaneProp','Thing'), ('heading',None,lines[7]),
                              ('property','Segment','Thing'), ('heading',None,lines[9]),
                              ('property','Node','Thing'), ('heading',None,lines[11]),
                              ('flag_description','Lane','Visible'), ('heading',None,lines[13]),
                              ('flag_description','Segment','Visible'), ('heading',None,lines[15]),
                              ('flag_description','Node','Visible'), ('blank',None,None)])
            children = [o for o in snapshot['occurrences'] if o['ordinal']]
            self.assertEqual([(o['record_no'],o['ordinal'],o['parent_ordinal'],o['kind'],
                               o['entity_literal'],o['literal'],o['raw_text']) for o in children],
                             [(5,1,0,'option','Lane','A1',' A1'),
                              (5,2,0,'option','Lane','B2','B2'),
                              (5,3,0,'option','Lane','A1',' A1.')])
            self.assertEqual({d['native_description'] for d in snapshot['definitions']},
                             {'a, b: c ', 'Texto.Tiene estas opciones: A1,B2, A1.',
                              'RGB 1, 2, 3', 'Shader a,b', 'literal'})
            bindings = {(b['record_no'],b['ordinal']): b for b in snapshot['bindings']}
            parent = bindings[5,0]['property_id']
            self.assertIsNotNone(parent)
            for ordinal in (1,2,3):
                self.assertEqual((bindings[5,ordinal]['property_id'],bindings[5,ordinal]['binding_state']),
                                 (parent,'linked'))
            for o in roots:
                if o['kind'] != 'property':
                    self.assertEqual((bindings[o['record_no'],0]['property_id'],
                                      bindings[o['record_no'],0]['binding_state']), (None,'not_applicable'))

    def test_t02_reject_invalid_physical_records_without_mutation(self):
        prefix = b'#ROAD PROPERTIES\nGood: valid\n'
        invalid = [
            (b'', 'línea 1'), (b'#LANES\n\n', 'línea 2'),
            (b'Name: description', 'línea 1'), (prefix+b'#UNKNOWN', 'línea 3'),
            (prefix+b'No separator', 'línea 3'), (prefix+b': no name', 'línea 3'),
            (prefix+b' ', 'línea 3'), (b'\xef\xbb\xbf'+prefix, 'línea 1'),
            (prefix+b'Name: nul\x00', 'línea 3'), (prefix+b'Name: isolated\r', 'línea 3'),
            (prefix+b'Name: \xff', f'byte {len(prefix)+7}'),
            (prefix+b'Name: Tiene estas opciones: A,,B', 'línea 3'),
            (prefix+b'Name: Tiene estas opciones:  A', 'línea 3'),
            (prefix+b'Name: Tiene estas opciones: A.,B', 'línea 3'),
            (prefix+b'Name: Tiene estas opciones: A-B.', 'línea 3'),
            (prefix+b'Name: Tiene estas opciones: A Tiene estas opciones: B', 'línea 3'),
        ]
        with CatalogV3(self.path) as catalog:
            catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_semantic_revision(1)
            for raw, locator in invalid:
                with self.subTest(raw=raw):
                    with self.assertRaisesRegex(ValueError, locator):
                        catalog.import_source(raw, TEXT, 1)
                    self.assertEqual(catalog.query_semantic_revision('latest'), before)
            for provenance in (dict(TEXT, format='tsv'), dict(TEXT, dialect='synthetic-tsv-v1'),
                               dict(TEXT, encoding='utf-16'), dict(TEXT, source_kind='other_document')):
                with self.subTest(provenance=provenance):
                    with self.assertRaises(ValueError):
                        catalog.import_source(prefix, provenance, 1)
                    self.assertEqual(catalog.query_semantic_revision('latest'), before)
            self.assertEqual(catalog.import_source(prefix, TEXT, 1)['revision'], 2)

    def test_t02_identity_conflicts_and_mixed_dialects(self):
        raw = (b'#ROAD PROPERTIES\nSyntheticWidth: Synthetic description\n'
               b'SyntheticWidth: Synthetic description\n'
               b'Conflict: One.Tiene estas opciones: A,B.\nConflict: Other\n'
               b'#LANES\nSyntheticWidth: Synthetic description\n'
               b'##Lane flags can be used to control when lane props are visible.\n'
               b'Flag: Descriptive, flag.Tiene estas opciones: A,B.')
        with CatalogV3(self.path) as catalog:
            original = catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_revision(1)
            original_pid = before['definitions'][0]['property_id']
            result = catalog.import_source(raw, TEXT, 1)
            snap = catalog.query_revision(2)
            bindings = {(b['record_no'], b['ordinal']): b for b in snap['bindings']
                        if b['source_id'] == result['source_id']}
            self.assertEqual(bindings[2,0]['property_id'], original_pid)
            self.assertEqual(bindings[3,0]['property_id'], original_pid)
            self.assertNotEqual(bindings[7,0]['property_id'], original_pid)
            self.assertIsNotNone(bindings[7,0]['property_id'])
            for key in ((4,0),(4,1),(4,2),(5,0)):
                self.assertEqual((bindings[key]['binding_state'], bindings[key]['property_id']),
                                 ('ambiguous',None))
            self.assertEqual(bindings[9,0]['binding_state'],'not_applicable')
            self.assertNotIn((9,1),bindings)
            self.assertEqual(len(snap['definitions']),2)
            later = catalog.import_source(b'#ROAD PROPERTIES\nSyntheticWidth: Different. Tiene estas opciones: X.',
                                          dict(TEXT,name='other.txt'), 2)
            after = catalog.query_revision(3)
            self.assertEqual(after['definitions'],snap['definitions'])
            self.assertEqual([(b['binding_state'], b['property_id']) for b in after['bindings']
                              if b['source_id']==later['source_id']], [('not_applicable',None),
                                                                      ('ambiguous',None),('ambiguous',None)])
            self.assertEqual(catalog.query_revision(1),before)
            self.assertEqual(catalog.query_revision(2),snap)
            self.assertEqual(catalog.import_source(raw,TEXT,3),
                             dict(revision=3,source_id=result['source_id'],state='unchanged'))
            self.assertEqual(catalog.import_source(RAW,PROVENANCE,3),
                             dict(revision=3,source_id=original['source_id'],state='unchanged'))
            with self.assertRaises(ValueError):
                catalog.import_source(raw,TEXT,2)
            self.assertEqual(catalog.query_revision('latest'),after)
            alternative = catalog.import_source(raw,dict(TEXT,method='independent fixture'),3)
            self.assertNotEqual(alternative['source_id'],result['source_id'])
            self.assertEqual(alternative['revision'],4)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(1),before)
            self.assertEqual(catalog.query_revision(3),after)
            self.assertEqual(catalog.query_revision('latest')['revision'],4)

    def test_t02_v3_metadata_uses_literal_property_description(self):
        raw = b'#ROAD PROPERTIES\nTest: Literal: description. Tiene estas opciones: A,B.'
        with CatalogV3(self.path) as catalog:
            source = catalog.import_source(raw,TEXT,0)['source_id']
            before = catalog.query_semantic_revision(1)
            pid = before['definitions'][0]['property_id']
            evidence = [dict(source_id=source,member_no=1,record_no=2,ordinal=0,
                             purpose='original',note='Synthetic original')]
            action = dict(action='correct_metadata',property_id=pid,
                          changes=dict(native_description='Literal: description. Tiene estas opciones: A,B.',
                                       translation='Explicit translation'),evidence=evidence)
            self.assertEqual(catalog.publish_semantic_revision(1,[action],'Explicit synthetic revision'),
                             dict(revision=2,state='new'))
            self.assertEqual(catalog.query_semantic_revision(2)['definitions'][0]['translation'],
                             'Explicit translation')
            self.assertEqual(catalog.query_semantic_revision(1),before)

    def test_t02_v3_selected_root_and_reconciliation_preserve_children(self):
        def loc(source, record):
            return dict(source_id=source,member_no=1,record_no=record,ordinal=0)
        def ev(source, record, purpose):
            return dict(loc(source, record),purpose=purpose,note='Synthetic evidence')
        with CatalogV3(self.path) as catalog:
            prior = catalog.import_source(RAW,PROVENANCE,0)['source_id']
            pid = catalog.query_revision(1)['definitions'][0]['property_id']
            raw = (b'#ROAD PROPERTIES\nSyntheticWidth: Corrected.Tiene estas opciones: A,B.\n'
                   b'New: First.Tiene estas opciones: X,Y.\nNew: Second\n')
            source = catalog.import_source(raw,TEXT,1)['source_id']
            before = catalog.query_semantic_revision(2)
            correction = dict(action='correct_metadata',property_id=pid,
                              changes=dict(native_description='Corrected.Tiene estas opciones: A,B.'),
                              evidence=[ev(prior,1,'original'),ev(source,2,'support'),ev(source,1,'support')],
                              selected_root=loc(source,2))
            self.assertEqual(catalog.publish_semantic_revision(2,[correction],'Synthetic correction'),
                             dict(revision=3,state='new'))
            reconcile = dict(action='reconcile_binding',property_id=None,selected_root=loc(source,3),
                             evidence=[ev(source,3,'support'),ev(source,4,'support')])
            self.assertEqual(catalog.publish_semantic_revision(3,[reconcile],'Synthetic reconciliation'),
                             dict(revision=4,state='new'))
            after = catalog.query_semantic_revision(4)
            defs = {d['native_literal']: d for d in after['definitions']}
            self.assertEqual(defs['New']['native_description'],'First.Tiene estas opciones: X,Y.')
            self.assertEqual(defs['SyntheticWidth']['property_id'],pid)
            bindings = {(b['record_no'],b['ordinal']): b for b in after['bindings'] if b['source_id']==source}
            for record, target in ((2,pid),(3,defs['New']['property_id'])):
                for ordinal in (0,1,2):
                    self.assertEqual((bindings[record,ordinal]['binding_state'],bindings[record,ordinal]['property_id']),
                                     ('linked',target))
            self.assertEqual(bindings[4,0]['binding_state'],'ambiguous')
            self.assertEqual(catalog.query_semantic_revision(2),before)
            self.assertEqual(after['occurrences'],before['occurrences'])

    def test_t02_inconsistent_persisted_format_cannot_reinterpret_evidence(self):
        raw = b'#ROAD PROPERTIES\nTest: first\tsecond\tthird\tFAKE'
        with CatalogV3(self.path) as catalog:
            source = catalog.import_source(raw,TEXT,0)['source_id']
            before = catalog.query_semantic_revision(1)
            pid = before['definitions'][0]['property_id']
            # Deliberately corrupt only redundant format metadata in an isolated fixture.
            with catalog.transaction():
                catalog.db.execute("UPDATE dict_source SET format='tsv' WHERE source_id=?", (source,))
            evidence = [dict(source_id=source,member_no=1,record_no=2,ordinal=0,
                             purpose='original',note='Synthetic original')]
            action = dict(action='correct_metadata',property_id=pid,
                          changes=dict(native_description='FAKE'),evidence=evidence)
            with self.assertRaisesRegex(ValueError,'Formato'):
                catalog.publish_semantic_revision(1,[action],'Synthetic malformed source')
            with self.assertRaisesRegex(ValueError,'Formato'):
                catalog.query_semantic_revision(1)
            with catalog.transaction():
                catalog.db.execute("UPDATE dict_source SET format='text' WHERE source_id=?", (source,))
            self.assertEqual(catalog.query_semantic_revision('latest'),before)
