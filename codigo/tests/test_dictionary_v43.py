"""Independent synthetic populations for E01–E07."""
import json
import hashlib
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from ain import dictionary_zip
from ain.catalog_v3 import CatalogV3
from test_dictionary_v42 import ZIP, WIDTH, LIST, archive
from test_dictionary_v31 import evidence, synthetic_claim
from test_dictionary_v11 import RAW, PROVENANCE


def header(name, width):
    titles = ['F'+str(i) for i in range(width)]
    if 'Master' in name:
        titles[:2] = ['Index', 'PrefabName']
        start = 10 if width == 51 else 13
        titles[start:start+4] = ['ElevatedInfo', 'BridgeInfo', 'SlopeInfo', 'TunnelInfo']
    elif 'Lanes' in name:
        titles[:2] = ['PrefabName', 'LaneIndex']
    else:
        titles[:2] = ['NetInfoIndex', 'PrefabName']
        if 'LaneProps' in name:
            titles[3] = 'LaneIndex'
    return '\t'.join(titles)


HEADERS = {n: header(n, w) for n, w in WIDTH.items()}
HASHES = {n: hashlib.sha256(h.encode()).hexdigest() for n, h in HEADERS.items()}


def sample(lanes=(('P','03'),), props=2, extra='', reverse=False, node=('07','P'),
           master=(('07','P'), ('08','Q')), target='Q'):
    files = {}
    for name, width in WIDTH.items():
        if 'Master' in name:
            rows = [list(pair) + ['']*(width-6) + ([target, extra, '', ''] if i == 0 else ['']*4)
                    for i, pair in enumerate(master)]
            if width == 51:
                for row in rows:
                    row[10:14], row[-4:] = row[-4:], ['']*4
        elif 'Lanes' in name:
            rows = lanes
        elif 'LaneProps' in name:
            rows = [('07','P','','03')]*props
        elif 'Nodes' in name:
            rows = [node]
        else:
            rows = [('07','P')]
        lines = [HEADERS[name]] + ['\t'.join(row)+'\t'*(width-len(row)) for row in rows]
        files[name] = ('\r\n'.join(lines)+'\r\n').encode()
    files[LIST] = b'P\n'
    return archive(dict(reversed(files.items())) if reverse else files, method=0)


class Links(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)/'synthetic.db'
        self.enterContext(patch.dict(dictionary_zip.HEADERS, HASHES))
        self.c = self.enterContext(CatalogV3(self.path))

    def publish(self, **options):
        sid = self.c.import_source(sample(**options), ZIP, 0)['source_id']
        self.c.publish_donor_links(1, sid)
        return sid, self.c.query_donor_links('latest', sid)['links']

    def test_t05_population(self):
        sid, links = self.publish()
        self.assertEqual(len(links), 14)
        self.assertEqual(self.c.db.execute("SELECT count(*) FROM assets").fetchone(), (0,))
        self.assertEqual(len({x['evidence'] for x in links}), 9)
        self.assertEqual([x['target'] for x in links],
                         [(sid,1,3,0), (sid,2,3,0)] +
                         [(sid,i,2,0) for i in (2,1,2,1,3,2,1,3,2,1,2,1)])
        self.assertTrue(all(x['state']=='linked' and x['reason'] is None
                            and x['candidate_count']==1 for x in links))
        self.assertEqual(self.c.db.execute('SELECT count(*) FROM dict_claim').fetchone(), (0,))

    def test_t06_cardinality(self):
        for lanes, count, reason in [
                ((('P','3'),('Q','03')), 0, 'missing_target'),
                ((('P','3'),('Q','03'),('P','03')), 1, None),
                ((('P','03'),('P','03')), 2, 'ambiguous_target')]:
            with self.subTest(lanes=lanes), CatalogV3(self.path.with_name(f'{count}.db')) as c:
                sid = c.import_source(sample(lanes=lanes), ZIP, 0)['source_id']
                c.publish_donor_links(1, sid)
                props = [x for x in c.query_donor_links(2, sid)['links'] if x['role']=='Lanes']
                self.assertEqual([(x['candidate_count'], x['reason']) for x in props],
                                 [(count, reason)]*2)
                self.assertEqual(props[0]['components'], ((sid,4,2,2),(sid,4,2,4)))
                self.assertEqual(props[0]['raw_reference'], '03')

    def test_t06_conflict_incomplete_and_missing(self):
        sid, links = self.publish(node=('07','Q'), lanes=(('', '3'), (' ', '4')), target='None')
        self.assertEqual([(x['reason'],x['candidate_count']) for x in links[:6]],
                         [('missing_target',0)]*2 + [('incomplete_key',None)]*2 +
                         [('missing_target',0)]*2)
        self.assertEqual([x['reason'] for x in links[-4:]], ['conflicting_key']*2+[None]*2)
        self.assertEqual([x['role'] for x in links[2:4]], ['Master','Master_v2'])
        self.assertEqual([x['raw_reference'] for x in links[:6]], ['None']*2+['']*2+[' ']*2)
        self.assertEqual(self.c.db.execute("SELECT to_source_id,to_member_no,to_record_no,to_ordinal "
                                          "FROM dict_donor_edge WHERE relation_state='unresolved'").fetchall(),
                         [(None,)*4]*10)

    def test_t05_physical_order_and_literals(self):
        sid, links = self.publish(reverse=True, props=3, extra='Q')
        self.assertEqual([x['edge_no'] for x in links], list(range(1,20)))
        self.assertEqual([x['evidence'] for x in links[-4:]],
                         [(sid,6,2,14),(sid,6,2,15),(sid,7,2,11),(sid,7,2,12)])
        self.assertEqual([x['relation_literal'] for x in links[-4:]], ['ElevatedInfo','BridgeInfo']*2)
        self.assertEqual([x['role'] for x in links[:4]], ['Master','Master_v2']*2)
        self.assertEqual([x['target'] for x in links[:2]], [(sid,6,2,0),(sid,7,2,0)])


    def test_t05_successors_and_free_reason(self):
        sid, links = self.publish()
        c = self.c
        self.assertEqual(c.query_donor_links(1, sid),
                         dict(revision=1, source_id=sid, state='unpublished', linked=0, unresolved=0, links=()))
        self.assertEqual(c.publish_donor_links(2, sid),
                         dict(revision=2, source_id=sid, state='unchanged', linked=14, unresolved=0))
        source = c.import_source(RAW, PROVENANCE, 2)['source_id']
        pid = c.query_revision(3)['definitions'][0]['property_id']
        context = {k: dict(state='known', literal=v) for k,v in
                   [('ai','SyntheticAI'),('family','Roads'),('elevation','Ground')]}
        c.register_claims(3, [synthetic_claim(pid, source, context)])
        action = dict(action='correct_metadata', property_id=pid,
                      changes=dict(translation='Descripción'), evidence=[evidence(source)])
        c.publish_semantic_revision(4, [action], 'AIN/donor-links/v1/'+sid)
        with CatalogV3(self.path) as reopened:
            for rev in range(2,6):
                self.assertEqual(reopened.query_donor_links(rev, sid)['links'], links)
                self.assertEqual(reopened.db.execute(
                    'SELECT count(*) FROM dict_donor_edge WHERE rev=?', (rev,)).fetchone(), (14,))

    def test_t06_isolation_and_stale_retry(self):
        sid, links = self.publish(target='R')
        c = self.c
        second = c.import_source(sample(master=(('07','P'),('08','R'))), ZIP, 2)['source_id']
        with self.assertRaises(ValueError):
            c.publish_donor_links(2, sid)
        with self.assertRaises(KeyError):
            c.query_donor_links(2, second)
        self.assertEqual(c.publish_donor_links(3, second),
                         dict(revision=4, source_id=second, state='new', linked=12, unresolved=2))
        self.assertEqual(c.query_donor_links(4, second)['links'][0]['edge_no'], 15)
        self.assertEqual(c.query_donor_links('latest', sid)['links'], links)
        self.assertEqual(links[0]['reason'], 'missing_target')

    def test_t06_boundary(self):
        c = self.c
        sid = c.import_source(RAW, PROVENANCE, 0)['source_id']
        for arg in (True, 1.0, 0, -1, '1', None):
            with self.assertRaises(ValueError):
                c.query_donor_links(arg, sid)
            with self.assertRaises(ValueError):
                c.publish_donor_links(arg, sid)
        for arg in (sid, '', None, 2):
            with self.assertRaises(ValueError):
                c.query_donor_links(1, arg)
        with self.assertRaises(KeyError):
            c.query_donor_links(1, 'foreign')
        with self.assertRaises(ValueError):
            c.publish_donor_links(1, 'foreign')
        with self.assertRaises(KeyError):
            c.query_donor_links(2, sid)
        with self.assertRaises(ValueError):
            c.publish_donor_links(1, sid)


    def rejected(self, rev, sid):
        self.c.db.commit()
        before = list(self.c.db.iterdump())
        with self.assertRaises(ValueError):
            self.c.query_donor_links(rev, sid)
        with self.assertRaises(ValueError):
            self.c.publish_donor_links(rev, sid)
        with CatalogV3(self.path) as reopened:
            self.assertEqual(list(reopened.db.iterdump()), before)

    def test_t06_evidence_before_and_after(self):
        c = self.c
        sid = c.import_source(sample(), ZIP, 0)['source_id']
        for rev in (1,2):
            c.db.execute("UPDATE dict_occurrence SET literal='3' WHERE member_no=4 AND record_no=2 AND ordinal=4")
            self.rejected(rev, sid)
            c.db.execute("UPDATE dict_occurrence SET literal='03' WHERE member_no=4 AND record_no=2 AND ordinal=4")
            if rev == 1:
                c.db.commit()
                c.publish_donor_links(1, sid)

    def test_t06_tampering(self):
        sid, _ = self.publish()
        db = self.c.db
        for change in ("from_record_no=1", "evidence_record_no=3", "evidence_ordinal=12",
                       "raw_reference='q'", "to_record_no=2", "edge_no=15"):
            with self.subTest(change=change):
                db.execute('UPDATE dict_donor_edge SET '+change+' WHERE edge_no=1')
                self.rejected(2, sid)
                db.execute("UPDATE dict_donor_edge SET from_record_no=2,evidence_record_no=2,"
                           "evidence_ordinal=11,raw_reference='Q',to_record_no=3,edge_no=1 WHERE edge_no IN (1,15)")
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute('UPDATE dict_donor_edge SET to_ordinal=NULL WHERE edge_no=1')
        db.execute('DELETE FROM dict_donor_edge WHERE edge_no=4')
        self.rejected(2, sid)
        db.execute('DELETE FROM dict_donor_edge')
        self.rejected(2, sid)

    def test_t06_cross_zip_and_lost_copy(self):
        sid, _ = self.publish()
        other = self.c.import_source(sample(extra='P'), ZIP, 2)['source_id']
        self.c.db.execute('UPDATE dict_donor_edge SET to_source_id=? WHERE rev=3 AND edge_no=1', (other,))
        self.rejected(3, sid)
        self.c.db.execute('DELETE FROM dict_donor_edge WHERE rev=3')
        self.rejected(3, sid)
        self.assertEqual(self.c.query_donor_links(2, sid)['linked'], 14)

    def test_t06_partial_failure(self):
        c = self.c
        sid = c.import_source(sample(), ZIP, 0)['source_id']
        before = list(c.db.iterdump())
        c.db.execute("""CREATE TEMP TRIGGER injected AFTER INSERT ON dict_donor_edge
                    WHEN NEW.edge_no=5 BEGIN SELECT RAISE(ABORT,'partial'); END""")
        with self.assertRaisesRegex(sqlite3.IntegrityError, 'partial'):
            c.publish_donor_links(1, sid)
        with CatalogV3(self.path) as reopened:
            self.assertEqual(list(reopened.db.iterdump()), before)


    def test_t06_ignored_write_is_not_success(self):
        sid = self.c.import_source(sample(), ZIP, 0)['source_id']
        self.c.db.execute("""CREATE TEMP TRIGGER ignored BEFORE INSERT ON dict_donor_edge
                         WHEN NEW.edge_no=2 BEGIN SELECT RAISE(IGNORE); END""")
        self.rejected_publication(sid)

    def rejected_publication(self, sid):
        with self.assertRaises(ValueError):
            self.c.publish_donor_links(1, sid)
        self.assertEqual(self.c.db.execute('SELECT max(rev) FROM dict_revision').fetchone(), (1,))

    def test_t06_inconsistent_provenance(self):
        sid = self.c.import_source(sample(), ZIP, 0)['source_id']
        text = json.dumps(PROVENANCE, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
        self.c.db.execute('UPDATE dict_source SET provenance_json=?,provenance_sha256=?',
                          (text, hashlib.sha256(text.encode()).hexdigest()))
        self.rejected(1, sid)

    def test_t06_incomplete_successor(self):
        first, _ = self.publish()
        c = self.c
        second = c.import_source(sample(extra='P'), ZIP, 2)['source_id']
        c.db.execute("""CREATE TEMP TRIGGER lost BEFORE INSERT ON dict_donor_edge
                     WHEN NEW.edge_no=2 BEGIN SELECT RAISE(IGNORE); END""")
        before = list(c.db.iterdump())
        for method, args in [(c.publish_donor_links, (3, second)),
                             (c.import_source, (RAW, PROVENANCE, 3))]:
            with self.subTest(method=method.__name__), self.assertRaises(ValueError):
                method(*args)
            self.assertEqual(list(c.db.iterdump()), before)
        c.db.execute('DROP TRIGGER lost')
        c.db.execute("""CREATE TEMP TRIGGER changed AFTER INSERT ON dict_donor_edge
                     WHEN NEW.edge_no=15 BEGIN UPDATE dict_donor_edge SET raw_reference='bad'
                     WHERE rev=NEW.rev AND edge_no=15; END""")
        with self.assertRaises(ValueError):
            c.publish_donor_links(3, second)
        self.assertEqual(list(c.db.iterdump()), before)
        self.assertEqual(c.query_donor_links('latest', first)['linked'], 14)
