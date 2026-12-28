"""S01.4.2: public Qt widget and real Catalog seams, no native geometry claims."""
import os
import tempfile
import unittest
from pathlib import Path

from ain.catalog import Catalog
from ain.domain import Candidate, Datum


class FamilyContextTests(unittest.TestCase):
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

    def test_road_to_quay_contract_and_editor_availability(self):
        """T04-02: the context selector presents contractual applicability, not geometry."""
        w = self.window
        self.assertIsNotNone(getattr(w, 'family_context', None), 'Falta el selector contextual de familias')
        self.assertEqual(w.family_context.currentText(), 'Roads')
        self.assertIn('W: aplicable · ancho total', w.family_rules.text())
        self.assertIn('HW: aplicable · semiancho', w.family_rules.text())
        self.assertIn('PW: aplicable · Pavement Width lateral', w.family_rules.text())
        self.assertIn('C: aplicable · ancho central', w.family_rules.text())
        self.assertTrue(w.ground_button.isEnabled())
        self.assertTrue(w.width.isEnabled())
        classification = w.family_classification.text()
        self.assertIn('campo ausente', classification)
        w.family_context.setCurrentText('Sin contrato seleccionado')
        self.assertEqual(w.family_rules.text(), 'Sin contrato seleccionado.')
        self.assertFalse(w.ground_button.isEnabled())
        self.assertFalse(w.width.isEnabled())
        self.assertEqual(w.family_classification.text(), classification)
        w.family_context.setCurrentText('Quays')
        self.assertEqual(w.family_context.currentText(), 'Quays')
        self.assertIn('W: no aplicable', w.family_rules.text())
        self.assertIn('HW: aplicable · Corner Radius', w.family_rules.text())
        self.assertIn('PW: solo dato original', w.family_rules.text())
        self.assertIn('P46: conservar literal sin cálculo', w.family_rules.text())
        self.assertIn('C: no aplicable', w.family_rules.text())
        self.assertIn('Editor auxiliar no disponible', w.editor_state.text())
        self.assertFalse(w.ground_button.isEnabled())
        self.assertFalse(w.width.isEnabled())
        self.assertEqual(w.geometry.toPlainText(), '{}')
        self.assertEqual(self.catalog.active(), ())
        self.assertEqual(w.family_classification.text(), classification)
        w.family_context.setCurrentText('Roads')
        self.assertTrue(w.ground_button.isEnabled())
        self.assertTrue(w.width.isEnabled())

    def test_road_navigation_preserves_asset_revision_and_draft(self):
        """T04-04: consult Quays and return, then deliberately confirm the real Road."""
        from ain.evidence import Source, Measure
        from ain.ground import Ground, Strip
        source = Source('fixture:synthetic', 'Fuente hipotética', 'demo', 'p. 1', 'Road hipotético', '2026-12-28')
        measure = Measure(source=source, original='3.75', unit='m', meaning='ancho neto',
                          context='fixture', nominal_width=True, method='truncamiento',
                          reason='Fixture sintético', minimum='3.75')
        original = Candidate('Roads', 'SYNTHETIC Road', 'fixture',
            code='ORIGINAL', regions=('IT',), references=('fixture:synthetic',), evidence=(measure,),
            family=Datum('conocido', 'Roads', reason='fixture'), family_reference='fixture:family',
            ai=Datum('conocido', 'RoadAI'), shader=Datum('desconocido', reason='fixture'))
        saved = self.catalog.create(original.with_ground(Ground('1.5', (Strip('a', 'Calzada', '8'),))))
        w = self.window
        w.family_context.setCurrentText('Quays')
        w.lookup.setText(saved.as_id)
        w.open_button.click()
        self.assertEqual(w.family_context.currentText(), 'Roads', 'Abrir Road real inicializa Roads')
        self.assertIn('Roads', w.family_classification.text())
        identity = w.identity.text()
        classification = w.family_classification.text()
        w.name.setText('SYNTHETIC Road editado')
        w.code.setText('DRAFT')
        w.ground_button.click()
        dialog = self.app.activeModalWidget()
        self.assertIsNotNone(dialog)
        dialog.table.item(0, 1).setText('9')
        dialog.ok_button.click()
        w.evidence_button.click()
        evidence_dialog = self.app.activeModalWidget()
        evidence_dialog.edit_button.click()
        measure_dialog = self.app.activeModalWidget()
        measure_dialog.method.setCurrentText('deliberada')
        measure_dialog.fields['manual_m'].setText('3.8')
        measure_dialog.fields['reason'].setText('Alternativa sintética')
        measure_dialog.ok_button.click()
        evidence_dialog.ok_button.click()
        draft_geometry = w.geometry.toPlainText()
        draft_width = w.width.value.text()
        evidence_label = w.evidence_button.text()
        self.assertEqual(draft_width, '"9"')
        self.assertFalse(w.width.isEnabled())
        for context in ('Quays', 'Roads', 'Quays'):
            with self.subTest(context=context):
                w.family_context.setCurrentText(context)
                self.assertEqual(w.lookup.text(), saved.as_id)
                self.assertEqual(w.identity.text(), identity)
                self.assertEqual(w.division.currentText(), 'Roads')
                self.assertFalse(w.division.isEnabled())
                self.assertEqual(w.family_classification.text(), classification)
                self.assertEqual(w.name.text(), 'SYNTHETIC Road editado')
                self.assertEqual(w.code.text(), 'DRAFT')
                self.assertEqual(w.regions.text(), 'IT')
                self.assertEqual(w.references.text(), '["fixture:synthetic"]')
                self.assertEqual(w.geometry.toPlainText(), draft_geometry)
                self.assertEqual(w.width.value.text(), draft_width)
                self.assertEqual(w.evidence_button.text(), evidence_label)
                w.evidence_button.click()
                evidence_dialog = self.app.activeModalWidget()
                self.assertIn('3.8 m', evidence_dialog.detail.toPlainText())
                evidence_dialog.cancel_button.click()
                self.assertFalse(w.width.isEnabled())
                self.assertEqual(w.ground_button.isEnabled(), context == 'Roads')
                if context == 'Quays':
                    self.assertIn('Ground vial no disponible en el contexto consultado', w.editor_state.text())
                    self.assertIn('Ground del candidato conservado', w.editor_state.text())
                self.assertEqual(self.catalog.active(), (saved,))
                self.assertEqual(self.catalog.get(saved.as_id).candidate.payload(), saved.candidate.payload())
        self.assertTrue(w.save_button.isEnabled())
        w.save_button.click()
        confirmed = self.catalog.get(saved.as_id)
        self.assertEqual(confirmed.revision, 2)
        self.assertEqual(confirmed.candidate.division, 'Roads')
        self.assertEqual(confirmed.candidate.family, original.family)
        self.assertEqual(confirmed.candidate.family_reference, original.family_reference)
        self.assertEqual(confirmed.candidate.ai, original.ai)
        self.assertEqual(confirmed.candidate.shader, original.shader)
        self.assertEqual(confirmed.candidate.evidence[0].source, measure.source)
        self.assertEqual(confirmed.candidate.evidence[0].original, '3.75')
        self.assertEqual(confirmed.candidate.evidence[0].nominal_m, '3.8')
        self.assertEqual(confirmed.candidate.name, 'SYNTHETIC Road editado')
        self.assertEqual(confirmed.candidate.code, 'DRAFT')
        self.assertEqual(confirmed.candidate.width.value, '9')
        self.assertEqual(confirmed.candidate.ground().strips[0].width, '9')
        self.assertEqual(self.catalog.get(saved.as_id, 1), saved)
        self.assertEqual(len(self.catalog.active()), 1)
        w.save_button.click()
        self.assertEqual(self.catalog.get(saved.as_id), confirmed)
        self.assertEqual(self.catalog.get(saved.as_id, 1), saved)
        self.assertEqual(self.catalog.active(), (confirmed,))
