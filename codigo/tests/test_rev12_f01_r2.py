"""REV-12-F01-R2: the public editor resizes under wider font metrics."""
import os
import unittest


class Rev12F01R2Tests(unittest.TestCase):
    def test_large_metrics_keep_position_elastic_and_operation_labels_intact(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtGui import QFont
        from PySide6.QtWidgets import QApplication, QStyleFactory
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog
        app = QApplication.instance() or QApplication([])
        original_font, original_style = app.font(), app.style().objectName()
        try:
            for style in ('Fusion', 'Windows'):
                if style not in QStyleFactory.keys():
                    continue
                app.setStyle(style)
                for pixels, stretch in ((24, 100), (24, 180), (44, 100), (48, 100), (56, 100), (60, 100), (24, 240)):
                    font = QFont(original_font)
                    font.setPixelSize(pixels)
                    font.setStretch(stretch)
                    app.setFont(font)
                    with self.subTest(style=style, pixels=pixels, stretch=stretch):
                        d = GroundDialog(None, Ground('1.5', (
                            Strip('a', 'A', '3'), Strip('b', 'Bordillo de referencia', '5'),
                            Strip('c', 'C', '1'))))
                        try:
                            d.insert_width.setText('1')
                            d.zone.setCurrentText('PW derecho')
                            d.show()
                            sizes = []
                            for width in (950, 1200, 950):
                                d.resize(width, 850)
                                app.processEvents()
                                sizes.append((d.position.width(), d.insert_width.width()))
                                for control in (d.zone, d.add_button, d.remove_button,
                                                d.up_button, d.down_button, d.insert_button):
                                    self.assertGreaterEqual(control.width(), control.sizeHint().width())
                                    self.assertTrue(control.isVisible())
                                self.assertTrue(d.ok_button.isVisible())
                                self.assertEqual(d.position.toolTip(), d.position.currentText())
                            self.assertGreater(sizes[1][0], sizes[0][0], str(sizes))
                            self.assertEqual(sizes[0], sizes[2])
                            self.assertEqual(sizes[0][1], sizes[1][1])
                        finally:
                            d.close()
        finally:
            app.setFont(original_font)
            app.setStyle(original_style)
