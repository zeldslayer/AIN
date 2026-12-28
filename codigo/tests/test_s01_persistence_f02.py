from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from ain.catalog import Catalog
from ain.domain import AIObservation, Candidate, Datum
from ain.evidence import Source


class PersistenceF02Tests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'f02.sqlite3'

    def test_explicit_edit_of_absent_datum_roundtrips(self):
        with Catalog(self.path) as catalog:
            original = catalog.create(Candidate('Roads', 'fixture', 'synthetic'))
            for field, literal in (('ai', 'RoadAI'), ('shader', 'Basic')):
                current = catalog.get(original.as_id)
                datum = replace(getattr(current.candidate, field), state='conocido', value=literal, reason='explicit')
                edited = replace(current.candidate, **{field: datum})
                saved = catalog.confirm(current.as_id, current.revision, edited)
                self.assertEqual(saved.revision, current.revision + 1)
                self.assertEqual(getattr(saved.candidate, field), Datum('conocido', literal, 'explicit'))
                self.assertFalse(saved.candidate.classification_field_absent(field))
            self.assertEqual(catalog.get(original.as_id, 1), original)
        with Catalog(self.path) as catalog:
            saved = catalog.get(original.as_id)
            self.assertEqual(saved.candidate.ai.value, 'RoadAI')
            self.assertEqual(saved.candidate.shader.value, 'Basic')

    def test_create_with_explicit_family_edit_is_readable(self):
        draft = Candidate('Roads', 'fixture', 'synthetic')
        changed = replace(draft, family=replace(draft.family, state='conocido',
                          value='Roads', reason='explicit'), family_reference='fixture:class')
        with Catalog(self.path) as catalog:
            saved = catalog.create(changed)
            self.assertEqual(saved.candidate.family, Datum('conocido', 'Roads', 'explicit'))
            self.assertEqual(catalog.active(), (saved,))
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(saved.as_id), saved)

    def test_create_rolls_back_when_payload_cannot_be_reopened(self):
        class UnreadableCandidate(Candidate):
            def payload(self):
                return {**super().payload(), 'family_reference': 'fixture:orphan'}

        with Catalog(self.path) as catalog:
            with self.assertRaises(ValueError):
                catalog.create(UnreadableCandidate('Roads', 'fixture', 'synthetic'))
            self.assertEqual(catalog.active(), ())
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.active(), ())

    def test_confirm_rolls_back_when_payload_cannot_be_reopened(self):
        class UnreadableCandidate(Candidate):
            def payload(self):
                return {**super().payload(), 'family_reference': 'fixture:orphan'}

        with Catalog(self.path) as catalog:
            original = catalog.create(Candidate('Roads', 'fixture', 'synthetic'))
            with self.assertRaises(ValueError):
                catalog.confirm(original.as_id, original.revision,
                                UnreadableCandidate('Roads', 'edited', 'synthetic'))
            self.assertEqual(catalog.get(original.as_id), original)
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(original.as_id), original)

    def test_observation_requires_literal_or_explicit_field_absent(self):
        source = Source('fixture', 'synthetic', '1', 'row', 'test', '2026-12-28')
        unknown = Datum('desconocido', reason='no literal')
        with self.assertRaises(ValueError):
            AIObservation('fixture', unknown, source, field_absent=False)
        absent = AIObservation('fixture', unknown, source, field_absent=True)
        observed = AIObservation('fixture', Datum('conocido', 'RoadAI'), source)
        with Catalog(self.path) as catalog:
            saved = catalog.create(Candidate('Roads', 'fixture', 'synthetic',
                                             observations=(absent, observed)))
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(saved.as_id).candidate.observations, (absent, observed))

    def test_first_family_assignment_requires_previous_unknown(self):
        known = Datum('conocido', 'Roads', 'explicit')
        with Catalog(self.path) as catalog:
            for state in ('no aplicable', 'pendiente'):
                with self.subTest(state=state):
                    old = catalog.create(Candidate('Roads', state, 'synthetic',
                                                   family=Datum(state, reason='fixture')))
                    edit = replace(old.candidate, family=known, family_reference='fixture:class')
                    with self.assertRaises(ValueError):
                        catalog.confirm(old.as_id, old.revision, edit)
                    self.assertEqual(catalog.get(old.as_id), old)
            old = catalog.create(Candidate('Roads', 'unknown', 'synthetic',
                                           family=Datum('desconocido', reason='fixture')))
            new = catalog.confirm(old.as_id, old.revision, replace(old.candidate,
                                    family=known, family_reference='fixture:class'))
            self.assertEqual(new.revision, 2)
            self.assertEqual(catalog.get(old.as_id, 1), old)
            self.assertEqual(new.candidate.family, known)

    def test_edit_of_absent_reason_is_explicit_but_unedited_copy_is_not(self):
        from copy import deepcopy
        with Catalog(self.path) as catalog:
            old = catalog.create(Candidate('Roads', 'fixture', 'synthetic'))
            copied = deepcopy(old.candidate)
            self.assertEqual(catalog.confirm(old.as_id, 1, copied), old)
            edited = replace(copied, shader=replace(copied.shader, reason='explicit review'))
            new = catalog.confirm(old.as_id, 1, edited)
            self.assertEqual(new.revision, 2)
            self.assertEqual(new.candidate.shader, Datum('desconocido', reason='explicit review'))
            self.assertFalse(new.candidate.classification_field_absent('shader'))
            self.assertTrue(catalog.get(old.as_id, 1).candidate.classification_field_absent('shader'))
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(old.as_id), new)
