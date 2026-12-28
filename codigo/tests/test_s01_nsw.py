import unittest
from ain import domain as d


class VariantStateTests(unittest.TestCase):
    def test_all_sixteen_independent_state_pairs(self):
        variants = (d.Datum('conocido', 'v1'), d.Datum('desconocido', reason='sin fuente'),
                    d.Datum('no aplicable', reason='fuera de contexto'),
                    d.Datum('pendiente', reason='sin decisión', candidate='v2'))
        elevations = (d.Datum('conocido', 'Bridge'), d.Datum('desconocido', reason='sin fuente'),
                      d.Datum('no aplicable', reason='fuera de contexto'),
                      d.Datum('pendiente', reason='por verificar', candidate='Tunnel'))
        rev = d.Revision('AS-41', 4, d.Candidate('Roads', 'Slope', 'fixture'))
        for variant in variants:
            for elevation in elevations:
                with self.subTest(variant=variant.state, elevation=elevation.state):
                    item = d.VariantDescriptor(variant, elevation)
                    declared = d.VariantDeclarations(rev, (item,))
                    self.assertEqual((declared.descriptors[0].variant, declared.descriptors[0].elevation),
                                     (variant, elevation))
        self.assertEqual(d.VariantDeclarations(rev, ()).descriptors, ())

    def test_pending_without_candidate_and_reject_malformed_literals(self):
        pending = d.Datum('pendiente', reason='sin propuesta')
        self.assertEqual(d.VariantDescriptor(pending, pending).variant, pending)
        known = d.Datum('conocido', 'v')
        omitted = d.Candidate('Roads', 'legacy', 'fixture').family
        for bad in (omitted, d.Datum('conocido'), d.Datum('conocido', False),
                    d.Datum('conocido', ' '), d.Datum('pendiente', reason='r', candidate=0),
                    d.Datum('pendiente', reason='r', candidate=' ')):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                d.VariantDescriptor(bad, known)
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                d.VariantDescriptor(known, bad)


class NSWContractTests(unittest.TestCase):
    def setUp(self):
        self.rev = d.Revision('AS-42', 7, d.Candidate('Roads', 'W-Bridge', 'fixture',
                              width=d.Datum('conocido', '8'), regions=('PE', 'JP')))

    def test_same_design_distinct_contexts_without_identity_or_classification_changes(self):
        before = d.json_text(self.rev.candidate.payload())
        narrow = d.NSWApplicability(self.rev, 'PE/local/rule-1', 'applicable', d.Datum('conocido', 'N'))
        wide = d.NSWApplicability(self.rev, 'JP/local/rule-2', 'applicable', d.Datum('conocido', 'W'))
        standard = d.NSWApplicability(self.rev, 'PE/arterial/rule-3', 'applicable', d.Datum('conocido', 'S'))
        self.assertEqual([item.classification.value for item in (narrow, wide, standard)], ['N', 'W', 'S'])
        self.assertEqual([item.context_reference for item in (narrow, wide, standard)],
                         ['PE/local/rule-1', 'JP/local/rule-2', 'PE/arterial/rule-3'])
        for item in (narrow, wide, standard):
            self.assertIs(item.revision, self.rev)
            self.assertEqual(item.applicability, 'applicable')
        self.assertEqual(d.json_text(self.rev.candidate.payload()), before)
        self.assertEqual((self.rev.as_id, self.rev.revision, self.rev.production_state), ('AS-42', 7, 'Propuesto'))

    def test_context_and_revision_must_be_explicit(self):
        label = d.Datum('conocido', 'S')
        for context in (None, '', '  ', 1, ['PE']):
            with self.subTest(context=context), self.assertRaises(ValueError):
                d.NSWApplicability(self.rev, context, 'applicable', label)
        with self.assertRaises(ValueError):
            d.NSWApplicability(self.rev.candidate, 'rule', 'applicable', label)

    def test_only_nsw_literals_or_unresolved_explicit_datum(self):
        omitted = self.rev.candidate.family
        for bad in (omitted, None, 'N', d.Datum('conocido', 'Wide'), d.Datum('conocido', 'n'),
                    d.Datum('conocido', 8), d.Datum('conocido', 'N', reason=[]),
                    d.Datum('pendiente', reason='r', candidate='X'),
                    d.Datum('pendiente', reason='r', candidate=['N'])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                d.NSWApplicability(self.rev, 'rule', 'applicable', bad)
        for datum in (d.Datum('desconocido', reason='sin evidencia'),
                      d.Datum('pendiente', reason='por decidir'),
                      d.Datum('pendiente', reason='por decidir', candidate='W')):
            self.assertEqual(d.NSWApplicability(self.rev, 'rule', 'applicable', datum).classification, datum)

    def test_applicability_and_datum_are_distinct_and_consistent(self):
        known = d.Datum('conocido', 'S')
        unknown = d.Datum('desconocido', reason='sin evidencia')
        pending = d.Datum('pendiente', reason='por resolver', candidate='N')
        na = d.Datum('no aplicable', reason='contexto excluido')
        for applicability, datum in (('applicable', known), ('applicable', unknown),
                                     ('applicable', pending), ('unknown', unknown),
                                     ('unknown', pending), ('not_applicable', na)):
            with self.subTest(applicability=applicability, state=datum.state):
                item = d.NSWApplicability(self.rev, 'rule', applicability, datum)
                self.assertEqual((item.applicability, item.classification), (applicability, datum))
        for applicability, datum in (('bogus', unknown), (None, unknown), ('raw_only', unknown),
                                     ('unknown', known), ('unknown', na), ('applicable', na),
                                     ('not_applicable', known), ('not_applicable', unknown),
                                     ('not_applicable', pending)):
            with self.subTest(applicability=applicability, state=datum.state), self.assertRaises(ValueError):
                d.NSWApplicability(self.rev, 'rule', applicability, datum)

    def test_nonroad_does_not_claim_road_width_class(self):
        na = d.Datum('no aplicable', reason='fuera de política vial')
        unknown = d.Datum('desconocido', reason='sin evidencia')
        for division in ('Auxiliary Networks', 'Props', 'Decals'):
            rev = d.Revision('AS-43', 1, d.Candidate(division, 'W', 'fixture'))
            before = d.json_text(rev.candidate.payload())
            self.assertEqual(d.NSWApplicability(rev, 'rule', 'not_applicable', na).classification, na)
            self.assertEqual(d.NSWApplicability(rev, 'rule', 'unknown', unknown).classification, unknown)
            for applicability, datum in (('applicable', d.Datum('conocido', 'W')), ('applicable', unknown),
                                         ('unknown', d.Datum('pendiente', reason='r', candidate='N'))):
                with self.subTest(division=division, data=datum), self.assertRaises(ValueError):
                    d.NSWApplicability(rev, 'rule', applicability, datum)
            self.assertEqual(d.json_text(rev.candidate.payload()), before)
