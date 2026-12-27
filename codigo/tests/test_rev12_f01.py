"""REV-12-F01: growth of the insertion position under large font metrics."""
import os
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('PySide6'), 'PySide6 no instalado; flujo Qt no ejecutado')
class Rev12F01Tests(unittest.TestCase):
    def test_position_grows_with_large_font_and_keeps_full_controls(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtGui import QFont
        from PySide6.QtWidgets import QApplication, QStyleFactory
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog
        app = QApplication.instance() or QApplication([])
        original_font = app.font()
        original_style = app.style().objectName()
        try:
            for style in ('Fusion', 'Windows'):
                if style not in QStyleFactory.keys():
                    continue
                app.setStyle(style)
                font = QFont(original_font)
                font.setPixelSize(24)
                app.setFont(font)
                with self.subTest(style=style):
                    d = GroundDialog(None, Ground('1.5', (
                        Strip('a', 'A', '3'), Strip('b', 'Bordillo de referencia', '5'),
                        Strip('c', 'C', '1'))))
                    try:
                        d.insert_width.setText('1')
                        d.zone.setCurrentText('PW derecho')
                        d.show()
                        d.resize(950, 850)
                        app.processEvents()
                        first, physical = d.position.width(), d.insert_width.width()
                        d.resize(1200, 850)
                        app.processEvents()
                        self.assertGreater(d.position.width(), first,
                                           f'position {first} -> {d.position.width()}')
                        self.assertEqual(d.insert_width.width(), physical)
                        self.assertGreaterEqual(d.zone.width(), d.zone.sizeHint().width())
                        self.assertGreaterEqual(d.insert_button.width(), d.insert_button.sizeHint().width())
                        self.assertEqual(d.position.currentText(), 'Entre 2: Bordillo de referencia y 3: C')
                        self.assertEqual(d.position.toolTip(), d.position.currentText())
                        d.resize(950, 850)
                        app.processEvents()
                        self.assertEqual(d.position.width(), first)
                        self.assertTrue(d.ok_button.isVisible())
                    finally:
                        d.close()
        finally:
            app.setFont(original_font)
            app.setStyle(original_style)
