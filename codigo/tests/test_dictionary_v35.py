"""V3-T11–T12: atomic semantic batches and cross-version integrity."""
from pathlib import Path
import sqlite3
import tempfile
import unittest

from ain.catalog import Catalog, MigrationRequired
from ain.catalog_v3 import CatalogV3
from ain.domain import Candidate
from test_dictionary_v11 import PROVENANCE
from test_dictionary_v31 import evidence, synthetic_claim
from test_dictionary_v32 import CONTEXT
import test_dictionary_v24 as legacy
import test_dictionary_v34 as conversion
from test_dictionary_v33 import reconcile


class DictionaryV35Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def seed(self, catalog):
        action = conversion.DictionaryV34Tests.seed(self, catalog)
        imported = catalog.import_source(b'property\tLane\tAnother\tSynthetic\n',
                                         dict(PROVENANCE, name='another.tsv'), 3)
        source = imported['source_id']
        pid = next(d['property_id'] for d in catalog.query_revision(4)['definitions']
                   if d['native_literal'] == 'Another')
        correction = dict(action='correct_metadata', property_id=pid,
                          changes=dict(translation='curated'),
                          evidence=[evidence(source)])
        return action, correction, source

    def assert_unchanged(self, catalog, history):
        self.assertEqual(catalog.query_semantic_revision('latest'), history[-1])
        for revision, snapshot in enumerate(history, 1):
            self.assertEqual(catalog.query_semantic_revision(revision), snapshot)
        with self.assertRaises(KeyError):
            catalog.query_semantic_revision(len(history)+1)

    def test_t11_invalid_batch_and_stale_cas(self):
        with CatalogV3(self.path) as catalog:
            action, correction, _ = self.seed(catalog)
            history = [catalog.query_semantic_revision(i) for i in range(1,5)]
            for batch in ([action, dict(correction, evidence=[])],
                          [action, action], [correction, dict(action, factor_num='0')]):
                with self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(4, batch, 'batch')
                self.assert_unchanged(catalog, history)
            for stale in (0, 3, 5, True, 4.0, '4'):
                with self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(stale, [action, correction], 'batch')
                self.assert_unchanged(catalog, history)
            with CatalogV3(self.path) as other:
                self.assertEqual(other.publish_semantic_revision(4,[action,correction],'batch'),
                                 dict(revision=5,state='new'))
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(4, [action, correction], 'batch')
            self.assertEqual(catalog.query_semantic_revision(5)['claims'][1]['metric_text'],'0.75')

    def test_t11_late_sql_and_commit_failure_and_recovery(self):
        with CatalogV3(self.path) as catalog:
            action, correction, _ = self.seed(catalog)
            history = [catalog.query_semantic_revision(i) for i in range(1,5)]
            # SQLite fault injection only; assertions observe public snapshots.
            catalog.db.execute("""CREATE TEMP TRIGGER fail_v35 BEFORE INSERT ON main.dict_claim_evidence
                WHEN NEW.rev=5 AND NEW.purpose='conversion'
                BEGIN SELECT RAISE(ABORT, 'synthetic conversion failure'); END""")
            try:
                with self.assertRaisesRegex(sqlite3.IntegrityError,'synthetic conversion failure'):
                    catalog.publish_semantic_revision(4,[correction,action],'batch')
            finally:
                catalog.db.execute('DROP TRIGGER fail_v35')
            self.assert_unchanged(catalog,history)
        with CatalogV3(self.path) as catalog:
            self.assert_unchanged(catalog,history)
            denied = []
            def deny_commit(event, arg1, arg2, database, trigger):
                if event == sqlite3.SQLITE_TRANSACTION and arg1 == 'COMMIT':
                    denied.append(arg1)
                    return sqlite3.SQLITE_DENY
                return sqlite3.SQLITE_OK
            catalog.db.set_authorizer(deny_commit)
            try:
                with self.assertRaises(sqlite3.DatabaseError):
                    catalog.publish_semantic_revision(4,[correction,action],'batch')
            finally:
                catalog.db.set_authorizer(None)
            self.assertEqual(denied,['COMMIT'])
            self.assert_unchanged(catalog,history)
        with CatalogV3(self.path) as catalog:
            self.assert_unchanged(catalog,history)
            self.assertEqual(catalog.publish_semantic_revision(4,[correction,action],'batch'),
                             dict(revision=5,state='new'))
            after = catalog.query_semantic_revision(5)
            self.assertEqual(after['claims'][1]['metric_text'],'0.75')
            self.assertEqual(next(d['translation'] for d in after['definitions']
                                  if d['property_id']==correction['property_id']),'curated')
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'),after)
            for i,snapshot in enumerate(history,1):
                self.assertEqual(catalog.query_semantic_revision(i),snapshot)

    def test_t11_historical_anchor_noop_and_valid_mixed_batch(self):
        with CatalogV3(self.path) as catalog:
            action, correction, source = self.seed(catalog)
            self.assertEqual(catalog.publish_semantic_revision(4,[action],'derive'),
                             dict(revision=5,state='new'))
            converted = catalog.query_semantic_revision(5)
            catalog.import_source(b'heading\tSynthetic extra\n',dict(PROVENANCE,name='extra.tsv'),5)
            claim = synthetic_claim(correction['property_id'],source,CONTEXT)
            self.assertEqual(catalog.register_claims(6,[claim]),7)
            before = catalog.query_semantic_revision(7)
            self.assertEqual(before['claims'][:2],converted['claims'])
            self.assertEqual(catalog.publish_semantic_revision(7,[action],'derive'),
                             dict(revision=7,state='unchanged'))
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(5,[action],'derive')
            self.assertEqual(catalog.query_semantic_revision('latest'),before)
            self.assertEqual(catalog.publish_semantic_revision(7,[action,correction],'derive'),
                             dict(revision=8,state='new'))
            after = catalog.query_semantic_revision(8)
            self.assertEqual(after['claims'],before['claims'])
            self.assertEqual(next(d['translation'] for d in after['definitions']
                                  if d['property_id']==correction['property_id']),'curated')
            self.assertEqual(catalog.publish_semantic_revision(8,[action,correction],'derive'),
                             dict(revision=8,state='unchanged'))
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision(5),converted)
            self.assertEqual(catalog.query_semantic_revision(7),before)
            self.assertEqual(catalog.query_semantic_revision('latest'),after)

    def test_t12_missing_and_invalid_revision(self):
        with CatalogV3(self.path) as catalog:
            with self.assertRaises(KeyError):
                catalog.query_semantic_revision('latest')
            self.seed(catalog)
            before = catalog.query_semantic_revision(4)
            for invalid in (0,-1,True,4.0,'4',None):
                with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                    catalog.query_semantic_revision(invalid)
            for missing in (5,2**63-1,2**63,2**100):
                with self.subTest(missing=missing), self.assertRaises(KeyError):
                    catalog.query_semantic_revision(missing)
            self.assertEqual(catalog.query_semantic_revision('latest'),before)

    def test_t12_interleaved_snapshots_and_asset_integrity(self):
        default_path = self.path.with_name('default.sqlite3')
        with Catalog(default_path) as default:
            self.assertEqual(default.schema_version,2)
            for method in ('publish_semantic_revision','query_semantic_revision'):
                self.assertFalse(hasattr(default,method))
        with self.assertRaises(MigrationRequired):
            CatalogV3(default_path)
        with CatalogV3(self.path) as catalog:
            first, second = legacy.DictionaryV24Tests.asset_history(self,catalog)
            assets = legacy.DictionaryV24Tests.asset_snapshot(catalog,first.as_id)
            action, correction, source = self.seed(catalog)
            semantic4 = catalog.query_semantic_revision(4)
            v1 = catalog.query_revision(4)
            v2 = catalog.query_claims(4,action['property_id'],CONTEXT)
            catalog.publish_semantic_revision(4,[action,correction],'batch')
            semantic5 = catalog.query_semantic_revision(5)
            raw = (b'property\tRoad\tAlpha\tOld\nproperty\tRoad\tBeta\tNew\n'
                   b'property\tRoad\tConflict\tSelected\tx\n'
                   b'property\tRoad\tConflict\tOther\nheading\tSupport\n')
            extra = catalog.import_source(raw,dict(PROVENANCE,name='extra.tsv'),5)['source_id']
            pids = {d['native_literal']:d['property_id'] for d in catalog.query_revision(6)['definitions']}
            substitute = dict(action='substitute', property_id=pids['Alpha'],
                              superseded_by_property_id=pids['Beta'],
                              evidence=[evidence(extra),evidence(extra,record=2)])
            catalog.publish_semantic_revision(6,[substitute,reconcile(extra,record=3,support=5)],'resolve')
            semantic7 = catalog.query_semantic_revision(7)
            retired = next(d for d in semantic7['definitions'] if d['property_id']==pids['Alpha'])
            self.assertEqual((retired['lifecycle'],retired['replacement_path']),('withdrawn',(pids['Beta'],)))
            selected = next(b for b in semantic7['bindings']
                            if b['source_id']==extra and b['record_no']==3 and b['ordinal']==0)
            self.assertEqual(selected['binding_state'],'linked')
            self.assertEqual(selected['trace']['reason'],'resolve')
            later = catalog.import_source(b'heading\tSynthetic later\n',dict(PROVENANCE,name='later.tsv'),7)['source_id']
            semantic8 = catalog.query_semantic_revision(8)
            catalog.register_claims(8,[synthetic_claim(correction['property_id'],source,CONTEXT)])
            semantic9 = catalog.query_semantic_revision(9)
            self.assertEqual(semantic9['claims'][:2],semantic5['claims'])
            self.assertEqual(semantic8['definitions'],semantic7['definitions'])
            self.assertEqual(semantic9['definitions'],semantic7['definitions'])
            for field in ('sources','members','occurrences','bindings'):
                self.assertEqual(tuple(row for row in semantic8[field] if row['source_id']!=later),
                                 semantic7[field])
                self.assertEqual(semantic9[field],semantic8[field])
            self.assertEqual(legacy.DictionaryV24Tests.asset_snapshot(catalog,first.as_id),assets)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision(4),v1)
            self.assertEqual(catalog.query_claims(4,action['property_id'],CONTEXT),v2)
            self.assertEqual(catalog.query_semantic_revision(4),semantic4)
            self.assertEqual(catalog.query_semantic_revision(5),semantic5)
            self.assertEqual(catalog.query_semantic_revision(7),semantic7)
            self.assertEqual(catalog.query_semantic_revision(8),semantic8)
            self.assertEqual(catalog.query_semantic_revision('latest'),semantic9)
            self.assertEqual(legacy.DictionaryV24Tests.asset_snapshot(catalog,first.as_id),assets)
            self.assertEqual(catalog.get(first.as_id),second)
            self.assertEqual(catalog.create(Candidate('Props','SYNTHETIC next','fixture')).as_id,
                             'AS-000002')
        with self.assertRaises(MigrationRequired):
            Catalog(self.path)
