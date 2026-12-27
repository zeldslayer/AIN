"""REV-11-F01: readable diagnostics, preserving the Ground editor contract."""
import os
import unittest


class Rev11F01Tests(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        self.app = QApplication.instance() or QApplication([])

    def dialog(self, pw, strips):
        from ain.ground import Ground
        from ain.ground_gui import GroundDialog
        d = GroundDialog(None, Ground(pw, strips))
        self.addCleanup(d.reject)
        return d

    def test_human_messages_keep_raw_codes_in_detail(self):
        from ain.ground import Strip
        d = self.dialog('0.5', (Strip('private-a-123', 'Acera', '-1'),
                              Strip('private-b-456', 'Acera', '2', '3'),
                              Strip('mark-789', 'Marca', '1', marking=True),
                              Strip('curb-012', 'Bordillo', '1', integrated_curb=True)))
        d.insert_width.setText('1')
        visible = d.notice.text()
        for phrase in ('Ancho total fuera del rango de 8 a 64 m.',
                       'PW inferior a 1,5 m.',
                       'Franja 1 — Acera: Hay dimensiones negativas.',
                       'Franja 2 — Acera: El ancho útil más el resguardo supera el ancho físico.',
                       'Franja 3 — Marca: La marca debe tener ancho cero.',
                       'Franja 4 — Bordillo: El bordillo integrado debe tener ancho cero.'):
            self.assertIn(phrase, visible.splitlines())
        for raw in ('W_FUERA_RANGO', 'PW_SUBMINIMO', 'ANCHO_NEGATIVO:private-a-123',
                    'ANCHO_UTIL_RESGUARDO:private-b-456', 'MARCA_CON_ANCHO:mark-789',
                    'BORDILLO_INTEGRADO_CON_ANCHO:curb-012'):
            self.assertNotIn(raw, visible)
            self.assertIn(raw, d.notice.toolTip())
        self.assertTrue(d.ok_button.isEnabled())
        d.pw.setText('abc')
        self.assertIn('ERROR', d.notice.text())
        self.assertNotIn('private-a-123', d.notice.toolTip())
        self.assertFalse(d.ok_button.isEnabled())

    def test_many_diagnostics_can_be_read_without_hiding_apply(self):
        from ain.ground import Strip
        d = self.dialog('-1', tuple(Strip(f'id-{i}', f'Franja larga {i}', '-1') for i in range(15)))
        d.resize(720, 460)
        d.show()
        self.app.processEvents()
        self.assertIn('El ancho total debe ser positivo.', d.notice.text())
        self.assertIn('PW negativo o igual o superior al semiancho (HW).', d.notice.text())
        self.assertIn('Franja 15 — Franja larga 14:', d.notice.text())
        self.assertGreater(d.notice.verticalScrollBar().maximum(), 0)
        self.assertEqual(d.notice.horizontalScrollBar().maximum(), 0)
        self.assertTrue(d.notice.isVisible())
        self.assertTrue(d.ok_button.isVisible())
        self.assertTrue(d.rect().contains(d.ok_button.geometry()))
        self.assertTrue(d.ok_button.isEnabled())
        self.assertTrue(d.notice.isReadOnly())
        d.notice.verticalScrollBar().setValue(d.notice.verticalScrollBar().maximum())
        self.assertEqual(d.notice.verticalScrollBar().value(), d.notice.verticalScrollBar().maximum())
        d.pw.setText('abc')
        self.assertEqual(d.notice.verticalScrollBar().value(), 0)
        self.assertFalse(d.ok_button.isEnabled())
