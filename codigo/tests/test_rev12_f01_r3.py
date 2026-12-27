"""R3: reproduce Windows-like wide metrics at the existing GroundDialog seam."""
import os
import unittest


class Rev12F01R3Tests(unittest.TestCase):
    def test_wide_metrics_do_not_lock_position_or_clip_operations(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtGui import QFont, QFontDatabase
        from PySide6.QtWidgets import QApplication, QScrollArea, QStyleFactory
        from pathlib import Path
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog
        app = QApplication.instance() or QApplication([])
        font_id = QFontDatabase.addApplicationFont(str(
            Path(__file__).resolve().parents[1] / 'ain/resources/fonts/NotoSans-Regular.ttf'))
        self.assertGreaterEqual(font_id, 0)
        original_font, original_style = app.font(), app.style().objectName()
        try:
            for style in ('Fusion', 'Windows'):
                self.assertIn(style, QStyleFactory.keys())
                app.setStyle(style)
                for pixels, stretch in ((56, 140), (60, 140)):
                    font = QFont('Noto Sans')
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
                                # Local horizontal overflow must never hide content vertically.
                                for area in d.scroll.findChildren(QScrollArea):
                                    self.assertGreaterEqual(area.viewport().height(), area.widget().height())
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
            QFontDatabase.removeApplicationFont(font_id)
