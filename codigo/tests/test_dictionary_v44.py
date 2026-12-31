"""T07–T08 through the ratified CatalogV3 seams; strictly synthetic."""
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from ain import dictionary_zip
from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import RAW, PROVENANCE
from test_dictionary_v31 import locator, synthetic_claim
from test_dictionary_v32 import CONTEXT
from test_dictionary_v42 import ZIP, WIDTH, HEAD, HASHES, LIST, archive


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def fixture():
    data = {}
    for name, width in WIDTH.items():
        row = ['0', 'false', 'None', 'None', '', '2', '2'] + ['']*(width-7)
        raw = ('\t'.join(row)+'\r\n').encode()
        data[name] = HEAD[name]+b'\r\n'+raw*2
    data[LIST] = b'0\n'
    return archive(data)


class DonorClaims(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)/'synthetic.db'
        self.enterContext(patch.dict(dictionary_zip.HEADERS, HASHES, clear=True))
        self.c = self.enterContext(CatalogV3(self.path))
        self.src = self.c.import_source(RAW, PROVENANCE, 0)['source_id']
        self.pid = self.c.query_revision(1)['definitions'][0]['property_id']
        self.zip = self.c.import_source(fixture(), ZIP, 1)['source_id']
        self.rev = 2

    def declaration(self, prefix, value):
        raw = ('heading\t'+prefix+canonical(value)+'\n').encode()
        result = self.c.import_source(raw, PROVENANCE, self.rev)
        self.rev = result['revision']
        return locator(result['source_id'])

    def original(self, ordinal=1, state='known', kind='int', value='0',
                 raw='0', member=1, record=2, unit=None):
        donor = dict(source_id=self.zip, member_no=member, record_no=record, ordinal=ordinal)
        root = locator(self.src)
        declaration = dict(property_id=self.pid, context=CONTEXT, donor=donor,
                           header=dict(donor, record_no=1), original=root, value_state=state,
                           value_type=kind, value_text=value, native_unit=unit, raw_reference=raw)
        mapping = self.declaration('AIN/donor-map/v1: ', declaration)
        claim = dict(synthetic_claim(self.pid,self.src,CONTEXT), role='donor_original',
                     value_state=state, value_type=kind, value_text=value, native_unit=unit,
                     anchor=None, conversion=None,
                     evidence=[dict(root,purpose='original',note='native_unit: '+unit if unit else 'root'),
                               dict(donor,purpose='donor',note='physical token'),
                               dict(mapping,purpose='identity',note='mapping identity'),
                               dict(mapping,purpose='context',note='mapping context')])
        return claim

    def publish(self, claims):
        self.rev = self.c.register_donor_claims(self.rev, claims)
        return self.rev

    def query(self, rev='latest'):
        return self.c.query_donor_claims(rev,self.pid,CONTEXT)['claims']

    def test_t07_a_typed_literal(self):
        claims = [self.original(*args) for args in
                  [(1,'known','int','0','0'), (2,'known','bool','false','false'),
                   (3,'native_none',None,None,'None'), (4,'known','text','None','None')]]
        previous = self.rev
        before = self.c.db.execute('SELECT raw_bytes FROM dict_source WHERE source_id=?',(self.zip,)).fetchone()
        self.assertEqual(self.publish(claims),previous+1)
        self.assertEqual([(x['role'],x['value_state'],x['value_type'],x['value_text'],x['anchor'])
                          for x in self.query()],
                         [('donor_original','known','int','0',None),
                          ('donor_original','known','bool','false',None),
                          ('donor_original','native_none',None,None,None),
                          ('donor_original','known','text','None',None)])
        self.assertEqual(self.query(previous),())
        self.assertEqual(self.c.db.execute('SELECT raw_bytes FROM dict_source WHERE source_id=?',(self.zip,)).fetchone(),before)
        self.assertEqual(self.c.db.execute('SELECT count(*) FROM assets').fetchone(),(0,))

    def adaptation(self, original, anchor, value='0.50', kind='decimal', conversion=None, authorization='fixture authorization'):
        proposal = {k:original[k] for k in ('availability','applicability','value_state','value_type',
                    'value_text','native_unit','verification','effect_state','effect_text','observation','reason')}
        proposal.update(value_type=kind,value_text=value,reason='Synthetic proposal')
        metric = 'converted' if conversion else 'pending'
        declaration = dict(anchor=anchor,property_id=self.pid,context=CONTEXT,proposal=proposal,
                           metric_state=metric,conversion=conversion,authorization=authorization)
        loc = self.declaration('AIN/adaptation/v1: ',declaration)
        return dict(original, **proposal, role='adaptation', anchor=anchor, conversion=conversion,
                    metric_state=metric,evidence=[*original['evidence'],dict(loc,purpose='adaptation',note='proposal')])

    def test_t08_a_exact_anchor_and_multiplicity(self):
        original=self.original(6,'known','int','2','2',unit='fixture-unit')
        rev=self.publish([original,original])
        anchor=dict(revision=rev,claim_no=2)
        before=self.query(rev)
        a=self.adaptation(original,anchor)
        b=self.adaptation(original,anchor,value='-2',kind='int')
        self.publish([a,b])
        after=self.query()
        self.assertEqual(after[:2],before)
        self.assertEqual([(x['claim_no'],x['anchor'],x['value_text']) for x in after[2:]],
                         [(3,anchor,'0.50'),(4,anchor,'-2')])
        self.assertEqual(json.loads(after[2]['evidence'][1]['note']),
                         dict(version=1,kind='donor_original_anchor',anchor=anchor,note='physical token'))
        self.assertEqual(self.query(rev),before)

    def test_t08_d_trigger_rollback(self):
        original=self.original()
        self.publish([original])
        self.c.db.execute("""CREATE TEMP TRIGGER omit_claim BEFORE INSERT ON dict_claim
            WHEN NEW.role='donor_original' AND NEW.claim_no=2 BEGIN SELECT RAISE(IGNORE); END""")
        before=list(self.c.db.iterdump())
        with self.assertRaises((ValueError,sqlite3.IntegrityError)):
            self.publish([original])
        self.assertEqual(list(self.c.db.iterdump()),before)
        self.c.db.execute('DROP TRIGGER omit_claim')
        self.c.db.execute("""CREATE TEMP TRIGGER rewrite_claim AFTER INSERT ON dict_claim
            WHEN NEW.claim_no=2 BEGIN UPDATE dict_claim SET reason='changed'
            WHERE rev=NEW.rev AND claim_no=NEW.claim_no; END""")
        with self.assertRaises(ValueError):
            self.publish([original])
        self.assertEqual(list(self.c.db.iterdump()),before)

        self.c.db.execute('DROP TRIGGER rewrite_claim')
        self.c.db.execute("""CREATE TEMP TRIGGER extra_revision AFTER INSERT ON dict_claim
            WHEN NEW.claim_no=2 BEGIN INSERT INTO dict_revision VALUES(NEW.rev+1,NEW.rev,'fake','fake'); END""")
        with self.assertRaises(ValueError):
            self.publish([original])
        self.assertEqual(list(self.c.db.iterdump()),before)

    def test_t08_d_missing_copied_evidence(self):
        original=self.original()
        self.publish([original])
        self.c.db.execute("""CREATE TEMP TRIGGER omit_copy BEFORE INSERT ON dict_claim_evidence
            WHEN NEW.claim_no=1 AND NEW.evidence_no=2 BEGIN SELECT RAISE(IGNORE); END""")
        before=list(self.c.db.iterdump())
        with self.assertRaises(ValueError):
            self.publish([original])
        self.assertEqual(list(self.c.db.iterdump()),before)

    def rejected(self, claims, error=ValueError):
        before=list(self.c.db.iterdump())
        with self.assertRaises(error):
            self.c.register_donor_claims(self.rev,claims)
        self.assertEqual(list(self.c.db.iterdump()),before)

    def test_t07_b_empty_pending_and_invalid_mapping(self):
        empty=self.original(5,'known','text','','')
        pending=self.original(5,'pending',None,None,'')
        self.rejected([dict(empty,evidence=empty['evidence'][:2])])
        self.rejected([self.original(1,'known','int','0','0',record=1)])
        self.rejected([self.original(1,'known','int','0','0',member=7)])
        self.publish([empty,pending])
        self.assertEqual([(c['availability'],c['value_state'],c['value_text']) for c in self.query()],
                         [('present','known',''),('present','pending',None)])

    def test_t07_c_multiplicity_masters_and_incompatible_context(self):
        a=self.original(member=1,record=2)
        b=self.original(member=2,record=3)
        self.rejected([dict(a,context=dict(CONTEXT,ai=dict(state='known',literal='Different')))])
        self.rejected([dict(a,property_id='unknown')], KeyError)
        self.rejected([dict(a,value_text='00')])
        duplicate=self.original(member=1,record=3)
        self.publish([a,b,duplicate,a])
        self.assertEqual([(c['evidence'][1]['member_no'],c['evidence'][1]['record_no']) for c in self.query()],[(1,2),(2,3),(1,3),(1,2)])

    def test_t07_d_atomic_axes_and_old_boundary(self):
        a=self.original()
        for change in (dict(native_unit='unproven'),dict(verification='verified'),
                       dict(effect_state='observed_effect',effect_text='unproven'),
                       dict(value_state='absent',value_type=None,value_text=None,availability='field_absent')):
            self.rejected([a,dict(a,**change)])
        old={k:v for k,v in a.items() if k not in ('anchor','conversion')}
        with self.assertRaises(ValueError):
            self.c.register_claims(self.rev,[old])
        past=self.rev
        self.publish([a])
        with self.assertRaises(ValueError):
            self.c.register_donor_claims(past,[a])
        self.assertEqual(len(self.query()),1)
        self.assertEqual(self.c.query_claims(self.rev,self.pid,CONTEXT)['claims'][0]['role'],'donor_original')
        self.assertNotIn('anchor',self.c.query_claims(self.rev,self.pid,CONTEXT)['claims'][0])

    def test_t08_b_anchor_and_query_corruption(self):
        a=self.original()
        rev=self.publish([a,a])
        anchor=dict(revision=rev,claim_no=2)
        adaptation=self.adaptation(a,anchor)
        for invalid in (dict(revision=rev,claim_no=99),dict(revision=self.rev+1,claim_no=2),
                        dict(revision=rev,claim_no=1),dict(revision=rev,claim_no=True)):
            self.rejected([dict(adaptation,anchor=invalid)])
        self.rejected([dict(adaptation,evidence=adaptation['evidence'][:-1])])
        self.publish([adaptation])
        self.c.db.execute("UPDATE dict_claim_evidence SET note='corrupt' WHERE rev=? AND claim_no=2 AND purpose='donor'",(self.rev,))
        self.c.db.commit()
        with self.assertRaises(ValueError):
            self.query()
        self.assertEqual(len(self.query(rev)),2)

    def test_t08_c_exact_conversion(self):
        original=self.original(6,'known','int','2','2',unit='fixture-unit')
        anchor=dict(revision=self.publish([original]),claim_no=1)
        cases=[('0.50','decimal','3','2','0.75'),('-2','int','1','3','-2/3'),
               ('0','int','2','1','0'),('9'*4600,'int','1','3','3'*4600)]
        adaptations=[]
        for value,kind,num,den,expected in cases:
            factor=dict(native_unit='fixture-unit',metric_unit='fixture-metric',factor_num=num,factor_den=den)
            loc=self.declaration('conversion: ',dict(property_id=self.pid,context=CONTEXT,**factor))
            adaptations.append(self.adaptation(original,anchor,value,kind,dict(factor,evidence=loc)))
        self.rejected([dict(adaptations[0],conversion=None)])
        self.rejected([dict(adaptations[0],conversion={'oops'})])
        factor=dict(adaptations[0]['conversion'],factor_num='7')
        self.rejected([self.adaptation(original,anchor,conversion=factor)])
        self.publish(adaptations+[self.adaptation(original,anchor)])
        self.assertEqual([x['metric_text'] for x in self.query()],[None,*[c[-1] for c in cases],None])
        self.assertEqual(self.query()[0]['value_text'],'2')

    def test_t08_d_retirement_and_reopen(self):
        original=self.original()
        anchor=dict(revision=self.publish([original]),claim_no=1)
        adaptation=self.adaptation(original,anchor)
        published=self.publish([adaptation])
        earlier=self.query(published)
        self.rev=self.c.publish_semantic_revision(self.rev,[dict(action='withdraw',property_id=self.pid,
            evidence=[original['evidence'][0]])],'synthetic retirement')['revision']
        with CatalogV3(self.path) as reopened:
            historical=reopened.query_donor_claims(published,self.pid,CONTEXT)['claims']
            current=reopened.query_donor_claims('latest',self.pid,CONTEXT)['claims']
            self.assertEqual(historical,earlier)
            self.assertEqual(current,tuple(dict(c,lifecycle='withdrawn') for c in earlier))
        self.rejected([adaptation],KeyError)
        self.rejected([original],KeyError)

    def test_t08_d_trigger_changes_historical_context(self):
        other=dict(CONTEXT,ai=dict(state='known',literal='OtherAI'))
        self.rev=self.c.register_claims(self.rev,[synthetic_claim(self.pid,self.src,other)])
        original=self.original()
        self.publish([original])
        self.c.db.execute("""CREATE TEMP TRIGGER mutate_context AFTER INSERT ON dict_claim
            WHEN NEW.claim_no=3 BEGIN UPDATE dict_context SET ai_literal='mutated' WHERE context_id=1; END""")
        before=list(self.c.db.iterdump())
        with self.assertRaises(ValueError):
            self.publish([original])
        self.assertEqual(list(self.c.db.iterdump()),before)

    def test_t08_b_current_original_binding(self):
        a=self.original()
        rev=self.publish([a])
        self.c.db.execute("""UPDATE dict_occurrence_binding SET property_id=NULL,binding_state='ambiguous'
            WHERE rev=? AND source_id=? AND record_no=1 AND ordinal=0""",(rev,self.src))
        self.c.db.commit()
        with self.assertRaises(ValueError):
            self.query()

    def test_t08_d_source_tamper_rolls_back(self):
        a=self.original()
        self.publish([a])
        self.c.db.execute("""CREATE TEMP TRIGGER mutate_source AFTER INSERT ON dict_claim
            WHEN NEW.claim_no=2 BEGIN UPDATE dict_source SET raw_bytes=x'00'
            WHERE source_kind='donor_export'; END""")
        self.rejected([a])

    def test_t07_d_malformed_evidence_purpose(self):
        a=self.original()
        self.rejected([dict(a,evidence=[dict(a['evidence'][0],purpose=[]),*a['evidence'][1:]])])

    def test_t08_b_invalid_authorization_wrong_role_and_lost_copy(self):
        self.rev=self.c.register_claims(self.rev,[synthetic_claim(self.pid,self.src,CONTEXT)])
        a=self.original()
        rev=self.publish([a])
        wrong=self.adaptation(a,dict(revision=rev,claim_no=1))
        self.rejected([wrong])
        anchor=dict(revision=rev,claim_no=2)
        self.rejected([self.adaptation(a,anchor,authorization='')])
        self.publish([self.adaptation(a,anchor)])
        self.c.db.execute('DELETE FROM dict_claim_evidence WHERE rev=? AND claim_no=2',(self.rev,))
        self.c.db.execute('DELETE FROM dict_claim WHERE rev=? AND claim_no=2',(self.rev,))
        self.c.db.commit()
        with self.assertRaises(ValueError):
            self.query()

    def test_t08_d_preserve_populated_edges_and_evidence(self):
        from test_dictionary_v43 import sample, HASHES as LINKS_HASHES
        with patch.dict(dictionary_zip.HEADERS,LINKS_HASHES,clear=True):
            sid=self.c.import_source(sample(),ZIP,self.rev)['source_id']
            self.rev+=1
            self.c.publish_donor_links(self.rev,sid)
            self.rev+=1
            edges=self.c.query_donor_links(self.rev,sid)['links']
        a=self.original()
        self.publish([a])
        with patch.dict(dictionary_zip.HEADERS,LINKS_HASHES,clear=True):
            self.assertEqual(self.c.query_donor_links(self.rev,sid)['links'],edges)
        self.c.db.execute("""CREATE TEMP TRIGGER mutate_evidence AFTER INSERT ON dict_claim_evidence
            WHEN NEW.claim_no=2 BEGIN UPDATE dict_claim_evidence SET note='changed'
            WHERE rev=NEW.rev AND claim_no=NEW.claim_no AND evidence_no=NEW.evidence_no; END""")
        self.rejected([a])

    def test_t07_c_future_source_and_other_pid(self):
        a=self.original()
        self.rejected([dict(a,evidence=[dict(a['evidence'][0],source_id='future-source'),*a['evidence'][1:]])])
        other=self.c.import_source(b'property\tRoad\tOther\tOther property\n',PROVENANCE,self.rev)
        self.rev=other['revision']
        pid=next(d['property_id'] for d in self.c.query_revision(self.rev)['definitions'] if d['property_id']!=self.pid)
        self.rejected([dict(a,property_id=pid)])
