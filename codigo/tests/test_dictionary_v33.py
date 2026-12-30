"""V3-T06–T07 at the ratified public CatalogV3 seams."""
import tempfile
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE
from test_dictionary_v31 import evidence, locator, synthetic_claim
from test_dictionary_v32 import CONTEXT


def reconcile(source, pid=None, record=1, support=3):
    return dict(action='reconcile_binding', property_id=pid,
                selected_root=locator(source, record),
                evidence=[evidence(source,'support',record),
                          evidence(source,'support',support)])


class DictionaryV33Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def seed_conflict(self, catalog):
        raw = ('property\tRoad\tCafé\tSelected\tx\tx\n'
               'property\tRoad\tCafé\tOther\ty\n'
               'heading\tExplicit synthetic selection\n'
               'property\tLane\tCafé\tHomonym\n'
               'property\tRoad\tCafe\u0301\tDistinct Unicode\n').encode()
        return catalog.import_source(raw, PROVENANCE, 0)['source_id'], raw

    def test_t06_new_pid_only_selected_root_and_options(self):
        with CatalogV3(self.path) as catalog:
            source, raw = self.seed_conflict(catalog)
            before = catalog.query_semantic_revision(1)
            action = reconcile(source)
            self.assertEqual(catalog.publish_semantic_revision(1,[action],'select'),dict(revision=2,state='new'))
            after = catalog.query_semantic_revision(2)
            definition, = [d for d in after['definitions'] if d['entity']=='Road' and d['native_literal']=='Café']
            pid = definition['property_id']
            self.assertEqual((definition['native_description'],definition['discriminator_kind']),('Selected','none'))
            self.assertEqual(len(after['definitions']),3)
            untouched = [d for d in after['definitions'] if d['property_id'] != pid]
            self.assertEqual(untouched,list(before['definitions']))
            self.assertEqual({(d['entity'],d['native_literal'],d['native_description']) for d in untouched},
                             {('Lane','Café','Homonym'),('Road','Cafe\u0301','Distinct Unicode')})
            rows = [b for b in after['bindings'] if b['record_no'] <= 2]
            self.assertEqual([(b['record_no'],b['ordinal'],b['binding_state'],b['property_id']) for b in rows],
                             [(1,0,'linked',pid),(1,1,'linked',pid),(1,2,'linked',pid),
                              (2,0,'ambiguous',None),(2,1,'ambiguous',None)])
            for row in rows[:3]:
                self.assertEqual(row['trace']['reason'],'select')
                self.assertEqual(row['trace']['evidence'],action['evidence'])
                self.assertEqual(row['trace']['selected_root'],action['selected_root'])
            self.assertEqual(after['sources'][0]['raw_bytes'],raw)
            self.assertEqual(after['occurrences'],before['occurrences'])
            self.assertEqual(catalog.query_semantic_revision(1),before)
            self.assertEqual(catalog.publish_semantic_revision(2,[action],'select'),dict(revision=2,state='unchanged'))
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'),after)
            self.assertEqual(catalog.query_semantic_revision(1),before)

    def test_t07_existing_pid_compatible_root_claims_and_later_import(self):
        with CatalogV3(self.path) as catalog:
            original = catalog.import_source(b'property\tRoad\tWidth\tExact\n',PROVENANCE,0)['source_id']
            pid = catalog.query_revision(1)['definitions'][0]['property_id']
            conflict = catalog.import_source(
                b'property\tRoad\tWidth\tExact\tx\nproperty\tRoad\tWidth\tOther\nheading\tSupport\n',
                dict(PROVENANCE,name='conflict.tsv'),1)['source_id']
            claim = synthetic_claim(pid,original,CONTEXT)
            catalog.register_claims(2,[claim,dict(claim,value_text='Different')])
            before = catalog.query_semantic_revision(3)
            action = reconcile(conflict,pid)
            self.assertEqual(catalog.publish_semantic_revision(3,[action],'explicit'),dict(revision=4,state='new'))
            after = catalog.query_semantic_revision(4)
            self.assertEqual(after['claims'],before['claims'])
            self.assertEqual(after['definitions'][0]['property_id'],pid)
            self.assertEqual(after['definitions'][0]['native_description'],'Exact')
            trace = dict(version=1,action='reconcile_binding',reason='explicit',note=None,
                         evidence=action['evidence'],selected_root=action['selected_root'],property_id=pid)
            self.assertEqual(after['definitions'][0]['trace'],trace)
            rows = [b for b in after['bindings'] if b['source_id']==conflict]
            self.assertEqual([(b['record_no'],b['ordinal'],b['binding_state'],b['property_id']) for b in rows],
                             [(1,0,'linked',pid),(1,1,'linked',pid),(2,0,'ambiguous',None),
                              (3,0,'not_applicable',None)])
            self.assertEqual([b['trace'] for b in rows],[trace,trace,None,None])
            self.assertEqual(after['occurrences'],before['occurrences'])
            self.assertEqual(after['sources'],before['sources'])
            self.assertEqual([b for b in after['bindings'] if b['source_id']==original],
                             [b for b in before['bindings'] if b['source_id']==original])
            self.assertEqual(catalog.query_semantic_revision(3),before)
            new = catalog.import_source(b'property\tRoad\tWidth\tExact\tnew\n',
                                        dict(PROVENANCE,name='later.tsv'),4)['source_id']
            latest = catalog.query_semantic_revision(5)
            self.assertEqual([b['binding_state'] for b in latest['bindings'] if b['source_id']==new],
                             ['ambiguous','ambiguous'])
            self.assertEqual([b for b in latest['bindings'] if b['source_id']!=new],list(after['bindings']))
            self.assertEqual(latest['claims'],before['claims'])
            self.assertEqual(catalog.publish_semantic_revision(5,[action],'explicit'),dict(revision=5,state='unchanged'))
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'),latest)
            self.assertEqual(catalog.query_semantic_revision(4),after)

    def test_t06_reject_incomplete_evidence_nonproperty_and_duplicate_key(self):
        with CatalogV3(self.path) as catalog:
            source,_ = self.seed_conflict(catalog)
            before = catalog.query_semantic_revision(1)
            action = reconcile(source)
            for batch in ([dict(action,evidence=action['evidence'][:1])],
                          [dict(action,evidence=[action['evidence'][0]]*2)],
                          [dict(action,evidence=[action['evidence'][0],evidence(source,'support',99)])],
                          [dict(action,evidence=[evidence(source),action['evidence'][1]])],
                          [dict(action,evidence=[action['evidence'][0],dict(action['evidence'][1],note=' ')])],
                          [dict(action,selected_root=locator(source,1,1))],
                          [dict(action,selected_root=locator(source,3))],
                          [action,reconcile(source,record=2)]):
                with self.subTest(batch=batch):
                    with self.assertRaises(ValueError):
                        catalog.publish_semantic_revision(1,batch,'invalid')
                    self.assertEqual(catalog.query_semantic_revision('latest'),before)
            self.assertEqual(catalog.publish_semantic_revision(1,[action],'select'),dict(revision=2,state='new'))
            after = catalog.query_semantic_revision(2)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(2,[action],'different reason')
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(1,[action],'select')
            self.assertEqual(catalog.query_semantic_revision('latest'),after)

    def test_t07_incompatible_pid_requires_indivisible_metadata_correction(self):
        with CatalogV3(self.path) as catalog:
            original = catalog.import_source(b'property\tRoad\tWidth\tOld\nproperty\tLane\tWidth\tNew\n',
                                             PROVENANCE,0)['source_id']
            pids = {d['entity']:d['property_id'] for d in catalog.query_revision(1)['definitions']}
            pid = pids['Road']
            conflict = catalog.import_source(
                b'property\tRoad\tWidth\tNew\tx\nproperty\tRoad\tWidth\tOther\nheading\tSupport\n',
                dict(PROVENANCE,name='conflict.tsv'),1)['source_id']
            before = catalog.query_semantic_revision(2)
            action = reconcile(conflict,pid)
            for invalid in (action,reconcile(conflict),reconcile(conflict,pids['Lane']),
                            reconcile(original,pid,record=1,support=2)):
                with self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(2,[invalid],'invalid')
                self.assertEqual(catalog.query_semantic_revision('latest'),before)
            correction = dict(action='correct_metadata',property_id=pid,selected_root=locator(conflict),
                              changes={'native_description':'New'},
                              evidence=[evidence(original),*action['evidence']])
            self.assertEqual(catalog.publish_semantic_revision(2,[correction],'correct'),dict(revision=3,state='new'))
            after = catalog.query_semantic_revision(3)
            self.assertEqual(catalog.query_semantic_revision(3,property_id=pid)['definitions'][0]['native_description'],'New')
            self.assertEqual([b['trace']['reason'] for b in after['bindings']
                              if b['source_id']==conflict and b['record_no']==1],['correct','correct'])
            self.assertEqual(catalog.query_semantic_revision(2),before)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(3,[action],'overwrite linked')
            self.assertEqual(catalog.query_semantic_revision('latest'),after)
