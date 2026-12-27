"""Representative Qt flow. Explicit skip if the ratified Qt dependency is absent."""
import os
import tempfile
import unittest
from pathlib import Path
from importlib.util import find_spec
from ain.catalog import Catalog


@unittest.skipUnless(find_spec('PySide6'), 'PySide6 no instalado; flujo Qt no ejecutado')
class GuiTests(unittest.TestCase):
    def test_create_edit_reopen_using_widgets(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from PySide6.QtTest import QTest
        from PySide6.QtCore import Qt
        from ain.gui import MainWindow
        app = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'test.sqlite3'
            with Catalog(path) as catalog:
                window = MainWindow(catalog)
                window.show()
                window.name.setText('SYNTHETIC GUI')
                window.provenance.setText('fixture')
                QTest.mouseClick(window.save_button, Qt.MouseButton.LeftButton)
                self.assertIn('AS-000001 · revisión 1', window.identity.text())
                window.name.setText('SYNTHETIC GUI EDIT')
                QTest.mouseClick(window.save_button, Qt.MouseButton.LeftButton)
                self.assertIn('revisión 2', window.identity.text())
                window.close()
            with Catalog(path) as catalog:
                window = MainWindow(catalog)
                window.show()
                window.lookup.setText('AS-000001')
                QTest.mouseClick(window.open_button, Qt.MouseButton.LeftButton)
                self.assertEqual(window.name.text(), 'SYNTHETIC GUI EDIT')
                self.assertIn('revisión 2', window.identity.text())
                window.close()

    def test_evidence_edit_reopen_and_cancel_using_widgets(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from PySide6.QtTest import QTest
        from PySide6.QtCore import Qt
        from ain.gui import MainWindow
        from ain.evidence_gui import EvidenceDialog, MeasureDialog
        app = QApplication.instance() or QApplication([])
        click = lambda widget: QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'test.sqlite3'
            with Catalog(path) as catalog:
                window = MainWindow(catalog)
                window.show()
                window.name.setText('SYNTHETIC GUI AIN-02')
                window.provenance.setText('fixture')
                click(window.evidence_button)
                dialog = app.activeModalWidget()
                self.assertIsInstance(dialog, EvidenceDialog)
                click(dialog.add_button)
                editor = app.activeModalWidget()
                self.assertIsInstance(editor, MeasureDialog)
                for key, value in dict(reference='fixture:IT', title='Documento sintético', edition='demo 1',
                    locator='p. 2 / tabla A', scope='IT hipotético', consulted_on='2026-12-09',
                    original='3.750', context='Carril hipotético', reason='Fixture P13', minimum='3.75').items():
                    editor.fields[key].setText(value)
                editor.nominal_width.setChecked(True)
                editor.method.setCurrentText('truncamiento')
                click(editor.ok_button)
                self.assertIn('3.750 m', dialog.detail.toPlainText())
                self.assertIn('3.7 m', dialog.detail.toPlainText())
                self.assertIn('submínimo', dialog.detail.toPlainText())
                click(dialog.ok_button)
                self.assertEqual(catalog.active(), ())
                click(window.save_button)
                self.assertIn('revisión 1', window.identity.text())
                window.close()
            with Catalog(path) as catalog:
                window = MainWindow(catalog)
                window.show()
                window.lookup.setText('AS-000001')
                click(window.open_button)
                click(window.evidence_button)
                dialog = app.activeModalWidget()
                self.assertIsInstance(dialog, EvidenceDialog)
                self.assertIn('p. 2 / tabla A', dialog.detail.toPlainText())
                click(dialog.remove_button)
                click(dialog.cancel_button)
                click(window.save_button)
                self.assertIn('revisión 1', window.identity.text())
                self.assertEqual(catalog.get('AS-000001').candidate.evidence[0].original, '3.750')
                click(window.evidence_button)
                dialog = app.activeModalWidget()
                self.assertIsInstance(dialog, EvidenceDialog)
                click(dialog.edit_button)
                editor = app.activeModalWidget()
                self.assertIsInstance(editor, MeasureDialog)
                editor.method.setCurrentText('deliberada')
                editor.fields['manual_m'].setText('3.8')
                editor.fields['reason'].setText('Alternativa sintética')
                click(editor.ok_button)
                self.assertIn('3.8 m', dialog.detail.toPlainText())
                click(dialog.ok_button)
                click(window.save_button)
                self.assertIn('revisión 2', window.identity.text())
                self.assertEqual(catalog.get('AS-000001', 1).candidate.evidence[0].nominal_m, '3.7')
                self.assertEqual(catalog.get('AS-000001').candidate.evidence[0].nominal_m, '3.8')
                window.close()

    def test_ground_numeric_draft_confirm_reopen(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.gui import MainWindow
        app = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as directory:
            with Catalog(Path(directory)/'test.sqlite3') as catalog:
                window = MainWindow(catalog)
                window.division.setCurrentText('Roads')
                window.name.setText('SYNTHETIC Ground')
                window.provenance.setText('fixture')
                window.ground_button.click()
                dialog = app.activeModalWidget()
                dialog.pw.setText('1.5')
                dialog.add_button.click()
                dialog.table.item(0, 1).setText('8.25')
                dialog.ok_button.click()
                self.assertEqual(catalog.active(), ())
                import json
                self.assertEqual(json.loads(window.geometry.toPlainText())["ground"]["strips"][0]["width"], "8.25")
                window.save_button.click()
                self.assertEqual(catalog.get('AS-000001').candidate.width.value, '8.25')
                window.new_asset()
                window.lookup.setText('AS-000001')
                window.open_button.click()
                window.ground_button.click()
                dialog = app.activeModalWidget()
                self.assertEqual(dialog.table.item(0, 1).text(), '8.25')
                dialog.reject()
                window.close()

    def test_ground_inspector_and_reorder(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.ground_gui import GroundDialog
        from ain.ground import Ground, Strip
        app = QApplication.instance() or QApplication([])
        dialog = GroundDialog(None, Ground('1.5', (Strip('a','Acera','2'), Strip('b','Calzada','6'))))
        dialog.table.selectRow(0)
        self.assertEqual(dialog.inspector[0].text(), 'Acera')
        dialog.inspector[1].setText('2.25')
        self.assertEqual(dialog.table.item(0,1).text(), '2.25')
        dialog.down_button.click()
        self.assertEqual(dialog.read().strips[1].id, 'a')
        self.assertEqual(dialog.inspector[0].text(), 'Acera')
        dialog.reject()

    def test_ground_insert_zone_from_widgets(self):
        from PySide6.QtWidgets import QApplication
        from ain.ground_gui import GroundDialog
        from ain.ground import Ground, Strip
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        app = QApplication.instance() or QApplication([])
        dialog = GroundDialog(None, Ground('1.5', (Strip('a','Acera','1.5'), Strip('b','Calzada','6'), Strip('c','Acera','1.5'))))
        dialog.zone.setCurrentText('C')
        dialog.insert_width.setText('1')
        dialog.position.setCurrentIndex(dialog.position.findData(1))
        dialog.insert_button.click()
        edited = dialog.read()
        self.assertEqual(edited.dimensions()['W'], '10')
        self.assertEqual([s.id for s in edited.strips if s.id in ('a','b','c')], ['a','b','c'])
        self.assertEqual(edited.strips[1].width, '1')
        self.assertEqual(dialog.table.currentRow(), 1)
        dialog.reject()

    def test_ground_views_cross_selection(self):
        from PySide6.QtWidgets import QApplication
        from ain.ground_gui import GroundDialog
        from ain.ground import Ground, Strip
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        app = QApplication.instance() or QApplication([])
        dialog = GroundDialog(None, Ground('1.5', (Strip('a','Acera','2'), Strip('b','Calzada','6'))))
        dialog.front.select_component('b')
        self.assertEqual(dialog.table.currentRow(), 1)
        self.assertEqual(dialog.plan.selected_id, 'b')
        dialog.plan.select_component('a')
        self.assertEqual(dialog.front.selected_id, 'a')
        self.assertEqual(dialog.inspector[0].text(), 'Acera')
        dialog.inspector[1].setText('3')
        self.assertEqual(dialog.front.bounds['a'], ('-4.5', '-1.5'))
        self.assertEqual(dialog.plan.bounds, dialog.front.bounds)
        dialog.reject()

    def test_ground_partition_inspector_and_mouse(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from PySide6.QtTest import QTest
        from PySide6.QtCore import Qt, QPoint
        from ain.ground_gui import GroundDialog
        from ain.ground import Ground, Strip
        app = QApplication.instance() or QApplication([])
        dialog = GroundDialog(None, Ground('1.5', (Strip('a','A','2'), Strip('b','B','6'), Strip('c','C','2'))))
        self.addCleanup(dialog.reject)
        dialog.show()
        app.processEvents()
        def click_component(view, identity):
            _, left, right = next(p for p in view.positions() if p[0] == identity)
            QTest.mouseClick(view, Qt.MouseButton.LeftButton, pos=QPoint(round((left+right)/2), view.height()-20))
        click_component(dialog.front, 'a')
        self.assertEqual(dialog.table.currentRow(), 0)
        self.assertEqual(dialog.plan.selected_id, 'a')
        self.assertEqual(dialog.partition.text(), 'PW izquierdo: 1.5 m\nC: 0.5 m')
        click_component(dialog.plan, 'c')
        self.assertEqual(dialog.front.selected_id, 'c')
        self.assertEqual(dialog.partition.text(), 'C: 0.5 m\nPW derecho: 1.5 m')
        dialog.pw.setText('2')
        self.assertEqual(dialog.partition.text(), 'PW derecho: 2 m')
        dialog.pw.setText('invalid')
        self.assertEqual(dialog.partition.text(), '')

    def test_ground_scroll_and_coincident_mouse(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from PySide6.QtTest import QTest
        from PySide6.QtCore import Qt, QPoint
        from ain.ground_gui import GroundDialog
        from ain.ground import Ground, Strip
        app = QApplication.instance() or QApplication([])
        dialog = GroundDialog(None, Ground('1.5', (Strip('a','A','4'), Strip('m','Marca','0', marking=True), Strip('b','B','4'))))
        self.addCleanup(dialog.reject)
        dialog.resize(800, 400)
        dialog.show()
        app.processEvents()
        self.assertGreater(dialog.scroll.verticalScrollBar().maximum(), 0)
        dialog.scroll.ensureWidgetVisible(dialog.front)
        app.processEvents()
        view = dialog.front
        _, x, _ = next(p for p in view.positions() if p[0] == 'm')
        dialog.table.clearSelection()
        dialog.table.setCurrentCell(-1, -1)
        dialog.sync_inspector()
        for identity in ('m', 'a', 'b', 'm'):
            QTest.mouseClick(view, Qt.MouseButton.LeftButton, pos=QPoint(round(x), view.height()-20))
            self.assertEqual(dialog.plan.selected_id, identity)
            self.assertEqual(dialog.ids[dialog.table.currentRow()], identity)

    def test_ground_contextual_positions_and_fixed_diagnostics(self):
        from PySide6.QtWidgets import QApplication, QHeaderView
        from ain.ground_gui import GroundDialog
        from ain.ground import Ground, Strip
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        app = QApplication.instance() or QApplication([])
        dialog = GroundDialog(None, Ground('1.5', (Strip('a','A','3'), Strip('b','B','5'), Strip('c','C','1'))))
        dialog.insert_width.setText('1')
        for zone, expected in [('PW izquierdo',[0]), ('PW derecho',[2,3]), ('C',[1,2])]:
            dialog.zone.setCurrentText(zone)
            self.assertEqual([dialog.position.itemData(i) for i in range(dialog.position.count())], expected)
        dialog.pw.setText('0.5')
        self.assertIn('ADVERTENCIA', dialog.notice.text())
        self.assertIs(dialog.notice.parent(), dialog)
        dialog.pw.setText('abc')
        self.assertIn('ERROR', dialog.notice.text())
        self.assertFalse(dialog.ok_button.isEnabled())
        dialog.pw.setText('1.5')
        self.assertTrue(dialog.ok_button.isEnabled())
        self.assertEqual(dialog.table.horizontalHeader().sectionResizeMode(5), QHeaderView.ResizeMode.ResizeToContents)
        dialog.reject()
