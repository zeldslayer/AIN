"""V3-T01–T02, synthetic public semantic revision boundary."""
import json
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import RAW, PROVENANCE


def locator(source, record=1, ordinal=0):
    return dict(source_id=source, member_no=1, record_no=record, ordinal=ordinal)


def evidence(source, purpose='original', record=1, ordinal=0):
    return dict(locator(source, record, ordinal), purpose=purpose, note='Synthetic rationale')


def synthetic_claim(pid, source, context):
    return dict(property_id=pid, context=context, role='definition',
                availability='present', applicability='unknown', value_state='known',
                value_type='text', value_text='Synthetic claim', native_unit=None,
                verification='hypothesis', effect_state='unknown', effect_text=None,
                observation=None, reason='Synthetic reason', metric_state='unknown',
                evidence=tuple(dict(locator(source), purpose=purpose, note='Synthetic '+purpose)
                               for purpose in ('original','context')))


class DictionaryV31Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def seed(self, catalog):
        source = catalog.import_source(RAW, PROVENANCE, 0)['source_id']
        pid = catalog.query_revision(1)['definitions'][0]['property_id']
        return source, pid

    def test_t01_metadata_revision_history_and_reopen(self):
        with CatalogV3(self.path) as catalog:
            source, pid = self.seed(catalog)
            prior = catalog.query_revision(1)
            before = catalog.query_semantic_revision(1)
            self.assertEqual(set(before), {'revision', 'reason', 'sources', 'members',
                                           'occurrences', 'definitions', 'bindings', 'claims'})
            self.assertEqual(before['reason'], 'synthetic import')
            self.assertEqual(before['definitions'], (dict(prior['definitions'][0],
                translation=None, interpretation=None, declared_type=None, note=None,
                trace=None, superseded_by_property_id=None),))
            self.assertEqual(before['bindings'], (dict(prior['bindings'][0], trace=None),))
            action = dict(action='correct_metadata', property_id=pid,
                          changes=dict(translation='Descripción', interpretation='curated',
                                       declared_type='text', note='original note'),
                          evidence=[evidence(source)])
            result = catalog.publish_semantic_revision(1, [action], 'literal reason')
            self.assertEqual(result, dict(revision=2, state='new'))
            after = catalog.query_semantic_revision('latest')
            expected_trace = dict(version=1, action='correct_metadata', reason='literal reason',
                                  note='original note', evidence=action['evidence'], selected_root=None)
            self.assertEqual(after['definitions'], (dict(prior['definitions'][0],
                translation='Descripción', interpretation='curated', declared_type='text',
                note=json.dumps(expected_trace, ensure_ascii=False, sort_keys=True, separators=(',', ':')),
                trace=expected_trace, superseded_by_property_id=None),))
            self.assertEqual(after['reason'], 'literal reason')
            for key in ('sources', 'members', 'occurrences', 'bindings', 'claims'):
                self.assertEqual(after[key], before[key])
            self.assertEqual(catalog.query_revision(1), prior)
            self.assertEqual(catalog.query_semantic_revision(1), before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision(2), after)
            self.assertEqual(catalog.query_semantic_revision(1), before)

    def selection_fixture(self, catalog):
        source, pid = self.seed(catalog)
        raw = (b'property\tRoad\tSyntheticWidth\tCorrected\toption A\toption B\n'
               b'heading\tAdditional synthetic support\n'
               b'property\tRoad\tSyntheticWidth\tOther conflict\n')
        selected = catalog.import_source(raw, dict(PROVENANCE, name='corrected.tsv'), 1)['source_id']
        action = dict(action='correct_metadata', property_id=pid,
                      changes=dict(native_description='Corrected', interpretation='new', declared_type='text'),
                      evidence=[evidence(source), evidence(selected, 'support'), evidence(selected, 'support', 2)],
                      selected_root=locator(selected))
        return selected, action

    def test_t01_real_description_selection_and_exact_replay(self):
        with CatalogV3(self.path) as catalog:
            selected, action = self.selection_fixture(catalog)
            pid = action['property_id']
            source = action['evidence'][0]['source_id']
            context = {axis: dict(state='known', literal=value) for axis, value in
                       (('ai','SyntheticAI'),('family','Roads'),('elevation','Ground'))}
            claim = synthetic_claim(pid, source, context)
            self.assertEqual(catalog.register_claims(2, [claim, dict(claim, value_text='Second claim')]), 3)
            before = catalog.query_semantic_revision(3)
            expected_claims = tuple(dict(c, claim_no=i, metric_unit=None, metric_text=None,
                                         factor_num=None, factor_den=None)
                                    for i,c in enumerate((claim,dict(claim,value_text='Second claim')),1))
            self.assertEqual(before['claims'], expected_claims)
            v2_before = catalog.query_claims(3,pid,context)
            self.assertEqual(catalog.publish_semantic_revision(3, [action], 'correction'),
                             dict(revision=4, state='new'))
            after = catalog.query_semantic_revision(4)
            pid = action['property_id']
            self.assertEqual(after['definitions'][0]['property_id'], pid)
            self.assertEqual(after['definitions'][0]['native_description'], 'Corrected')
            self.assertEqual(after['definitions'][0]['interpretation'], 'new')
            self.assertEqual(after['definitions'][0]['declared_type'], 'text')
            self.assertEqual(catalog.query_claims(4,pid,context)['claims'], v2_before['claims'])
            self.assertEqual(after['claims'], expected_claims)
            self.assertEqual([b for b in after['bindings'] if b['source_id']==source],
                             [b for b in before['bindings'] if b['source_id']==source])
            bindings = [b for b in after['bindings'] if b['source_id'] == selected]
            self.assertEqual([(b['record_no'], b['ordinal'], b['binding_state'], b['property_id'])
                              for b in bindings], [(1, 0, 'linked', pid), (1, 1, 'linked', pid),
                                                   (1, 2, 'linked', pid), (2, 0, 'not_applicable', None),
                                                   (3, 0, 'ambiguous', None)])
            trace = dict(version=1, action='correct_metadata', reason='correction',
                         note=None, evidence=action['evidence'], selected_root=action['selected_root'])
            for binding in bindings[:3]:
                self.assertEqual(binding['trace'], trace)
            self.assertEqual(after['definitions'][0]['trace'], trace)
            for key in ('sources', 'members', 'occurrences', 'claims'):
                self.assertEqual(after[key], before[key])
            self.assertEqual(catalog.query_semantic_revision(3), before)
            self.assertEqual(catalog.publish_semantic_revision(4, [action], 'correction'),
                             dict(revision=4, state='unchanged'))
            for changed in (
                dict(action, evidence=list(reversed(action['evidence']))),
                dict(action, evidence=[dict(action['evidence'][0], note='Changed'), *action['evidence'][1:]]),
                dict(action, changes=dict(action['changes'], note='Changed')),
                dict(action, changes=dict(action['changes'], interpretation='Changed')),
                dict(action, changes=dict(action['changes'], declared_type='Changed')),
            ):
                with self.subTest(changed=changed), self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(4, [changed], 'correction')
                self.assertEqual(catalog.query_semantic_revision('latest'), after)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(4, [action], 'different reason')
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(3, [action], 'correction')
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'), after)
            self.assertEqual(catalog.query_semantic_revision(3), before)
            self.assertEqual(catalog.query_claims(4,pid,context)['claims'], v2_before['claims'])

    def test_t02_invalid_actions_leave_snapshot_unchanged(self):
        with CatalogV3(self.path) as catalog:
            selected, action = self.selection_fixture(catalog)
            pid = action['property_id']
            before = catalog.query_semantic_revision(2)
            source = action['evidence'][0]['source_id']
            invalid = [
                dict(action, changes={'native_description': None}),
                dict(action, changes={'property_id': pid}),
                dict(action, changes={'native_literal': 'different'}),
                dict(action, changes={'entity': 'Lane'}),
                dict(action, changes={'note': {'version': 1}}),
                dict(action, changes={}),
                dict(action, evidence=[]),
                dict(action, evidence=[evidence(selected, 'original'), *action['evidence'][1:]]),
                dict(action, evidence=[evidence(selected, 'original', ordinal=1), *action['evidence'][1:]]),
                dict(action, evidence=action['evidence'][:2]),
                dict(action, evidence=action['evidence']+[evidence('future', 'support')]),
                dict(action, evidence=action['evidence']+[dict(evidence(source, 'support'), ordinal=True)]),
                dict(action, evidence=action['evidence']+[dict(evidence(source, 'support'), record_no=2**63)]),
                dict(action, evidence=action['evidence']+[dict(evidence(source, 'support'), note=' ')]),
                dict(action, selected_root=locator(selected, 3)),
                dict(action, selected_root=locator(source)),
                dict(action, selected_root=None),
                dict(action, selected_root=locator(selected, ordinal=1)),
                dict(action, action='withdraw'),
                {k:v for k,v in action.items() if k != 'selected_root'},
            ]
            for value in invalid:
                with self.subTest(value=value):
                    with self.assertRaises(ValueError):
                        catalog.publish_semantic_revision(2, [value], 'reason')
                    self.assertEqual(catalog.query_semantic_revision('latest'), before)
            for expected in (True, 0, 1, 3, 2.0, '2', 2**63):
                with self.subTest(expected=expected), self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(expected, [action], 'reason')
            for actions, reason in (([], 'reason'), ([action], ''), ([action], ' '),
                                    ([action], None), ([action, action], 'reason')):
                with self.subTest(actions=actions, reason=reason), self.assertRaises(ValueError):
                    catalog.publish_semantic_revision(2, actions, reason)
            with self.assertRaises(KeyError):
                catalog.publish_semantic_revision(2, [dict(action, property_id='missing')], 'reason')
            self.assertEqual(catalog.query_semantic_revision('latest'), before)
            with self.assertRaises(KeyError):
                catalog.query_semantic_revision(3)

    def test_t02_nullable_empty_omitted_and_exact_support_noop(self):
        with CatalogV3(self.path) as catalog:
            source, pid = self.seed(catalog)
            base = dict(action='correct_metadata', property_id=pid, evidence=[evidence(source)])
            a = dict(base, changes=dict(translation='', interpretation='first', note='keep'))
            self.assertEqual(catalog.publish_semantic_revision(1, [a], 'reason'), dict(revision=2, state='new'))
            self.assertEqual(catalog.publish_semantic_revision(2, [a], 'reason'), dict(revision=2, state='unchanged'))
            b = dict(base, changes=dict(interpretation=None))
            self.assertEqual(catalog.publish_semantic_revision(2, [b], 'reason'), dict(revision=3, state='new'))
            after = catalog.query_semantic_revision(3)['definitions'][0]
            self.assertEqual((after['translation'], after['interpretation'], after['trace']['note']), ('', None, 'keep'))
            c = dict(base, changes=dict(note=None))
            self.assertEqual(catalog.publish_semantic_revision(3, [c], 'reason'), dict(revision=4, state='new'))
            after = catalog.query_semantic_revision(4)['definitions'][0]
            self.assertIsNotNone(after['note'])
            self.assertIsNone(after['trace']['note'])
            self.assertEqual(catalog.publish_semantic_revision(4, [c], 'different'), dict(revision=5, state='new'))
            changed_support = dict(c, evidence=[dict(evidence(source), note='Different support')])
            self.assertEqual(catalog.publish_semantic_revision(5, [changed_support], 'different'), dict(revision=6, state='new'))
            self.assertEqual(catalog.publish_semantic_revision(6, [changed_support], 'different'), dict(revision=6, state='unchanged'))

    def test_t01_query_claims_exact_context_and_interleaving(self):
        with CatalogV3(self.path) as catalog:
            source, pid = self.seed(catalog)
            context = {axis: dict(state='known', literal=value) for axis,value in
                       (('ai','SyntheticAI'),('family','Roads'),('elevation','Ground'))}
            claim = synthetic_claim(pid, source, context)
            catalog.register_claims(1, [claim, dict(claim, value_text='another')])
            expected = tuple(dict(c, claim_no=i, metric_unit=None, metric_text=None, factor_num=None, factor_den=None)
                             for i,c in enumerate((claim,dict(claim,value_text='another')),1))
            self.assertEqual(len(expected), 2)
            self.assertEqual(catalog.query_semantic_revision(2)['claims'], expected)
            action = dict(action='correct_metadata', property_id=pid, changes={'note':''},
                          evidence=[evidence(source)])
            catalog.publish_semantic_revision(2, [action], 'note')
            found = catalog.query_semantic_revision(3, property_id=pid, context=context)
            self.assertEqual(found['claims'], expected)
            other = dict(context, elevation=dict(state='known', literal='Bridge'))
            self.assertEqual(catalog.query_semantic_revision(3, context=other)['claims'], ())
            self.assertEqual(catalog.query_semantic_revision(3, context=other)['definitions'], found['definitions'])
            for invalid in (True, 0, -1, 1.0, '1'):
                with self.assertRaises(ValueError):
                    catalog.query_semantic_revision(invalid)
            for missing in (4, 2**63, 2**80):
                with self.assertRaises(KeyError):
                    catalog.query_semantic_revision(missing)
            with self.assertRaises(KeyError):
                catalog.query_semantic_revision(3, property_id='missing')
            with self.assertRaises(ValueError):
                catalog.query_semantic_revision(3, context={'ai':context['ai']})
            self.assertEqual(catalog.query_claims(3, pid, context)['claims'],
                             catalog.query_claims(2, pid, context)['claims'])
            catalog.import_source(b'property\tLane\tOther\tNew literal\n',
                                  dict(PROVENANCE,name='other.tsv'), 3)
            catalog.register_claims(4, [claim])
            latest = catalog.query_semantic_revision(5, property_id=pid)
            self.assertEqual(latest['definitions'], found['definitions'])
            self.assertEqual(len(latest['sources']), 2)
            self.assertEqual(len(latest['claims']), 3)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision(3, property_id=pid, context=context), found)
            self.assertEqual(catalog.query_semantic_revision(5, property_id=pid), latest)

    def test_t02_mixed_batch_and_rollback(self):
        with CatalogV3(self.path) as catalog:
            source, pid = self.seed(catalog)
            other = catalog.import_source(b'property\tLane\tOther\tOther description\n',
                                          dict(PROVENANCE,name='other.tsv'), 1)['source_id']
            other_pid = next(d['property_id'] for d in catalog.query_revision(2)['definitions'] if d['property_id'] != pid)
            first = dict(action='correct_metadata', property_id=pid, changes={'translation':'first'}, evidence=[evidence(source)])
            second = dict(action='correct_metadata', property_id=other_pid, changes={'translation':'second'}, evidence=[evidence(other)])
            self.assertEqual(catalog.publish_semantic_revision(2,[first],'reason'), dict(revision=3,state='new'))
            before = catalog.query_semantic_revision(3)
            with self.assertRaises(ValueError):
                catalog.publish_semantic_revision(3,[first,dict(second,evidence=[evidence(source)])],'reason')
            self.assertEqual(catalog.query_semantic_revision('latest'), before)
            self.assertEqual(catalog.publish_semantic_revision(3,[first,second],'reason'), dict(revision=4,state='new'))
            after = catalog.query_semantic_revision(4)
            self.assertEqual(catalog.publish_semantic_revision(4,[first,second],'reason'), dict(revision=4,state='unchanged'))
            self.assertEqual(catalog.query_semantic_revision(3), before)
            self.assertEqual({d['property_id']:d['translation'] for d in after['definitions']}, {pid:'first',other_pid:'second'})
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'), after)

    def test_t02_commit_failure_preserves_public_snapshot(self):
        import sqlite3
        with CatalogV3(self.path) as catalog:
            source, pid = self.seed(catalog)
            before = catalog.query_semantic_revision(1)
            action = dict(action='correct_metadata', property_id=pid,
                          changes={'note':'synthetic'}, evidence=[evidence(source)])
            # Fault injection only; assertions observe the ratified public seam.
            def deny_commit(operation, arg1, arg2, database, trigger):
                if operation == sqlite3.SQLITE_TRANSACTION and arg1 == 'COMMIT':
                    return sqlite3.SQLITE_DENY
                return sqlite3.SQLITE_OK
            catalog.db.set_authorizer(deny_commit)
            try:
                with self.assertRaises(sqlite3.DatabaseError):
                    catalog.publish_semantic_revision(1, [action], 'reason')
            finally:
                catalog.db.set_authorizer(None)
            self.assertEqual(catalog.query_semantic_revision('latest'), before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_semantic_revision('latest'), before)
            self.assertEqual(catalog.publish_semantic_revision(1, [action], 'reason'),
                             dict(revision=2, state='new'))
