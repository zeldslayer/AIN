"""REV-10-R2: existing public Qt widget seams, high-font layout and pixel hit cycling."""
import os
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('PySide6'), 'PySide6 no instalado; flujo Qt no ejecutado')
class Rev10R2Tests(unittest.TestCase):
    def test_zone_clearance_survives_font_growth_in_scroll_area(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication, QStyle, QStyleFactory, QStyleOptionComboBox
        from PySide6.QtCore import Qt
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog

        app = QApplication.instance() or QApplication([])
        self.addCleanup(app.setStyle, app.style().objectName())
        for style in QStyleFactory.keys():
            app.setStyle(style)
            d = GroundDialog(None, Ground('1.5', (
                Strip('a', 'A', '3'), Strip('b', 'B', '5'), Strip('c', 'C', '1'))))
            try:
                d.show()
                for points in (24, 40, 48, 60):
                    font = d.zone.font()
                    font.setPointSize(points)
                    d.zone.setFont(font)
                    for width in (950, 1200, 950):
                        d.resize(width, 850)
                        app.processEvents()
                        for label in ('PW izquierdo', 'PW derecho', 'C'):
                            with self.subTest(style=style, points=points, width=width, label=label):
                                z = d.zone
                                z.setCurrentText(label)
                                opt = QStyleOptionComboBox()
                                z.initStyleOption(opt)
                                field = z.style().subControlRect(
                                    QStyle.ComplexControl.CC_ComboBox, opt,
                                    QStyle.SubControl.SC_ComboBoxEditField, z)
                                arrow = z.style().subControlRect(
                                    QStyle.ComplexControl.CC_ComboBox, opt,
                                    QStyle.SubControl.SC_ComboBoxArrow, z)
                                safe = field.width()
                                if arrow.isValid():
                                    safe = min(safe, field.right() - arrow.right()
                                               if opt.direction == Qt.LayoutDirection.RightToLeft
                                               else arrow.left() - field.left())
                                self.assertGreaterEqual(safe, z.fontMetrics().horizontalAdvance(label + '  '))
            finally:
                d.close()

    def test_coincident_mark_cycles_both_surfaces_at_even_and_odd_pixel_widths(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from PySide6.QtCore import Qt, QPoint
        from PySide6.QtTest import QTest
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog

        app = QApplication.instance() or QApplication([])
        d = GroundDialog(None, Ground('1.5', (
            Strip('a', 'A', '4'), Strip('m', 'Marca', '0', marking=True), Strip('b', 'B', '4'))))
        self.addCleanup(d.reject)
        d.resize(800, 400)
        d.show()
        for width in (401, 402, 403):
            for view, peer in ((d.front, d.plan), (d.plan, d.front)):
                with self.subTest(width=width, view=view.title):
                    view.setFixedWidth(width)
                    app.processEvents()
                    d.scroll.ensureWidgetVisible(view)
                    app.processEvents()
                    d.table.clearSelection()
                    d.table.setCurrentCell(-1, -1)
                    d.sync_inspector()
                    _, x, _ = next(p for p in view.positions() if p[0] == 'm')
                    for expected in ('m', 'a', 'b', 'm'):
                        QTest.mouseClick(view, Qt.MouseButton.LeftButton,
                                         pos=QPoint(round(x), view.height()-20))
                        self.assertEqual(peer.selected_id, expected)
                        self.assertEqual(d.ids[d.table.currentRow()], expected)
