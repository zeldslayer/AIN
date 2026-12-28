import unittest
import gate

class F02GateTests(unittest.TestCase):
    def setUp(self):
        self.base={p:('100644','blob','old') for p in gate.MODIFIED | {'protected', 'codigo/tests/test_s01_persistence.py'}}
        self.head={**self.base,**{p:('100644','blob','new') for p in gate.ADDED | gate.MODIFIED}}

    def test_exact_overlay(self):
        gate.validate_diff(self.base,self.head)

    def test_extra_file_rejected(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,'extra':('100644','blob','x')})

    def test_deleted_history_rejected(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{p:x for p,x in self.head.items() if p!='protected'})

    def test_existing_test_changed_rejected(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,'codigo/tests/test_s01_persistence.py':('100644','blob','x')})

    def test_missing_addition_rejected(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{p:x for p,x in self.head.items() if p!=gate.PROFILE})

    def test_missing_modification_rejected(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,'codigo/ain/catalog.py':self.base['codigo/ain/catalog.py']})

    def test_mode_change_rejected(self):
        with self.assertRaises(ValueError):
            gate.validate_diff(self.base,{**self.head,gate.PROFILE:('100755','blob','new')})

    def test_ddl_or_migration_change_is_rejected(self):
        base={'codigo/ain/catalog.py':b'SCHEMA_VERSION = 2\nclass MigrationRequired:\n    pass\ndef migrate():\n    pass\n',
              'INICIO_SIGUIENTE_CHAT.md':b'history'}
        gate.verify_payload_contract(base,base)
        for old,new in ((b'VERSION = 2',b'VERSION = 3'),(b'def migrate():\n    pass',b'def migrate():\n    return 1')):
            modified={**base,'codigo/ain/catalog.py':base['codigo/ain/catalog.py'].replace(old,new)}
            with self.assertRaises(ValueError):
                gate.verify_payload_contract(base,modified)

    def test_history_must_be_preserved_as_suffix(self):
        base={'codigo/ain/catalog.py':b'SCHEMA_VERSION = 2\nclass MigrationRequired:\n    pass\ndef migrate():\n    pass\n',
              'INICIO_SIGUIENTE_CHAT.md':b'history'}
        gate.verify_payload_contract(base,{**base,'INICIO_SIGUIENTE_CHAT.md':b'new\nhistory'})
        with self.assertRaises(ValueError):
            gate.verify_payload_contract(base,{**base,'INICIO_SIGUIENTE_CHAT.md':b'new'})
