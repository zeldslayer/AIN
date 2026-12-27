"""REV-10-F01: the closed zone selector must reserve space before its arrow."""
import os
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('PySide6'), 'PySide6 no instalado; flujo Qt no ejecutado')
class Rev10F01Tests(unittest.TestCase):
    def test_zone_label_has_clearance_from_arrow_across_fonts_and_styles(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication, QStyle, QStyleFactory, QStyleOptionComboBox
        from PySide6.QtCore import Qt
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog

        app = QApplication.instance() or QApplication([])
        original_style = app.style().objectName()
        self.addCleanup(app.setStyle, original_style)
        for style in QStyleFactory.keys():
            app.setStyle(style)
            dialog = GroundDialog(None, Ground('1.5', (
                Strip('a', 'A', '3'), Strip('b', 'B', '5'), Strip('c', 'C', '1'))))
            try:
                dialog.show()
                for points in (9, 16, 24):
                    font = dialog.zone.font()
                    font.setPointSize(points)
                    dialog.zone.setFont(font)
                    for width in (950, 1200):
                        dialog.resize(width, 850)
                        app.processEvents()
                        for label in ('PW izquierdo', 'C', 'PW derecho'):
                            with self.subTest(style=style, points=points, width=width, label=label):
                                zone = dialog.zone
                                zone.setCurrentText(label)
                                option = QStyleOptionComboBox()
                                zone.initStyleOption(option)
                                field = zone.style().subControlRect(
                                    QStyle.ComplexControl.CC_ComboBox, option,
                                    QStyle.SubControl.SC_ComboBoxEditField, zone)
                                arrow = zone.style().subControlRect(
                                    QStyle.ComplexControl.CC_ComboBox, option,
                                    QStyle.SubControl.SC_ComboBoxArrow, zone)
                                # Check actual available text space, even if a native style
                                # defines partially overlapping subcontrol rectangles.
                                safe = field.width()
                                if arrow.isValid():
                                    if option.direction == Qt.LayoutDirection.RightToLeft:
                                        safe = min(safe, field.right() - arrow.right())
                                    else:
                                        safe = min(safe, arrow.left() - field.left())
                                self.assertGreaterEqual(
                                    safe, zone.fontMetrics().horizontalAdvance(label + '  '),
                                    f'area={safe}, label={label!r}, arrow={arrow.width()}')
            finally:
                dialog.close()
