"""V4.5 reconciliation at the ratified read seam; all data fabricated."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from ain import dictionary_zip
from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import RAW, PROVENANCE
from test_dictionary_v42 import ZIP, HASHES, archive
from test_dictionary_v31 import synthetic_claim
from test_dictionary_v32 import CONTEXT


class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)/'synthetic.db'
        self.enterContext(patch.dict(dictionary_zip.HEADERS, HASHES, clear=True))
        self.catalog = self.enterContext(CatalogV3(self.path))

    def test_t09_a_independent_denominators_and_member_roles(self):
        c = self.catalog
        sid = c.import_source(archive(), ZIP, 0)['source_id']
        p = c.import_source(RAW, PROVENANCE, 1)['source_id']
        report = c.query_reconciliation(2)
        totals = report['totals']
        self.assertEqual(report['revision'], 2)
        self.assertEqual(totals['sources'], 2)
        self.assertEqual(totals['members'], 8)
        self.assertEqual(totals['occurrences'], 524)
        self.assertEqual(totals['roots']['donor_header'], 6)
        self.assertEqual(totals['roots']['donor_row'], 14)
        self.assertEqual(totals['roots']['property'], 1)
        self.assertEqual(totals['children']['donor_field_header'], 167)
        self.assertEqual(totals['children']['donor_field_data'], 336)
        self.assertEqual(totals['bindings']['not_applicable'], 523)
        self.assertEqual(totals['bindings']['linked'], 1)
        self.assertEqual(totals['definitions']['active'], 1)
        self.assertEqual(sum(totals['claims'].values()), 0)
        self.assertEqual(sum(totals['edges'].values()), 0)
        self.assertEqual(report['sources'][sid]['members'][7]['name'], 'NetInfo_List.txt')
        self.assertEqual(report['sources'][p]['members'][1]['name'], 'synthetic.tsv')
        self.assertNotIn('raw_bytes', repr(report))
        self.assertEqual(report['rates']['claim_evidence_per_claim'], dict(numerator=0, denominator=0, value=None))

    def test_t09_b_old_latest_and_type_validation(self):
        c = self.catalog
        with self.assertRaises(KeyError):
            c.query_reconciliation('latest')
        for bad in (True, 0, -1, 1.0, None, '1', 'LATEST'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                c.query_reconciliation(bad)
        sid = c.import_source(RAW, PROVENANCE, 0)['source_id']
        old = c.query_reconciliation(1)
        c.import_source(RAW, dict(PROVENANCE,name='other.tsv'), 1)
        self.assertEqual(c.query_reconciliation(1), old)
        self.assertEqual(c.query_reconciliation('latest')['totals']['sources'], 2)
        self.assertEqual(set(old['sources']), {sid})
        for missing in (3, 2**63, 10**100):
            with self.assertRaises(KeyError):
                c.query_reconciliation(missing)

    def test_t09_c_equal_count_corruption_and_missing_bindings(self):
        c = self.catalog
        sid = c.import_source(RAW, PROVENANCE, 0)['source_id']
        for sql in (
            "UPDATE dict_occurrence SET literal='altered'",
            "UPDATE dict_occurrence SET raw_text='altered'",
            "DELETE FROM dict_occurrence_binding",
            "UPDATE dict_occurrence_binding SET binding_state='unmatched',property_id=NULL",
        ):
            with self.subTest(sql=sql):
                c.db.execute('SAVEPOINT injection')
                c.db.execute(sql)
                c.db.execute('RELEASE injection')
                with self.assertRaises(ValueError):
                    c.query_reconciliation(1)
                # Restore only the intentionally damaged synthetic DB.
                if sql.startswith('DELETE'):
                    pid = c.db.execute('SELECT property_id FROM dict_definition').fetchone()[0]
                    c.db.execute("INSERT INTO dict_occurrence_binding VALUES(1,?,1,1,0,?,'linked','documentary identity')",(sid,pid))
                elif 'binding_state' in sql:
                    c.db.execute("UPDATE dict_occurrence_binding SET binding_state='linked',property_id=(SELECT property_id FROM dict_definition)")
                else:
                    c.db.execute("UPDATE dict_occurrence SET literal='SyntheticWidth', raw_text=?",(RAW.decode().strip(),))
                c.db.commit()
                c.query_reconciliation(1)

    def test_t09_a_evidence_multiplicity_and_documentary_discrepancies(self):
        c = self.catalog
        sid = c.import_source(RAW, PROVENANCE, 0)['source_id']
        pid = c.query_revision(1)['definitions'][0]['property_id']
        claim = synthetic_claim(pid,sid,CONTEXT)
        c.register_claims(1,[claim,claim])
        raw = b'property\tRoad\tSyntheticWidth\tContradictory description\n'
        other = c.import_source(raw,dict(PROVENANCE,name='conflict.tsv'),2)['source_id']
        report = c.query_reconciliation(3)
        self.assertEqual(report['totals']['claims']['definition'],2)
        self.assertEqual(report['totals']['evidence']['original'],2)
        self.assertEqual(report['totals']['evidence']['context'],2)
        self.assertEqual(report['sources'][sid]['members'][1]['evidence']['original'],2)
        self.assertEqual(report['sources'][other]['members'][1]['evidence']['original'],0)
        self.assertEqual(report['totals']['bindings']['ambiguous'],1)
        self.assertIn(('BINDING_AMBIGUOUS',(other,1,1,0)),
                      [(d['code'],d['locator']) for d in report['discrepancies']])

    def test_t09_c_missing_historical_claim_evidence_and_edge(self):
        from test_dictionary_v43 import HASHES as LINK_HASHES, sample
        c = self.catalog
        with patch.dict(dictionary_zip.HEADERS,LINK_HASHES,clear=True):
            sid = c.import_source(sample(), ZIP, 0)['source_id']
            c.publish_donor_links(1,sid)
            self.assertEqual(c.query_reconciliation(2)['totals']['edges']['linked'],14)
            source = c.import_source(RAW,PROVENANCE,2)['source_id']
            pid = c.query_revision(3)['definitions'][0]['property_id']
            c.register_claims(3,[synthetic_claim(pid,source,CONTEXT)])
            self.assertEqual(c.query_reconciliation(4)['totals']['claims']['definition'],1)
            c.import_source(b'heading\tfixture\n',dict(PROVENANCE,name='other'),4)
            c.db.execute('DELETE FROM dict_claim_evidence WHERE rev=5 AND evidence_no=2')
            c.db.commit()
            with self.assertRaises(ValueError):
                c.query_reconciliation(5)
            self.assertEqual(c.query_reconciliation(4)['totals']['claims']['definition'],1)
            c.db.execute('INSERT INTO dict_claim_evidence SELECT 5,claim_no,evidence_no,purpose,source_id,member_no,record_no,ordinal,note FROM dict_claim_evidence WHERE rev=4 AND evidence_no=2')
            c.db.execute('DELETE FROM dict_donor_edge WHERE rev=5 AND edge_no=1')
            c.db.commit()
            with self.assertRaises(ValueError):
                c.query_reconciliation(5)
            self.assertEqual(c.query_reconciliation(4)['totals']['edges']['linked'],14)

    def test_t10_b_silent_copy_omission_must_rollback(self):
        c = self.catalog
        c.import_source(RAW,PROVENANCE,0)
        before = tuple(c.db.iterdump())
        c.db.execute("""CREATE TEMP TRIGGER omit_copy BEFORE INSERT ON dict_occurrence_binding
            WHEN NEW.rev=2 AND NEW.source_id=(SELECT source_id FROM dict_revision_source WHERE rev=1)
            BEGIN SELECT RAISE(IGNORE); END""")
        with self.assertRaises(ValueError):
            c.import_source(b'heading\tnew source\n',dict(PROVENANCE,name='new.tsv'),1)
        self.assertEqual(tuple(c.db.iterdump()),before)
        c.db.execute('DROP TRIGGER omit_copy')
        self.assertEqual(c.import_source(b'heading\tnew source\n',dict(PROVENANCE,name='new.tsv'),1)['revision'],2)
        self.assertEqual(c.query_reconciliation(2)['totals']['occurrences'],2)

    def test_t09_b_concurrent_latest_is_pinned(self):
        c = self.catalog
        c.db.execute('PRAGMA journal_mode=WAL')
        c.import_source(RAW,PROVENANCE,0)
        with CatalogV3(self.path) as writer:
            observed = []
            def on_statement(sql):
                if not observed and 'FROM dict_source s' in sql:
                    observed.append(writer.import_source(
                        b'heading\tconcurrent fixture\n',dict(PROVENANCE,name='concurrent'),1))
            c.db.set_trace_callback(on_statement)
            try:
                report = c.query_reconciliation('latest')
            finally:
                c.db.set_trace_callback(None)
            self.assertEqual(len(observed),1)
            self.assertEqual((report['revision'],report['totals']['sources']),(1,1))
            self.assertEqual(c.query_reconciliation('latest')['revision'],2)

    def test_t10_a_transversal_sequence_and_reopen(self):
        from ain.catalog import Catalog
        from ain.domain import Candidate
        from test_dictionary_v31 import evidence, locator
        from test_dictionary_v43 import HASHES as LINK_HASHES, sample
        from test_dictionary_v44 import canonical
        c = self.catalog
        with Catalog(self.path.with_name('legacy.db')) as legacy:
            aset = Candidate('Roads','Synthetic legacy','fixture')
            legacy.create(aset)
            before_legacy = tuple(legacy.db.iterdump())
            c.create(Candidate('Roads','Synthetic v3','fixture'))
            asset_tables = ('assets','revisions','publication_refs','divisions','sqlite_sequence')
            def asset_snapshot():
                return {t:c.db.execute('SELECT * FROM '+t).fetchall() for t in asset_tables}
            before_asset = asset_snapshot()
            semantic = {}
            def snapshot(revision):
                self.assertEqual(asset_snapshot(),before_asset)
                self.assertEqual(tuple(legacy.db.iterdump()),before_legacy)
                semantic[revision] = c.query_semantic_revision(revision)
                return c.query_reconciliation(revision)
            with patch.dict(dictionary_zip.HEADERS,LINK_HASHES,clear=True):
                sid = c.import_source(sample(), ZIP, 0)['source_id']
                snapshots = {1:snapshot(1)}
                c.publish_donor_links(1,sid)
                snapshots[2] = snapshot(2)
                props = dict(PROVENANCE,format='text',dialect='propertiesc-text-v1',name='fixture.txt')
                c.import_source(b'#ROAD PROPERTIES\nSyntheticOther: Fixture\n',props,2)
                snapshots[3] = snapshot(3)
                src = c.import_source(RAW,PROVENANCE,3)['source_id']
                pid = next(d['property_id'] for d in c.query_revision(4)['definitions']
                           if d['native_literal']=='SyntheticWidth')
                snapshots[4] = snapshot(4)
                c.register_claims(4,[synthetic_claim(pid,src,CONTEXT)])
                snapshots[5] = snapshot(5)
                c.publish_semantic_revision(5,[dict(action='correct_metadata',property_id=pid,
                    changes=dict(translation='Fixture'),evidence=[evidence(src)])],'fixture reason')
                snapshots[6] = snapshot(6)
                field = dict(source_id=sid,member_no=1,record_no=2,ordinal=1)
                declaration = dict(property_id=pid,context=CONTEXT,donor=field,
                    header=dict(field,record_no=1),original=locator(src),value_state='known',
                    value_type='int',value_text='07',native_unit=None,raw_reference='07')
                m = c.import_source(('heading\tAIN/donor-map/v1: '+canonical(declaration)+'\n').encode(),
                                    PROVENANCE,6)['source_id']
                snapshots[7] = snapshot(7)
                original = dict(synthetic_claim(pid,src,CONTEXT),role='donor_original',
                    value_type='int',value_text='07',anchor=None,conversion=None,
                    evidence=[dict(locator(src),purpose='original',note='root'),
                              dict(field,purpose='donor',note='token'),
                              dict(locator(m),purpose='identity',note='mapping'),
                              dict(locator(m),purpose='context',note='mapping')])
                import sqlite3
                before_donor = tuple(c.db.iterdump())
                with self.assertRaises(ValueError):
                    c.register_donor_claims(6,[original])
                c.db.execute("""CREATE TEMP TRIGGER fail_donor BEFORE INSERT ON dict_claim_evidence
                    WHEN NEW.rev=8 AND NEW.purpose='donor'
                    BEGIN SELECT RAISE(ABORT,'fixture donor failure'); END""")
                with self.assertRaises(sqlite3.IntegrityError):
                    c.register_donor_claims(7,[original])
                self.assertEqual(tuple(c.db.iterdump()),before_donor)
                c.db.execute('DROP TRIGGER fail_donor')
                c.register_donor_claims(7,[original])
                snapshots[8] = snapshot(8)
                self.assertEqual(snapshots[8]['totals']['claims'],
                                 dict(definition=1,donor_original=1,adaptation=0))
                self.assertEqual(snapshots[8]['totals']['edges']['linked'],14)
                anchor = dict(revision=8,claim_no=2)
                proposal = {k:original[k] for k in ('availability','applicability','value_state',
                    'value_type','value_text','native_unit','verification','effect_state','effect_text',
                    'observation','reason')}
                proposal.update(value_type='int',value_text='8',reason='Fixture adaptation')
                declaration = dict(anchor=anchor,property_id=pid,context=CONTEXT,proposal=proposal,
                    metric_state='pending',conversion=None,authorization='fixture only')
                a = c.import_source(('heading\tAIN/adaptation/v1: '+canonical(declaration)+'\n').encode(),
                                    PROVENANCE,8)['source_id']
                snapshots[9] = snapshot(9)
                adaptation = dict(original,**proposal,role='adaptation',anchor=anchor,metric_state='pending',
                    evidence=[*original['evidence'],dict(locator(a),purpose='adaptation',note='proposal')])
                before_adaptation = tuple(c.db.iterdump())
                with self.assertRaises(ValueError):
                    c.register_donor_claims(8,[adaptation])
                c.db.execute("""CREATE TEMP TRIGGER fail_adaptation BEFORE INSERT ON dict_claim_evidence
                    WHEN NEW.rev=10 AND NEW.purpose='adaptation'
                    BEGIN SELECT RAISE(ABORT,'fixture adaptation failure'); END""")
                with self.assertRaises(sqlite3.IntegrityError):
                    c.register_donor_claims(9,[adaptation])
                self.assertEqual(tuple(c.db.iterdump()),before_adaptation)
                c.db.execute('DROP TRIGGER fail_adaptation')
                c.register_donor_claims(9,[adaptation])
                snapshots[10] = snapshot(10)
                self.assertEqual(snapshots[10]['totals']['claims'],
                                 dict(definition=1,donor_original=1,adaptation=1))
                self.assertEqual(snapshots[10]['totals']['edges']['linked'],14)
                self.assertEqual(snapshots[10]['totals']['evidence']['adaptation'],1)
                self.assertEqual(snapshots[8]['totals']['definitions']['active'],2)
                self.assertEqual(asset_snapshot(),before_asset)
                self.assertEqual(tuple(legacy.db.iterdump()),before_legacy)
                with CatalogV3(self.path) as reopened:
                    for rev, report in snapshots.items():
                        self.assertEqual(reopened.query_reconciliation(rev),report)
                        self.assertEqual(reopened.query_semantic_revision(rev),semantic[rev])
                    self.assertEqual(reopened.query_reconciliation('latest'),snapshots[10])

    def test_t10_b_stale_and_abort_for_each_publication(self):
        from test_dictionary_v31 import evidence
        from test_dictionary_v43 import HASHES as LINK_HASHES, sample
        c = self.catalog
        with patch.dict(dictionary_zip.HEADERS,LINK_HASHES,clear=True):
            donor = c.import_source(sample(),ZIP,0)['source_id']
            source = c.import_source(RAW,PROVENANCE,1)['source_id']
            pid = c.query_revision(2)['definitions'][0]['property_id']
            operations = [
                ('dict_revision_source',lambda r:c.import_source(b'heading\tnew\n',PROVENANCE,r)),
                ('dict_donor_edge',lambda r:c.publish_donor_links(r,donor)),
                ('dict_claim',lambda r:c.register_claims(r,[synthetic_claim(pid,source,CONTEXT)])),
                ('dict_definition_revision',lambda r:c.publish_semantic_revision(r,
                    [dict(action='correct_metadata',property_id=pid,changes=dict(translation='Fixture'),
                          evidence=[evidence(source)])],'fixture reason')),
            ]
            rev = 2
            for table, operation in operations:
                before = tuple(c.db.iterdump())
                with self.assertRaises(ValueError):
                    operation(rev-1)
                self.assertEqual(tuple(c.db.iterdump()),before)
                c.db.execute(f"""CREATE TEMP TRIGGER injected BEFORE INSERT ON {table}
                    WHEN NEW.rev={rev+1} BEGIN SELECT RAISE(ABORT,'synthetic abort'); END""")
                import sqlite3
                with self.assertRaises(sqlite3.IntegrityError):
                    operation(rev)
                self.assertEqual(tuple(c.db.iterdump()),before)
                c.db.execute('DROP TRIGGER injected')
                operation(rev)
                rev += 1
                self.assertEqual(c.query_reconciliation('latest')['revision'],rev)

    def test_t11_a_synthetic_protocol_identity_discrepancy_absence(self):
        import hashlib
        c = self.catalog
        raw = archive()
        digest = hashlib.sha256(raw).hexdigest()
        # Independent declared population: six headers, two data records per TSV,
        # two List records. Neither counts nor expected source hash come from query.
        expected = dict(NetInfo_Master_v2_tsv=156, NetInfo_Master_tsv=54,
                        NetInfo_Lanes_tsv=36, NetInfo_LaneProps_tsv=84,
                        NetInfo_Nodes_tsv=93, NetInfo_Segments_tsv=96,
                        NetInfo_List_txt=4)
        sid = c.import_source(raw,ZIP,0)['source_id']
        report = c.query_reconciliation(1)

        import json
        provenance = hashlib.sha256(json.dumps(ZIP,ensure_ascii=False,sort_keys=True,
                                    separators=(',',':')).encode()).hexdigest()
        reference = (digest,provenance)
        def exercise_protocol(identity, expected_counts):
            # Synthetic rehearsal, no real-data service or real input.
            source = report['sources'][sid]
            if identity != (source['content_sha256'],source['provenance_sha256']):
                return dict(state='no_evaluado',rows=(),reason='Identidad ausente o diferente')
            rows = []
            for number,m in source['members'].items():
                name = m['name'].replace('.','_')
                total = expected_counts[name]
                width = total//3-1 if name!='NetInfo_List_txt' else 1
                wanted = dict(occurrences=total,donor_header=int(name!='NetInfo_List_txt'),
                              donor_row=2,donor_field_header=width if name!='NetInfo_List_txt' else 0,
                              donor_field_data=2*width)
                actual = dict(occurrences=m['occurrences'],donor_header=m['roots']['donor_header'],
                              donor_row=m['roots']['donor_row'],donor_field_header=m['children']['donor_field_header'],
                              donor_field_data=m['children']['donor_field_data'])
                for category,count in wanted.items():
                    delta = actual[category]-count
                    rows.append(dict(member=m['name'],locator=(sid,number),category=category,
                                     expected=count,observed=actual[category],delta=delta,
                                     state='discrepa' if delta else 'coincide',
                                     reason='Diferencia no explicada' if delta else 'Población sintética exacta'))
            return dict(state='discrepa' if any(r['delta'] for r in rows) else 'coincide',rows=tuple(rows))

        self.assertEqual(exercise_protocol(reference,expected)['state'],'coincide')
        changed = exercise_protocol(reference,dict(expected,NetInfo_List_txt=2))
        self.assertEqual(changed['state'],'discrepa')
        self.assertEqual([r['delta'] for r in changed['rows'] if r['delta']],[2])
        for missing in (None,('0'*64,provenance),(digest,'0'*64)):
            self.assertEqual(exercise_protocol(missing,expected)['state'],'no_evaluado')
        self.assertNotIn('raw_bytes',repr(changed))

    def test_t09_a_converted_definition_preserved(self):
        from test_dictionary_v34 import DictionaryV34Tests
        c = self.catalog
        action = DictionaryV34Tests.seed(self,c)
        c.publish_semantic_revision(3,[action],'fixture conversion')
        report = c.query_reconciliation(4)
        self.assertEqual(report['totals']['claims']['definition'],2)
        self.assertEqual(report['totals']['evidence']['conversion'],1)

    def test_t10_b_copy_mutation_rejected_in_v1_v2_v3(self):
        from test_dictionary_v31 import evidence
        c = self.catalog
        source = c.import_source(RAW,PROVENANCE,0)['source_id']
        pid = c.query_revision(1)['definitions'][0]['property_id']
        rev = 1
        operations = [
            lambda r:c.import_source(b'heading\tnew\n',PROVENANCE,r),
            lambda r:c.register_claims(r,[synthetic_claim(pid,source,CONTEXT)]),
            lambda r:c.publish_semantic_revision(r,[dict(action='correct_metadata',property_id=pid,
                changes=dict(translation='fixture'),evidence=[evidence(source)])],'fixture'),
        ]
        for operation in operations:
            before = tuple(c.db.iterdump())
            c.db.execute(f"""CREATE TEMP TRIGGER corrupt_copy AFTER INSERT ON dict_occurrence_binding
                WHEN NEW.rev={rev+1} BEGIN UPDATE dict_occurrence_binding SET reason='altered'
                WHERE rev=NEW.rev AND source_id=NEW.source_id AND member_no=NEW.member_no
                AND record_no=NEW.record_no AND ordinal=NEW.ordinal; END""")
            with self.assertRaises(ValueError):
                operation(rev)
            self.assertEqual(tuple(c.db.iterdump()),before)
            c.db.execute('DROP TRIGGER corrupt_copy')
            operation(rev)
            rev += 1
            self.assertEqual(c.query_reconciliation('latest')['revision'],rev)

    def test_t09_c_binding_history_coherent_tampering(self):
        c = self.catalog
        c.import_source(RAW,PROVENANCE,0)
        c.import_source(b'heading\tfixture\n',PROVENANCE,1)
        before = c.query_reconciliation(2)
        c.db.execute("UPDATE dict_occurrence_binding SET binding_state='unmatched',property_id=NULL,reason='fabricated reason' WHERE rev=2 AND binding_state='linked'")
        c.db.commit()
        with self.assertRaises(ValueError):
            c.query_reconciliation(2)
        c.db.execute("""UPDATE dict_occurrence_binding SET binding_state='linked',
            property_id=(SELECT property_id FROM dict_definition),reason='documentary identity'
            WHERE rev=2 AND binding_state='unmatched'""")
        c.db.commit()
        self.assertEqual(c.query_reconciliation(2),before)
        c.db.execute('DELETE FROM dict_occurrence_binding WHERE rev=1')
        c.db.commit()
        with self.assertRaises(ValueError):
            c.query_reconciliation(2)

    def test_t10_b_new_binding_omission_must_rollback(self):
        c = self.catalog
        c.import_source(RAW,PROVENANCE,0)
        before = tuple(c.db.iterdump())
        c.db.execute("""CREATE TEMP TRIGGER omit_new BEFORE INSERT ON dict_occurrence_binding
            WHEN NEW.rev=2 AND NEW.source_id NOT IN (SELECT source_id FROM dict_revision_source WHERE rev=1)
            BEGIN SELECT RAISE(IGNORE); END""")
        with self.assertRaises(ValueError):
            c.import_source(b'heading\tnew source\n',PROVENANCE,1)
        self.assertEqual(tuple(c.db.iterdump()),before)
        c.db.execute('DROP TRIGGER omit_new')
        c.import_source(b'heading\tnew source\n',PROVENANCE,1)
        self.assertEqual(c.query_reconciliation(2)['totals']['occurrences'],2)

    def test_t09_c_authorized_binding_transitions(self):
        from test_dictionary_v33 import reconcile
        from test_dictionary_v31 import evidence, locator
        c = self.catalog
        original = c.import_source(b'property\tRoad\tWidth\tOld\n',PROVENANCE,0)['source_id']
        pid = c.query_revision(1)['definitions'][0]['property_id']
        conflict = c.import_source(b'property\tRoad\tWidth\tNew\tx\nproperty\tRoad\tWidth\tOther\nheading\tSupport\n',
                                   dict(PROVENANCE,name='conflict'),1)['source_id']
        action = dict(action='correct_metadata',property_id=pid,
            changes=dict(native_description='New'),selected_root=locator(conflict),
            evidence=[evidence(original),evidence(conflict,'support'),evidence(conflict,'support',3)])
        before = tuple(c.db.iterdump())
        c.db.execute("""CREATE TEMP TRIGGER delete_option AFTER UPDATE ON dict_occurrence_binding
            WHEN NEW.rev=3 AND NEW.ordinal=1
            BEGIN DELETE FROM dict_occurrence_binding WHERE rev=NEW.rev AND source_id=NEW.source_id
            AND member_no=NEW.member_no AND record_no=NEW.record_no AND ordinal=NEW.ordinal; END""")
        with self.assertRaises(ValueError):
            c.publish_semantic_revision(2,[action],'explicit')
        self.assertEqual(tuple(c.db.iterdump()),before)
        c.db.execute('DROP TRIGGER delete_option')
        c.publish_semantic_revision(2,[action],'explicit')
        self.assertEqual(c.query_reconciliation(3)['totals']['bindings']['linked'],3)
        new = c.import_source(b'property\tRoad\tOther\tA\tx\nproperty\tRoad\tOther\tB\nheading\tSupport\n',
                              dict(PROVENANCE,name='new'),3)['source_id']
        c.publish_semantic_revision(4,[reconcile(new)],'explicit')
        self.assertEqual(c.query_reconciliation(5)['totals']['bindings']['linked'],5)

    def test_t10_b_new_claim_and_semantic_omission(self):
        from test_dictionary_v31 import evidence
        c = self.catalog
        sid = c.import_source(RAW,PROVENANCE,0)['source_id']
        pid = c.query_revision(1)['definitions'][0]['property_id']
        for rev,table,action,sql in (
            (1,'dict_claim_evidence',lambda:c.register_claims(1,[synthetic_claim(pid,sid,CONTEXT)]),'BEFORE INSERT'),
            (2,'dict_definition_revision',lambda:c.publish_semantic_revision(2,
                [dict(action='correct_metadata',property_id=pid,changes=dict(translation='fixture'),
                      evidence=[evidence(sid)])],'fixture'),'BEFORE UPDATE'),
        ):
            before = tuple(c.db.iterdump())
            c.db.execute(f"""CREATE TEMP TRIGGER omit_write {sql} ON {table}
                WHEN NEW.rev={rev+1} BEGIN SELECT RAISE(IGNORE); END""")
            with self.assertRaises(ValueError):
                action()
            self.assertEqual(tuple(c.db.iterdump()),before)
            c.db.execute('DROP TRIGGER omit_write')
            action()
            self.assertEqual(c.query_reconciliation('latest')['revision'],rev+1)

    def test_t09_a_flag_options_not_property_bindings(self):
        c = self.catalog
        c.import_source(RAW+b'flag_description\tLane\tSyntheticFlags\tdesc\tFlag0\n',PROVENANCE,0)
        report = c.query_reconciliation(1)
        self.assertEqual(report['totals']['bindings']['not_applicable'],2)
        self.assertEqual(report['totals']['bindings']['linked'],1)
        self.assertEqual(report['totals']['children']['option'],1)

    def test_t09_c_lifecycle_history_requires_trace(self):
        c = self.catalog
        c.import_source(RAW,PROVENANCE,0)
        c.import_source(b'heading\tfixture\n',PROVENANCE,1)
        c.db.execute("UPDATE dict_definition_revision SET lifecycle='withdrawn',note='invented' WHERE rev=2")
        c.db.commit()
        with self.assertRaises(ValueError):
            c.query_reconciliation(2)

    def test_t09_c_extra_definition_without_documentary_root(self):
        c = self.catalog
        c.import_source(RAW,PROVENANCE,0)
        c.db.execute("INSERT INTO dict_definition VALUES ('ghost','Lane','Ghost','none','',NULL,NULL,NULL,NULL)")
        c.db.execute("INSERT INTO dict_definition_revision VALUES (1,'ghost','active','ghost',NULL,NULL,NULL,NULL,NULL)")
        c.db.commit()
        with self.assertRaises(ValueError):
            c.query_reconciliation(1)
