"""Public V3-T08–T10: exact synthetic conversions."""
import json
import tempfile
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE
from test_dictionary_v31 import locator, synthetic_claim
from test_dictionary_v32 import CONTEXT


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


class DictionaryV34Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def seed(self, catalog, kind='decimal', value='0.50', num='3', den='2', **changes):
        source = catalog.import_source(b'property\tRoad\tWidth\tSynthetic\n', PROVENANCE, 0)['source_id']
        pid = catalog.query_revision(1)['definitions'][0]['property_id']
        declaration = dict(property_id=pid, context=CONTEXT, native_unit='fixture-unit',
                           metric_unit='fixture-metric', factor_num=num, factor_den=den)
        raw = ('heading\tconversion: '+canonical(declaration)+'\n').encode()
        support = catalog.import_source(raw, dict(PROVENANCE,name='factor.tsv'), 1)['source_id']
        claim = dict(synthetic_claim(pid,source,CONTEXT), value_type=kind, value_text=value,
                     native_unit='fixture-unit', verification='verified', effect_state='observed_effect',
                     effect_text='Synthetic effect', observation='Synthetic observation',
                     evidence=tuple(dict(locator(source),purpose=p,note='native_unit: fixture-unit' if p=='original' else p)
                                    for p in ('original','identity','context','observation','verification')))
        claim.update(changes)
        catalog.register_claims(2,[claim])
        action = dict(action='convert_dimension', **declaration, anchor=dict(revision=3,claim_no=1),
                      evidence=locator(support))
        return action

    def test_t08_exact_decimal_preserves_snapshot_and_evidence(self):
        with CatalogV3(self.path) as catalog:
            action = self.seed(catalog)
            before = catalog.query_semantic_revision(3)
            self.assertEqual(catalog.publish_semantic_revision(3,[action],'derive'),dict(revision=4,state='new'))
            after = catalog.query_semantic_revision(4)
            old, derived = after['claims']
            self.assertEqual(old,before['claims'][0])
            expected = dict(old,claim_no=2,reason='derive',metric_state='converted',
                            metric_unit='fixture-metric',metric_text='0.75',factor_num='3',factor_den='2')
            note = dict(version=1,anchor=action['anchor'],**{k:action[k] for k in
                      ('property_id','context','native_unit','metric_unit','factor_num','factor_den')})
            expected['evidence'] = (*old['evidence'],dict(action['evidence'],purpose='conversion',note=canonical(note)))
            self.assertEqual(derived,expected)
            for key in ('sources','occurrences','bindings','definitions'):
                self.assertEqual(after[key],before[key])
            self.assertEqual(catalog.query_semantic_revision(3),before)
            projection = catalog.query_claims(4,action['property_id'],CONTEXT)['claims']
            self.assertEqual(projection[1]['metric_state'],'converted')
            self.assertNotIn('metric_text',projection[1])
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision(4),after)
            self.assertEqual(catalog.query_semantic_revision(3),before)

    def test_t08_integer_negative_zero_recurring_and_finite(self):
        for kind,value,num,den,expected in (
                ('int','1','1','3','1/3'),('int','-2','1','3','-2/3'),
                ('decimal','-0.00','2','3','0'),('decimal','-12.50','4','5','-10'),
                ('int','3','1','8','0.375'),('int','8','3','2','12')):
            with self.subTest(value=value,num=num,den=den), CatalogV3(self.path) as catalog:
                action = self.seed(catalog,kind,value,num,den)
                catalog.publish_semantic_revision(3,[action],'derive')
                self.assertEqual(catalog.query_semantic_revision(4)['claims'][1]['metric_text'],expected)
            self.path.unlink()

    def test_t09_long_lexemes_and_distinct_factors(self):
        with CatalogV3(self.path) as catalog:
            value='9'*4600
            action=self.seed(catalog,'int',value,'0'*4400+'2','02')
            catalog.publish_semantic_revision(3,[action],'derive')
            first=catalog.query_semantic_revision(4)['claims'][1]
            self.assertEqual((first['metric_text'],first['factor_num'],first['factor_den']),
                             (value,action['factor_num'],'02'))
            changed=dict(action,factor_num='1',factor_den='3')
            raw=('heading\tconversion: '+canonical({k:changed[k] for k in
                   ('property_id','context','native_unit','metric_unit','factor_num','factor_den')})+'\n').encode()
            support=catalog.import_source(raw,dict(PROVENANCE,name='other.tsv'),4)['source_id']
            changed['evidence']=locator(support)
            catalog.publish_semantic_revision(5,[changed],'derive distinct')
            claims=catalog.query_semantic_revision(6)['claims']
            self.assertEqual(claims[1],first)
            self.assertEqual(claims[2]['metric_text'],'3'*4600)
            # A significant long factor also exercises the output digit limit.
            large=dict(action,factor_num='1'+'0'*4600,factor_den='1')
            raw=('heading\tconversion: '+canonical({k:large[k] for k in
                 ('property_id','context','native_unit','metric_unit','factor_num','factor_den')})+'\n').encode()
            support=catalog.import_source(raw,dict(PROVENANCE,name='large.tsv'),6)['source_id']
            large['evidence']=locator(support)
            catalog.publish_semantic_revision(7,[large],'large factor')
            self.assertEqual(catalog.query_semantic_revision(8)['claims'][3]['metric_text'],value+'0'*4600)

    def test_t10_invalid_factor_context_anchor_and_support(self):
        with CatalogV3(self.path) as catalog:
            action=self.seed(catalog)
            before=catalog.query_semantic_revision(3)
            invalid=[dict(action,factor_num=n) for n in ('0','-1','+1','1e2','١','',None,1)]
            invalid += [dict(action,factor_den=n) for n in ('0','-1','1.0',' ')]
            invalid += [dict(action,native_unit='wrong'),dict(action,metric_unit=' '),
                        dict(action,context=dict(CONTEXT,ai=dict(state='unknown',literal=None))),
                        dict(action,anchor=dict(revision=4,claim_no=1)),
                        dict(action,anchor=dict(revision=3,claim_no=True)),
                        dict(action,anchor=dict(revision=3,claim_no=99)),
                        dict(action,evidence=locator(action['evidence']['source_id'],99)),
                        dict(action,evidence=locator('not-visible-source')),
                        dict(action,evidence={k:before['claims'][0]['evidence'][0][k] for k in ('source_id','member_no','record_no','ordinal')})]
            invalid += [{k:v for k,v in action.items() if k!='factor_num'}]
            for bad in invalid:
                with self.subTest(bad=bad):
                    with self.assertRaises((ValueError,KeyError)):
                        catalog.publish_semantic_revision(3,[bad],'invalid')
                    self.assertEqual(catalog.query_semantic_revision('latest'),before)

    def test_t10_ineligible_value_and_unsupported_unit(self):
        for kind,value,extra in [('bool','true',{}),('text','1',{}),
                  (None,None,{'value_state':'native_none'}),('int','1',{'native_unit':None})]:
            with self.subTest(kind=kind,extra=extra), CatalogV3(self.path) as catalog:
                action=self.seed(catalog,kind,value,**extra)
                before=catalog.query_semantic_revision(3)
                with self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(3,[action],'invalid')
                self.assertEqual(catalog.query_semantic_revision('latest'),before)
            self.path.unlink()

    def test_t10_heading_mismatch_future_and_no_chaining(self):
        with CatalogV3(self.path) as catalog:
            action=self.seed(catalog)
            before=catalog.query_semantic_revision(3)
            for changed in (dict(action,factor_num='4'),dict(action,metric_unit='different')):
                with self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(3,[changed],'invalid')
                self.assertEqual(catalog.query_semantic_revision('latest'),before)
            catalog.publish_semantic_revision(3,[action],'derive')
            after=catalog.query_semantic_revision(4)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(4,[dict(action,anchor=dict(revision=4,claim_no=2))],'chain')
            self.assertEqual(catalog.query_semantic_revision('latest'),after)
            # A stale expected revision cannot publish even with an otherwise valid later heading.
            raw=('heading\tconversion: '+canonical({k:action[k] for k in
                  ('property_id','context','native_unit','metric_unit','factor_num','factor_den')})+'\nheading\tAdditional fixture\n').encode()
            future=catalog.import_source(raw,dict(PROVENANCE,name='future.tsv'),4)['source_id']
            newest=catalog.query_semantic_revision(5)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(4,[dict(action,evidence=locator(future))],'future')
            self.assertEqual(catalog.query_semantic_revision('latest'),newest)
