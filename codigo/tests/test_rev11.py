"""REV-11: field-level diagnostics through existing GroundDialog widgets."""
import unittest
import os


class Rev11Tests(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundDialog
        self.app = QApplication.instance() or QApplication([])
        self.d = GroundDialog(None, Ground('1.5', (Strip('a', 'A', '4'), Strip('b', 'B', '4'))))
        self.addCleanup(self.d.reject)
        self.d.insert_width.setText('1')

    def test_pw_error_warning_and_recovery(self):
        d = self.d
        normal = d.pw.styleSheet()
        d.pw.setText('abc')
        self.assertIn('ERROR', d.pw.toolTip())
        self.assertIn('3.25', d.pw.toolTip())
        error = d.pw.styleSheet()
        self.assertIn('border', error)
        self.assertNotEqual(error, normal)
        self.assertFalse(d.ok_button.isEnabled())
        d.pw.setText('0.5')
        self.assertIn('ADVERTENCIA', d.pw.toolTip())
        self.assertIn('1,5', d.pw.toolTip())
        self.assertNotEqual(d.pw.styleSheet(), error)
        self.assertTrue(d.ok_button.isEnabled())
        d.pw.setText('4')
        self.assertIn('Half Width', d.pw.toolTip())
        self.assertTrue(d.ok_button.isEnabled())
        d.pw.setText('1.5')
        self.assertEqual(d.pw.styleSheet(), normal)
        self.assertNotIn('ADVERTENCIA', d.pw.toolTip())
        self.assertIs(d.notice.parent(), d)

    def test_table_and_inspector_errors_follow_selection_and_clear(self):
        d = self.d
        d.table.setCurrentCell(0, 0)
        d.inspector[1].setText('abc')
        self.assertIn('ERROR', d.table.item(0, 1).toolTip())
        self.assertIn('3.25', d.inspector[1].toolTip())
        self.assertIn('border', d.inspector[1].styleSheet())
        self.assertFalse(d.ok_button.isEnabled())
        d.table.setCurrentCell(1, 0)
        self.assertNotIn('ERROR', d.inspector[1].toolTip())
        d.table.item(1, 4).setText('2')
        self.assertIn('0', d.inspector[4].toolTip())
        self.assertIn('ERROR', d.table.item(1, 4).toolTip())
        d.table.setCurrentCell(0, 0)
        self.assertIn('ERROR', d.inspector[1].toolTip())
        d.inspector[1].setText('4')
        self.assertFalse(d.ok_button.isEnabled())
        d.table.item(1, 4).setText('0')
        self.assertTrue(d.ok_button.isEnabled())
        self.assertNotIn('ERROR', d.inspector[1].toolTip())

    def test_dimensional_warnings_do_not_block_apply(self):
        d = self.d
        d.table.setCurrentCell(0, 0)
        d.inspector[1].setText('-1')
        self.assertIn('ADVERTENCIA', d.inspector[1].toolTip())
        self.assertIn('negativ', d.inspector[1].toolTip())
        self.assertTrue(d.ok_button.isEnabled())
        d.inspector[1].setText('4')
        d.inspector[2].setText('3')
        d.inspector[3].setText('2')
        for col in (2, 3):
            self.assertIn('ADVERTENCIA', d.table.item(0, col).toolTip())
            self.assertIn('supera', d.inspector[col].toolTip())
        self.assertTrue(d.ok_button.isEnabled())
        d.inspector[3].setText('1')
        self.assertNotIn('ADVERTENCIA', d.inspector[2].toolTip())
        d.inspector[4].setText('1')
        self.assertIn('ADVERTENCIA', d.inspector[4].toolTip())
        self.assertTrue(d.ok_button.isEnabled())
        d.inspector[4].setText('0')
        self.assertNotIn('ADVERTENCIA', d.inspector[4].toolTip())

    def test_insertion_error_and_incompatible_zone_do_not_block_draft(self):
        d = self.d
        d.insert_width.setText('abc')
        self.assertIn('ERROR', d.insert_width.toolTip())
        self.assertIn('3.25', d.insert_width.toolTip())
        self.assertIn('border', d.insert_width.styleSheet())
        self.assertFalse(d.insert_button.isEnabled())
        self.assertTrue(d.ok_button.isEnabled())
        d.zone.setCurrentText('C')
        d.insert_width.setText('1')
        self.assertTrue(d.insert_button.isEnabled())
        self.assertNotIn('ERROR', d.insert_width.toolTip())
        d.zone.setCurrentText('PW izquierdo')
        d.insert_width.setText('0')
        # The existing geometry permits a zero-width mark at some locations;
        # use an empty valid ground with PW=0 and a central insertion to find a
        # genuinely incompatible zone without redefining the insertion rule.
        from ain.ground import Ground
        from ain.ground_gui import GroundDialog
        empty = GroundDialog(None, Ground('0'))
        self.addCleanup(empty.reject)
        empty.zone.setCurrentText('PW izquierdo')
        empty.insert_width.setText('1')
        self.assertFalse(empty.insert_button.isEnabled())
        self.assertIn('zona solicitada', empty.insert_width.toolTip())
        self.assertTrue(empty.ok_button.isEnabled())
        empty.zone.setCurrentText('C')
        self.assertTrue(empty.insert_button.isEnabled())
        self.assertNotIn('zona solicitada', empty.insert_width.toolTip())
