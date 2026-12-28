"""T04-09: actual top-level client size, contract navigation and reachable controls."""
import os
import tempfile
import unittest
from pathlib import Path

from ain.catalog import Catalog
from ain.domain import Candidate, Datum
from ain.ground import Ground, Strip


class CompactWindowTests(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.gui import MainWindow
        from ain.typography import create_application
        self.app = QApplication.instance() or create_application()
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.catalog = self.enterContext(Catalog(Path(folder.name) / 'test.sqlite3'))
        self.asset = self.catalog.create(Candidate('Roads', 'fixture', 'fixture',
            family=Datum('conocido', 'Roads', reason='fixture'),
            family_reference='fixture').with_ground(Ground('1.5', (Strip('a', 'Calzada', '8'),))))
        self.window = MainWindow(self.catalog)
        self.addCleanup(self.window.close)
        self.window.lookup.setText(self.asset.as_id)
        self.window.open_button.click()
        self.window.show()
        self.app.processEvents()

    def test_target_client_size_all_contexts(self):
        w = self.window
        self.assertEqual([w.family_context.itemText(i) for i in range(w.family_context.count())],
                         ["Sin contrato seleccionado", "Roads", "Quays", "Flood Walls", "Canals", "Fences"])
        for i in range(w.family_context.count()):
            with self.subTest(context=w.family_context.itemText(i)):
                w.family_context.setCurrentIndex(i)
                w.resize(1100, 650)
                self.app.processEvents()
                self.assertEqual((w.size().width(), w.size().height()), (1100, 650))
                self.assertEqual(w.centralWidget().size(), w.size())
                self.assertTrue(w.save_button.isVisible())
                self.assertTrue(w.family_context.isVisible())

    def test_scroll_exposes_ground_and_preserves_draft_and_fixed_confirm(self):
        from PySide6.QtWidgets import QScrollArea
        from PySide6.QtGui import QRegion
        w = self.window
        w.name.setText('fixture editado')
        w.code.setText('BORRADOR')
        identity = w.identity.text()
        w.family_context.setCurrentText('Roads')
        w.ground_button.click()
        dialog = self.app.activeModalWidget()
        dialog.table.item(0, 1).setText('9')
        dialog.ok_button.click()
        self.assertEqual(w.width.value.text(), '"9"')
        geometry = w.geometry.toPlainText()
        for size in ((1100, 650), (1300, 850), (1100, 650)):
            w.resize(*size)
            self.app.processEvents()
            self.assertEqual((w.size().width(), w.size().height()), size)
            for i in range(w.family_context.count()):
                w.family_context.setCurrentIndex(i)
                self.app.processEvents()
                self.assertEqual(w.identity.text(), identity)
                self.assertEqual(w.name.text(), 'fixture editado')
                self.assertEqual(w.code.text(), 'BORRADOR')
                self.assertEqual(w.geometry.toPlainText(), geometry)
                self.assertEqual(w.width.value.text(), '"9"')
                self.assertEqual(self.catalog.get(self.asset.as_id), self.asset)
                self.assertEqual(w.save_button.visibleRegion(), QRegion(w.save_button.rect()))
        w.family_context.setCurrentText('Roads')
        scroll = w.findChild(QScrollArea)
        self.assertIsNotNone(scroll)
        bar = scroll.verticalScrollBar()
        bar.setValue(bar.minimum())
        self.app.processEvents()
        self.assertEqual(w.family_context.visibleRegion(), QRegion(w.family_context.rect()))
        bar.setValue(bar.maximum())
        self.app.processEvents()
        self.assertEqual(w.ground_button.visibleRegion(), QRegion(w.ground_button.rect()))
        self.assertTrue(w.ground_button.isEnabled())
        w.ground_button.click()
        dialog = self.app.activeModalWidget()
        self.assertEqual(dialog.table.item(0, 1).text(), "9")
        dialog.reject()
        self.assertEqual(w.save_button.visibleRegion(), QRegion(w.save_button.rect()))
