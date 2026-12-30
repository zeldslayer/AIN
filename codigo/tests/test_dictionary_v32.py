"""V3-T03–T05 through the ratified CatalogV3 public seams."""
import tempfile
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE
from test_dictionary_v31 import evidence, synthetic_claim

CONTEXT = {axis: dict(state='known', literal=value) for axis, value in
           (('ai','SyntheticAI'),('family','Roads'),('elevation','Ground'))}


class DictionaryV32Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def seed(self, catalog):
        raw = b'property\tRoad\tAlpha\tAlpha text\ta\nproperty\tRoad\tBeta\tBeta text\nproperty\tRoad\tGamma\tGamma text\n'
        source = catalog.import_source(raw, PROVENANCE, 0)['source_id']
        pids = {d['native_literal']: d['property_id'] for d in catalog.query_revision(1)['definitions']}
        return source, pids

    def test_t03_withdraw_preserves_history_and_claims(self):
        with CatalogV3(self.path) as catalog:
            source, pids = self.seed(catalog)
            pid = pids['Alpha']
            claim = synthetic_claim(pid, source, CONTEXT)
            self.assertEqual(catalog.register_claims(1, [claim]), 2)
            before = catalog.query_semantic_revision(2)
            v2_before = catalog.query_claims(2,pid,CONTEXT)
            action = dict(action='withdraw', property_id=pid, evidence=[evidence(source)], note='archived')
            self.assertEqual(catalog.publish_semantic_revision(2,[action],'retire'), dict(revision=3,state='new'))
            after = catalog.query_semantic_revision(3,property_id=pid)
            row, = after['definitions']
            self.assertEqual((row['lifecycle'],row['superseded_by_property_id'],row['replacement_path']),
                             ('withdrawn',None,()))
            self.assertEqual(row['trace'],dict(version=1,action='withdraw',reason='retire',
                                               note='archived',evidence=action['evidence'],superseded_by_property_id=None))
            self.assertEqual(after['claims'], before['claims'])
            self.assertEqual(catalog.query_semantic_revision(2),before)
            for field in ('sources','members','occurrences','bindings','claims'):
                self.assertEqual(catalog.query_semantic_revision(3)[field],before[field])
            self.assertEqual(catalog.query_claims(2,pid,CONTEXT),v2_before)
            with self.assertRaises(KeyError):
                catalog.query_claims(3,pid,CONTEXT)
            with self.assertRaises(KeyError):
                catalog.register_claims(3,[claim])
            self.assertEqual(catalog.publish_semantic_revision(3,[action],'retire'),dict(revision=3,state='unchanged'))
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest',property_id=pid),after)
            self.assertEqual(catalog.query_semantic_revision(2),before)

    def test_t05_import_after_retirement_never_rebinds(self):
        with CatalogV3(self.path) as catalog:
            source,pids = self.seed(catalog)
            pid = pids['Alpha']
            action = dict(action='withdraw',property_id=pid,evidence=[evidence(source)])
            catalog.publish_semantic_revision(1,[action],'retire')
            before = catalog.query_semantic_revision(2)
            raw = b'property\tRoad\tAlpha\tAlpha text\tnew\nproperty\tRoad\tBeta\tBeta text\n'
            new = catalog.import_source(raw,dict(PROVENANCE,name='later.tsv'),2)['source_id']
            latest = catalog.query_semantic_revision(3)
            self.assertEqual(latest['definitions'],before['definitions'])
            rows = [b for b in latest['bindings'] if b['source_id']==new]
            self.assertEqual([(b['binding_state'],b['property_id']) for b in rows],
                             [('ambiguous',None),('ambiguous',None),('linked',pids['Beta'])])
            self.assertTrue(all('withdrawn' in b['reason'] for b in rows[:2]))
            self.assertEqual(catalog.query_semantic_revision(2),before)
            self.assertEqual(next(s['raw_bytes'] for s in latest['sources'] if s['source_id']==new),raw)

    def test_t04_substitution_no_transfer_and_explicit_path(self):
        with CatalogV3(self.path) as catalog:
            source,pids = self.seed(catalog)
            a,b,c = (pids[k] for k in ('Alpha','Beta','Gamma'))
            claim = synthetic_claim(a,source,CONTEXT)
            catalog.register_claims(1,[claim])
            before = catalog.query_semantic_revision(2)
            action = dict(action='substitute',property_id=a,superseded_by_property_id=b,
                          evidence=[evidence(source),evidence(source,record=2)])
            self.assertEqual(catalog.publish_semantic_revision(2,[action],'replace'),dict(revision=3,state='new'))
            first = catalog.query_semantic_revision(3,property_id=a)
            self.assertEqual(first['definitions'][0]['replacement_path'],(b,))
            self.assertEqual(first['definitions'][0]['superseded_by_property_id'],b)
            self.assertEqual(first['definitions'][0]['trace'],
                             dict(version=1,action='substitute',reason='replace',note=None,
                                  evidence=action['evidence'],superseded_by_property_id=b))
            self.assertEqual(first['claims'],before['claims'])
            self.assertEqual(catalog.query_semantic_revision(3,property_id=b)['claims'],())
            self.assertEqual(catalog.publish_semantic_revision(3,[action],'replace'),
                             dict(revision=3,state='unchanged'))
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(3,[dict(action,evidence=list(reversed(action['evidence'])))],'replace')
            next_action = dict(action='substitute',property_id=b,superseded_by_property_id=c,
                               evidence=[evidence(source,record=2),evidence(source,record=3)])
            catalog.publish_semantic_revision(3,[next_action],'replace again')
            latest = catalog.query_semantic_revision(4,property_id=a)
            self.assertEqual(latest['definitions'][0]['replacement_path'],(b,c))
            self.assertEqual(latest['definitions'][0]['superseded_by_property_id'],b)
            self.assertEqual(latest['claims'],before['claims'])
            self.assertEqual(catalog.query_semantic_revision(3,property_id=a),first)
            self.assertEqual(catalog.query_semantic_revision(2),before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest',property_id=a),latest)

    def test_t05_reject_cycles_dangling_paths_and_invalid_support(self):
        with CatalogV3(self.path) as catalog:
            source,pids = self.seed(catalog)
            a,b,c = (pids[k] for k in ('Alpha','Beta','Gamma'))
            ab = dict(action='substitute',property_id=a,superseded_by_property_id=b,
                      evidence=[evidence(source),evidence(source,record=2)])
            ba = dict(action='substitute',property_id=b,superseded_by_property_id=a,
                      evidence=[evidence(source,record=2),evidence(source)])
            rb = dict(action='withdraw',property_id=b,evidence=[evidence(source,record=2)])
            before = catalog.query_semantic_revision(1)
            for batch in ([ab,ba],[ab,rb],[dict(ab,superseded_by_property_id=a)],
                          [dict(ab,superseded_by_property_id='missing')],
                          [dict(ab,evidence=[evidence(source)])],
                          [dict(ab,evidence=[evidence(source),evidence(source,ordinal=1)])],
                          [dict(ab,evidence=[evidence(source),evidence(source,record=99)])],
                          [dict(ab,note=1)],[ab,ab]):
                with self.subTest(batch=batch):
                    with self.assertRaises((ValueError,KeyError)):
                        catalog.publish_semantic_revision(1,batch,'invalid')
                    self.assertEqual(catalog.query_semantic_revision('latest'),before)
            catalog.publish_semantic_revision(1,[ab],'replace')
            prior = catalog.query_semantic_revision(2)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(2,[rb],'strand previous source')
            with self.assertRaises(KeyError):
                catalog.publish_semantic_revision(2,[ba],'retired destination')
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(1,[ab],'replace')
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(2,[dict(ab,note='changed')],'replace')
            self.assertEqual(catalog.query_semantic_revision('latest'),prior)
            with self.assertRaises(KeyError):
                catalog.publish_semantic_revision(2,[dict(action='correct_metadata',property_id=a,
                    changes={'translation':'new'},evidence=[evidence(source)])],'no revive')
            self.assertEqual(catalog.query_semantic_revision('latest'),prior)

    def test_t05_mixed_batch_atomic_and_interleaved_noop(self):
        with CatalogV3(self.path) as catalog:
            source,pids = self.seed(catalog)
            a,b,c = (pids[k] for k in ('Alpha','Beta','Gamma'))
            ab = dict(action='substitute',property_id=a,superseded_by_property_id=b,
                      evidence=[evidence(source),evidence(source,record=2)])
            bc = dict(action='substitute',property_id=b,superseded_by_property_id=c,
                      evidence=[evidence(source,record=2),evidence(source,record=3)])
            self.assertEqual(catalog.publish_semantic_revision(1,[ab,bc],'chain'),dict(revision=2,state='new'))
            before = catalog.query_semantic_revision(2)
            self.assertEqual(catalog.query_semantic_revision(2,property_id=a)['definitions'][0]['replacement_path'],(b,c))
            raw = b'property\tRoad\tAlpha\tAlpha text\tnew\n'
            new = catalog.import_source(raw,dict(PROVENANCE,name='later.tsv'),2)['source_id']
            after = catalog.query_semantic_revision(3)
            self.assertEqual([b['property_id'] for b in after['bindings'] if b['source_id']==new],[None,None])
            self.assertEqual(after['definitions'],before['definitions'])
            self.assertEqual(catalog.publish_semantic_revision(3,[ab,bc],'chain'),dict(revision=3,state='unchanged'))
            self.assertEqual(catalog.publish_semantic_revision(3,[ab],'chain'),dict(revision=3,state='unchanged'))
            self.assertEqual(catalog.query_semantic_revision(3),after)

    def test_t05_commit_failure_rolls_back_withdrawal(self):
        import sqlite3
        with CatalogV3(self.path) as catalog:
            source,pids = self.seed(catalog)
            before = catalog.query_semantic_revision(1)
            action = dict(action='withdraw',property_id=pids['Alpha'],evidence=[evidence(source)])
            def deny_commit(operation,arg1,arg2,database,trigger):
                return sqlite3.SQLITE_DENY if operation==sqlite3.SQLITE_TRANSACTION and arg1=='COMMIT' else sqlite3.SQLITE_OK
            catalog.db.set_authorizer(deny_commit)
            try:
                with self.assertRaises(sqlite3.DatabaseError):
                    catalog.publish_semantic_revision(1,[action],'retire')
            finally:
                catalog.db.set_authorizer(None)
            self.assertEqual(catalog.query_semantic_revision('latest'),before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'),before)
            self.assertEqual(catalog.publish_semantic_revision(1,[action],'retire'),dict(revision=2,state='new'))
