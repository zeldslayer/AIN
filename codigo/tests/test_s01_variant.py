import unittest
from ain import domain as d


class VariantContractTests(unittest.TestCase):
    def test_explicit_independent_descriptor(self):
        variant = d.Datum('conocido', 'tramo-A')
        elevation = d.Datum('conocido', 'Elevated')
        descriptor = d.VariantDescriptor(variant, elevation)
        self.assertEqual((descriptor.variant, descriptor.elevation), (variant, elevation))

    def test_road_only_declared_levels(self):
        rev = d.Revision('AS-1', 2, d.Candidate('Roads', 'Bridge-name', 'fixture'))
        ground = d.VariantDescriptor(d.Datum('conocido', 'v1'), d.Datum('conocido', 'Ground'))
        bridge = d.VariantDescriptor(d.Datum('conocido', 'v2'), d.Datum('conocido', 'Bridge'))
        self.assertEqual(d.VariantDeclarations(rev, (ground,)).descriptors, (ground,))
        declared = d.VariantDeclarations(rev, (ground, bridge))
        self.assertEqual(declared.descriptors, (ground, bridge))
        self.assertIs(declared.revision, rev)
        self.assertEqual(d.VariantDeclarations(rev, ()).descriptors, ())

    def test_auxiliary_unknown_and_explicit_levels_no_inference(self):
        rev = d.Revision('AS-2', 1, d.Candidate('Auxiliary Networks', 'Ground-name', 'fixture'))
        unknown = d.VariantDescriptor(d.Datum('conocido', 'edge'), d.Datum('desconocido', reason='sin fuente'))
        literal = d.VariantDescriptor(d.Datum('conocido', 'edge'), d.Datum('conocido', 'nivel observado'))
        self.assertEqual(d.VariantDeclarations(rev, (unknown,)).descriptors[0].elevation, unknown.elevation)
        self.assertEqual(d.VariantDeclarations(rev, (literal,)).descriptors[0].elevation, literal.elevation)
        self.assertEqual(rev.candidate.division, 'Auxiliary Networks')
        self.assertEqual(d.VariantDeclarations(rev, ()).descriptors, ())

    def test_descriptor_rejects_implicit_or_untyped_inputs(self):
        known = d.Datum('conocido', 'v')
        for bad in (None, 'Ground', d.Datum('conocido', 0), d.Datum('conocido', ''), d.Datum('conocido', 'valid', reason=[]), d.Datum('pendiente', reason='fixture', candidate=['Ground'])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                d.VariantDescriptor(known, bad)
        with self.assertRaises(ValueError):
            d.VariantDescriptor('v', known)

    def test_collection_requires_explicit_revision_and_immutable_descriptors(self):
        rev = d.Revision('AS-3', 1, d.Candidate('Roads', 'r', 'fixture'))
        for invalid in (None, [], ('Ground',)):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                d.VariantDeclarations(rev, invalid)
        with self.assertRaises(ValueError):
            d.VariantDeclarations(rev.candidate, ())

    def test_no_reclassification_or_payload_changes(self):
        descriptor = d.VariantDescriptor(d.Datum('conocido', 'v'), d.Datum('conocido', 'Tunnel'))
        for division in ('Roads', 'Auxiliary Networks', 'Props', 'Decals'):
            kwargs = {}
            if division == 'Roads':
                kwargs = dict(family=d.Datum('conocido', 'Roads', reason='fixture'),
                              family_reference='fixture-ref', ai=d.Datum('conocido', 'RoadAI'),
                              shader=d.Datum('conocido', 'shader-fixture'),
                              geometry={'ground': {'marker': 'fixture-no-inferencia'}},
                              observations=(d.AIObservation('prefab-fixture', d.Datum('conocido', 'RoadAI'),
                                  d.Source('ref','title','edition','loc','scope','2026-12-28')),))
            candidate = d.Candidate(division, 'name', 'fixture', **kwargs)
            rev = d.Revision('AS-4', 3, candidate)
            before = d.json_text(candidate.payload())
            self.assertEqual(d.VariantDeclarations(rev, ()).descriptors, ())
            if division in ('Props', 'Decals'):
                with self.assertRaises(ValueError):
                    d.VariantDeclarations(rev, (descriptor,))
            else:
                d.VariantDeclarations(rev, (descriptor,))
            self.assertEqual(d.json_text(candidate.payload()), before)
            self.assertEqual((rev.as_id, rev.revision, rev.production_state), ('AS-4', 3, 'Propuesto'))

    def test_auxiliary_cannot_declare_two_distinct_known_levels(self):
        rev = d.Revision('AS-5', 1, d.Candidate('Auxiliary Networks', 'a', 'fixture'))
        a = d.VariantDescriptor(d.Datum('conocido', 'a'), d.Datum('conocido', 'first'))
        b = d.VariantDescriptor(d.Datum('conocido', 'b'), d.Datum('conocido', 'second'))
        same = d.VariantDescriptor(d.Datum('conocido', 'b'), d.Datum('conocido', 'first'))
        self.assertEqual(d.VariantDeclarations(rev, (a, same)).descriptors, (a, same))
        with self.assertRaises(ValueError):
            d.VariantDeclarations(rev, (a, b))
