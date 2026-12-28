import unittest
from gate import ADDED, MODIFIED, validate_diff

class GateTests(unittest.TestCase):
    def setUp(self):
        self.base={'INICIO_SIGUIENTE_CHAT.md':('100644','blob','old'),
                   'codigo/ain/catalog.py':('100644','blob','catalog'),
                   'codigo/ain/domain.py':('100644','blob','domain'),
                   'codigo/ain/families.py':('100644','blob','families'),
                   'codigo/tests/test_catalog.py':('100644','blob','tests'),
                   'continuidad/cierres/AIN-S01-RATIFICACION.json':('100644','blob','sealed')}
        self.candidate=dict(self.base)
        self.candidate.update({p:('100644','blob','new') for p in ADDED|MODIFIED})
    def test_exact_overlay(self):
        validate_diff(self.base,self.candidate)
    def test_product_rejected(self):
        self.candidate['codigo/ain/families.py']=('100644','blob','modified')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_test_change_rejected(self):
        self.candidate['codigo/tests/test_catalog.py']=('100644','blob','modified')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_history_rejected(self):
        self.candidate['continuidad/cierres/AIN-S01-RATIFICACION.json']=('100644','blob','modified')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_extra_rejected(self):
        self.candidate['extra']=('100644','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_missing_rejected(self):
        del self.candidate['codigo/tests/test_s01_persistence.py']
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_mode_rejected(self):
        self.candidate[next(iter(ADDED))]=('100755','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)

if __name__=='__main__': unittest.main()
