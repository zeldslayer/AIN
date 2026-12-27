"""REV-10: exercise the same GroundDialog widget boundary as v1.100."""
import os
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('PySide6'), 'PySide6 no instalado; flujo Qt no ejecutado')
class Rev10Tests(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog
        self.app = QApplication.instance() or QApplication([])
        self.dialog = GroundDialog(None, Ground('1.5', (
            Strip('a', 'A', '3'), Strip('b', 'Bordillo de referencia', '5'),
            Strip('c', 'C', '1'))))
        self.addCleanup(self.dialog.close)
        self.dialog.insert_width.setText('1')

    def test_positions_are_explicit_and_tooltip_follows_selection(self):
        from PySide6.QtCore import Qt
        d = self.dialog
        d.zone.setCurrentText('PW izquierdo')
        self.assertEqual(d.position.currentText(), 'Antes de la primera franja')
        d.zone.setCurrentText('PW derecho')
        self.assertEqual([d.position.itemText(i) for i in range(d.position.count())],
                         ['Entre 2: Bordillo de referencia y 3: C', 'Después de la última franja'])
        for i in range(d.position.count()):
            d.position.setCurrentIndex(i)
            self.assertEqual(d.position.toolTip(), d.position.currentText())
            self.assertEqual(d.position.itemData(i, Qt.ItemDataRole.ToolTipRole),
                             d.position.currentText())
        d.insert_width.setText('abc')
        self.assertEqual(d.position.toolTip(), '')
        self.assertFalse(d.insert_button.isEnabled())

    def test_position_grows_and_popup_fits_full_label(self):
        d = self.dialog
        d.zone.setCurrentText('PW derecho')
        d.show()
        d.resize(950, 850)
        self.app.processEvents()
        old_position = d.position.width()
        old_width = d.insert_width.width()
        d.resize(1200, 850)
        self.app.processEvents()
        self.assertGreater(d.position.width(), old_position)
        self.assertEqual(d.insert_width.width(), old_width)
        self.assertGreater(d.position.width(), d.insert_width.width())
        self.assertGreaterEqual(d.zone.width(), d.zone.sizeHint().width())
        d.position.showPopup()
        self.app.processEvents()
        longest = max(d.position.fontMetrics().horizontalAdvance(d.position.itemText(i))
                      for i in range(d.position.count()))
        self.assertGreaterEqual(d.position.view().viewport().width(), longest)
        d.position.hidePopup()
