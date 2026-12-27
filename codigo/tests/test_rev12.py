"""REV-12: previously approved GroundDialog and GroundView widget boundaries."""
import os
import unittest


class Rev12Tests(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog
        self.app = QApplication.instance() or QApplication([])
        self.d = GroundDialog(None, Ground('1.5', (
            Strip('a', 'A', '2'), Strip('b', 'B', '6'), Strip('c', 'C', '2'))))
        self.addCleanup(self.d.reject)

    def test_native_dimension_names_and_exact_values_update(self):
        d = self.d
        for line in ('Total Width (W): 10 m', 'Half Width (HW): 5 m',
                     'Pavement Width (PW): 1.5 m', 'Central Width (C): 7 m'):
            self.assertIn(line, d.detail.text())
        self.assertIn('derivad', d.detail.toolTip())
        self.assertNotIn('Center Area Width', d.detail.text())
        d.pw.setText('2')
        self.assertIn('Central Width (C): 6 m', d.detail.text())
        d.table.item(1, 1).setText('7')
        self.assertIn('Total Width (W): 11 m', d.detail.text())
        self.assertIn('Half Width (HW): 5.5 m', d.detail.text())
        d.pw.setText('abc')
        self.assertEqual(d.detail.text(), '')
        d.pw.setText('1.5')
        self.assertIn('Central Width (C): 8 m', d.detail.text())

    def test_dimension_vocabulary_in_edit_controls_and_zone_context(self):
        from PySide6.QtWidgets import QLabel
        d = self.d
        labels = [x.text() for x in d.findChildren(QLabel)]
        self.assertIn('Ground · Pavement Width (PW) por lado (m)', labels)
        self.assertEqual([d.table.horizontalHeaderItem(i).text() for i in (1, 2, 3)],
                         ['Physical Width (m)', 'Useful Width (m)', 'Clearance (m)'])
        for zone, name in [('PW izquierdo', 'Pavement Width (PW) — izquierdo'),
                           ('C', 'Central Width (C)'),
                           ('PW derecho', 'Pavement Width (PW) — derecho')]:
            d.zone.setCurrentText(zone)
            self.assertIn(name, d.zone.toolTip())
            self.assertTrue(any(name in x.text() for x in d.findChildren(QLabel)))
        d.pw.setText('0.5')
        self.assertIn('Pavement Width (PW)', d.pw.toolTip())
        self.assertTrue(d.ok_button.isEnabled())

    def test_physical_limits_and_selected_center_on_both_views(self):
        from PySide6.QtTest import QTest
        from PySide6.QtCore import Qt, QPoint
        d = self.d
        d.show()
        self.app.processEvents()
        for view in (d.front, d.plan):
            self.assertEqual(view.coordinate_label.text(),
                             'X Coordinate (m) · Límites físicos: −5 | −3 | 3 | 5')
            self.assertTrue(view.coordinate_label.isVisible())
            # Real rendered markers: solid center of the left boundary point.
            x = round(view.positions()[0][1])
            y = view.height() - 30 if view.title == 'Frontal' else 25
            image = view.grab().toImage()
            ratio = image.devicePixelRatio()
            self.assertEqual(image.pixelColor(round(x*ratio), round(y*ratio)).name(), '#374151')
        _, left, right = d.front.positions()[0]
        QTest.mouseClick(d.front, Qt.MouseButton.LeftButton,
                         pos=QPoint(round((left+right)/2), d.front.height()-20))
        for view in (d.front, d.plan):
            self.assertIn('Centro de selección: −4 m', view.coordinate_label.text())
            self.assertNotIn('Mesh Vertex', view.coordinate_label.text())
        self.assertIn('X Coordinate', d.center.text())
        d.table.item(0, 1).setText('3')
        for view in (d.front, d.plan):
            self.assertIn('−5.5 | −2.5 | 3.5 | 5.5', view.coordinate_label.text())
            self.assertIn('Centro de selección: −4 m', view.coordinate_label.text())
        d.pw.setText('abc')
        for view in (d.front, d.plan):
            self.assertEqual(view.coordinate_label.text(), '')
