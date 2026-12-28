"""S01.4.3: public Qt widget and real Catalog seams, no native geometry claims."""
import os
import tempfile
import unittest
from pathlib import Path

from ain.catalog import Catalog
from ain.domain import Candidate, Datum


class FamilyIntegrationTests(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.gui import MainWindow
        self.app = QApplication.instance() or QApplication([])
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.catalog = self.enterContext(Catalog(Path(directory.name) / 'test.sqlite3'))
        self.window = MainWindow(self.catalog)
        self.addCleanup(self.window.close)
        self.window.show()
        self.app.processEvents()

    def test_all_five_contracts_and_four_divisions(self):
        """T04-01: five family contracts, separate from four catalog divisions."""
        w = self.window
        self.assertEqual(tuple(w.division.itemText(i) for i in range(w.division.count())),
                         ('Roads', 'Auxiliary Networks', 'Props', 'Decals'))
        self.assertEqual(tuple(w.family_context.itemText(i) for i in range(w.family_context.count())),
                         ('Sin contrato seleccionado', 'Roads', 'Quays', 'Flood Walls', 'Canals', 'Fences'))

    def test_auxiliary_rules_and_neutral(self):
        """T04-03: literal dimensional semantics, no invented values."""
        w = self.window
        for family in ('Flood Walls', 'Canals'):
            with self.subTest(family=family):
                w.family_context.setCurrentText(family)
                self.assertEqual(w.family_rules.text().splitlines(), [
                    'W: no aplicable · Magnitud vial, no extrapolar',
                    'HW: aplicable · semiancho · P45',
                    'PW: solo dato original · P46: conservar literal sin cálculo',
                    'C: no aplicable · Magnitud vial, no extrapolar'])
                self.assertIn('Editor auxiliar no disponible', w.editor_state.text())
        w.family_context.setCurrentText('Fences')
        self.assertEqual(w.family_rules.text().splitlines(), [
            f'{field}: desconocido · D01: falta evidencia dimensional' for field in ('W', 'HW', 'PW', 'C')])
        self.assertFalse(w.width.isEnabled())
        self.assertEqual(w.geometry.toPlainText(), '{}')
        w.family_context.setCurrentText('Sin contrato seleccionado')
        self.assertEqual(w.family_rules.text(), 'Sin contrato seleccionado.')
        self.assertEqual(self.catalog.active(), ())

    def test_nonroad_candidates_cannot_use_road_editor(self):
        """T04-05: consulting any contract does not grant road editing to non-Roads."""
        w = self.window
        fixtures = [('Auxiliary Networks', f) for f in ('Quays', 'Flood Walls', 'Canals', 'Fences')]
        fixtures += [('Props', None), ('Decals', None)]
        for division, family in fixtures:
            with self.subTest(division=division, family=family):
                c = Candidate(division, f'SYNTHETIC {family or division}', 'fixture',
                              **({'family': Datum('conocido', family, reason='fixture'),
                                  'family_reference': 'fixture:family'} if family else {}))
                saved = self.catalog.create(c)
                w.lookup.setText(saved.as_id)
                w.open_button.click()
                snapshot = self.catalog.active()
                label = w.family_classification.text()
                identity = w.identity.text()
                for context in ('Roads', 'Flood Walls', 'Canals', 'Fences', 'Quays', 'Sin contrato seleccionado'):
                    w.family_context.setCurrentText(context)
                    self.assertFalse(w.ground_button.isEnabled())
                    self.assertFalse(w.width.isEnabled())
                    if context == 'Roads':
                        self.assertEqual(w.editor_state.text(), 'Ground vial no disponible para el candidato actual.')
                    self.assertEqual(w.family_classification.text(), label)
                    self.assertEqual(w.identity.text(), identity)
                    self.assertEqual(w.division.currentText(), division)
                    self.assertEqual(w.geometry.toPlainText(), '{}')
                    self.assertEqual(self.catalog.active(), snapshot)
                    self.assertEqual(self.catalog.get(saved.as_id), saved)

    def test_distinct_assets_explicit_confirmation_and_history(self):
        """T04-06: real API, distinct identities, historical classification and no-op confirm."""
        from ain.domain import AIObservation
        from ain.evidence import Source
        w = self.window
        src = Source('fixture:ai', 'Hipotética', 'demo', 'p. 1', 'fixture', '2026-12-28')
        obs = AIObservation('synthetic', Datum('conocido', 'SyntheticAI'), src)
        fixtures = [Candidate('Roads' if f == 'Roads' else 'Auxiliary Networks', f'SYNTHETIC {f}', 'fixture',
                              family=Datum('conocido', f, reason='fixture'), family_reference='fixture:family',
                              ai=Datum('conocido', 'SyntheticAI'), shader=Datum('desconocido', reason='fixture'),
                              observations=(obs,))
                    for f in ('Roads', 'Quays', 'Flood Walls', 'Canals', 'Fences')]
        fixtures += [Candidate('Roads', 'SYNTHETIC legacy', 'fixture'),
                     Candidate('Auxiliary Networks', 'SYNTHETIC unknown', 'fixture',
                               family=Datum('desconocido', reason='fixture'))]
        saved = [self.catalog.create(c) for c in fixtures]
        self.assertEqual(len({a.as_id for a in saved}), len(fixtures))
        expected_contexts = ('Roads', 'Quays', 'Flood Walls', 'Canals', 'Fences', 'Roads', 'Sin contrato seleccionado')
        for original, expected_context in zip(saved, expected_contexts, strict=True):
            with self.subTest(as_id=original.as_id):
                snapshot = self.catalog.active()
                w.lookup.setText(original.as_id)
                w.open_button.click()
                self.assertEqual(w.family_context.currentText(), expected_context)
                w.family_context.setCurrentText('Fences' if original.candidate.family.value != 'Fences' else 'Roads')
                label = w.family_classification.text()
                w.name.setText(original.candidate.name + ' editado')
                w.code.setText('DRAFT')
                self.assertEqual(self.catalog.active(), snapshot)
                self.assertEqual(self.catalog.get(original.as_id), original)
                w.save_button.click()
                updated = self.catalog.get(original.as_id)
                self.assertEqual(updated.revision, original.revision + 1)
                self.assertEqual(updated.candidate.division, original.candidate.division)
                expected = dict(original.candidate.payload(), name=original.candidate.name + ' editado', code='DRAFT')
                self.assertEqual(updated.candidate.payload(), expected)
                self.assertEqual(w.family_classification.text(), label)
                self.assertEqual(self.catalog.get(original.as_id, original.revision), original)
                w.save_button.click()
                self.assertEqual(self.catalog.get(original.as_id), updated)
                self.assertEqual(len(self.catalog.active()), len(saved))

    def test_road_ground_draft_through_all_contracts(self):
        """T04-07: create, edit, apply, reopen, consult auxiliaries, explicitly confirm."""
        from ain.ground import Ground, Strip
        w = self.window
        saved = self.catalog.create(Candidate('Roads', 'SYNTHETIC road', 'fixture').with_ground(
            Ground('1.5', (Strip('a', 'Calzada', '8'),))))
        w.lookup.setText(saved.as_id)
        w.open_button.click()
        w.ground_button.click()
        dlg = self.app.activeModalWidget()
        dlg.table.item(0, 1).setText('9')
        notice = dlg.notice.text()
        dlg.ok_button.click()
        geometry = w.geometry.toPlainText()
        self.assertEqual(w.width.value.text(), '"9"')
        for family in ('Quays', 'Flood Walls', 'Canals', 'Fences', 'Sin contrato seleccionado'):
            w.family_context.setCurrentText(family)
            self.assertFalse(w.ground_button.isEnabled())
            self.assertFalse(w.width.isEnabled())
            self.assertEqual(w.geometry.toPlainText(), geometry)
            self.assertEqual(w.width.value.text(), '"9"')
            self.assertEqual(self.catalog.get(saved.as_id), saved)
            w.family_context.setCurrentText('Roads')
            self.assertTrue(w.ground_button.isEnabled())
            self.assertFalse(w.width.isEnabled())
            w.ground_button.click()
            dlg = self.app.activeModalWidget()
            self.assertEqual(dlg.table.item(0, 1).text(), '9')
            self.assertEqual(dlg.notice.text(), notice)
            dlg.reject()
        w.family_context.setCurrentText('Canals')
        w.save_button.click()
        updated = self.catalog.get(saved.as_id)
        self.assertEqual(updated.revision, 2)
        self.assertEqual(updated.candidate.width.value, '9')
        self.assertEqual(updated.candidate.ground().strips[0].width, '9')
        self.assertEqual(self.catalog.get(saved.as_id, 1), saved)
        w.open_button.click()
        self.assertEqual(w.family_context.currentText(), 'Roads')
        self.assertFalse(w.width.isEnabled())
        w.ground_button.click()
        dlg = self.app.activeModalWidget()
        self.assertEqual(dlg.notice.text(), notice)
        self.assertEqual(dlg.table.item(0, 1).text(), '9')
        dlg.reject()

    def test_new_open_and_explicit_division_context(self):
        """T04-08: initial context is derived from actual identity only when appropriate."""
        w = self.window
        cases = [
            ('Roads', Datum('desconocido', reason='fixture'), 'Roads'),
            ('Auxiliary Networks', Datum('pendiente', reason='fixture', candidate='Quays'), 'Sin contrato seleccionado'),
            ('Auxiliary Networks', Datum('no aplicable', reason='fixture'), 'Sin contrato seleccionado'),
            ('Auxiliary Networks', None, 'Sin contrato seleccionado'),
            ('Props', None, 'Sin contrato seleccionado'),
            ('Decals', None, 'Sin contrato seleccionado')]
        for division, datum, expected in cases:
            c = Candidate(division, 'SYNTHETIC context', 'fixture', **({'family': datum} if datum else {}))
            saved = self.catalog.create(c)
            w.family_context.setCurrentText('Fences')
            w.lookup.setText(saved.as_id)
            w.open_button.click()
            self.assertEqual(w.family_context.currentText(), expected)
            self.assertIn(datum.state if datum else 'Campo ausente', w.family_classification.text())
        snapshot = self.catalog.active()
        w.new_button.click()
        self.assertIn('Sin AS', w.identity.text())
        self.assertEqual(w.family_context.currentText(), 'Sin contrato seleccionado')
        for division, expected in [('Roads', 'Roads'), ('Auxiliary Networks', 'Sin contrato seleccionado'),
                                   ('Props', 'Sin contrato seleccionado'), ('Decals', 'Sin contrato seleccionado')]:
            w.family_context.setCurrentText('Canals')
            w.division.setCurrentText(division)
            self.assertEqual(w.family_context.currentText(), expected)
            self.assertIn('Sin AS', w.identity.text())
            self.assertEqual(self.catalog.active(), snapshot)
        w.family_context.setCurrentText('Roads')
        w.name.setText('SYNTHETIC new Decal')
        w.provenance.setText('fixture')
        w.save_button.click()
        created = self.catalog.get(w.lookup.text())
        self.assertEqual(created.candidate.division, 'Decals')
        self.assertTrue(created.candidate.classification_field_absent('family'))
        self.assertEqual(len(self.catalog.active()), len(snapshot) + 1)
        self.assertFalse(w.ground_button.isEnabled())
