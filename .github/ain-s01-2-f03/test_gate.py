import unittest
import gate

class F03GateTests(unittest.TestCase):
    def setUp(self):
        self.base={p:('100644','blob','old') for p in gate.MODIFIED|{'codigo/ain/catalog.py','codigo/tests/test_s01_persistence_f02.py','.github/ain-s01-2-f02/gate.py','continuidad/planes/old.json'}}
        self.head={**self.base,**{p:('100644','blob','new') for p in gate.ADDED|gate.MODIFIED}}
    def test_exact_overlay(self):
        gate.validate_diff(self.base,self.head)
    def test_protected_blob_changes(self):
        for p in set(self.base)-gate.MODIFIED:
            with self.subTest(p=p), self.assertRaises(ValueError):
                gate.validate_diff(self.base,{**self.head,p:('100644','blob','new')})
    def test_unexpected_file(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,'extra':('100644','blob','new')})
    def test_deleted_file(self):
        for p in ('codigo/ain/catalog.py',gate.PROFILE):
            with self.subTest(p=p), self.assertRaises(ValueError):
                gate.validate_diff(self.base,{k:v for k,v in self.head.items() if k!=p})
    def test_wrong_mode(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,gate.PROFILE:('100755','blob','new')})
    def test_missing_modification(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,'INICIO_SIGUIENTE_CHAT.md':self.base['INICIO_SIGUIENTE_CHAT.md']})
