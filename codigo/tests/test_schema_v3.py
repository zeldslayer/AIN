import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from ain.catalog import Catalog, MigrationRequired
from ain.domain import Candidate

TABLES = {
    'dict_revision', 'dict_source', 'dict_member', 'dict_occurrence',
    'dict_revision_source', 'dict_definition', 'dict_definition_revision',
    'dict_occurrence_binding', 'dict_context', 'dict_claim',
    'dict_claim_evidence', 'dict_donor_edge',
}

class SchemaV3Tests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'synthetic.sqlite3'

    def test_new_schema_empty_and_legacy_catalog_compatible(self):
        from ain.catalog_v3 import CatalogV3
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.divisions(), ('Roads', 'Auxiliary Networks', 'Props', 'Decals'))
            self.assertEqual(catalog.create(Candidate('Roads', 'synthetic', 'fixture')).as_id, 'AS-000001')
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute('PRAGMA user_version').fetchone(), (3,))
            self.assertEqual({r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'dict_%' AND type='table'")}, TABLES)
            for table in TABLES:
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone(), (0,))
            self.assertEqual(db.execute('PRAGMA integrity_check').fetchone(), ('ok',))
        with self.assertRaises(MigrationRequired):
            Catalog(self.path)

    def test_v2_open_requires_explicit_migration_without_changes(self):
        from ain.catalog_v3 import CatalogV3
        with Catalog(self.path):
            pass
        before = self.path.read_bytes()
        with self.assertRaises(MigrationRequired):
            CatalogV3(self.path)
        self.assertEqual(self.path.read_bytes(), before)

    def legacy_fixture(self):
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'SYNTHETIC first', 'fixture'))
            catalog.confirm(a.as_id, 1, Candidate('Roads', 'SYNTHETIC revised', 'fixture'))
            catalog.retire(a.as_id)
            catalog.db.execute("INSERT INTO publication_refs VALUES (1,1,'fixture:publication')")
            catalog.db.commit()
        return self.legacy_snapshot(self.path)

    def legacy_snapshot(self, path):
        with closing(sqlite3.connect(path)) as db:
            return {table: db.execute(f'SELECT * FROM {table} ORDER BY rowid').fetchall()
                    for table in ('divisions','assets','revisions','publication_refs','sqlite_sequence')}

    def test_explicit_migration_preserves_history_and_verified_backup(self):
        import hashlib
        from ain.catalog_v3 import CatalogV3, migrate_to_v3
        before = self.legacy_fixture()
        result = migrate_to_v3(self.path)
        self.assertEqual(result.backup_sha256, hashlib.sha256(result.backup_path.read_bytes()).hexdigest())
        self.assertEqual(result.backup_size, result.backup_path.stat().st_size)
        self.assertEqual(self.legacy_snapshot(result.backup_path), before)
        self.assertEqual(self.legacy_snapshot(self.path), before)
        with Catalog(result.backup_path) as legacy:
            self.assertEqual(legacy.get('AS-000001', 1).candidate.name, 'SYNTHETIC first')
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.get('AS-000001').candidate.name, 'SYNTHETIC revised')
            self.assertEqual(catalog.publication_references('AS-000001'), ((1, 'fixture:publication'),))
            self.assertEqual(catalog.active(), ())
            self.assertEqual(catalog.db.execute('PRAGMA foreign_keys').fetchone(), (1,))
            for table in TABLES:
                self.assertEqual(catalog.db.execute(f'SELECT count(*) FROM {table}').fetchone(), (0,))
            self.assertEqual(catalog.create(Candidate('Props','SYNTHETIC next','fixture')).as_id, 'AS-000002')

    def test_rejects_unrecognized_or_partial_schema_before_backup(self):
        from ain.catalog_v3 import migrate_to_v3
        self.legacy_fixture()
        with closing(sqlite3.connect(self.path)) as db:
            db.execute('CREATE TABLE dict_partial(x)')
            db.commit()
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            migrate_to_v3(self.path)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.path.parent.glob('*.bak')), [])

    def test_ddl_failure_rolls_back_and_retains_verified_backup(self):
        from unittest.mock import patch
        from ain.catalog_v3 import migrate_to_v3
        before = self.legacy_fixture()
        real_connect = sqlite3.connect
        seen = []
        def connect(*args, **kwargs):
            db = real_connect(*args, **kwargs)
            if not seen:
                def authorize(action, arg1, arg2, database, trigger):
                    if action == sqlite3.SQLITE_CREATE_TABLE and arg1.startswith('dict_'):
                        seen.append(arg1)
                        if arg1 == 'dict_member':
                            return sqlite3.SQLITE_DENY
                    return sqlite3.SQLITE_OK
                db.set_authorizer(authorize)
            return db
        with patch('ain.catalog_v3.sqlite3.connect', side_effect=connect):
            with self.assertRaises(Exception) as error:
                migrate_to_v3(self.path)
        self.assertIn('dict_revision', seen)
        self.assertIn('dict_member', seen)
        self.assertIn('not authorized', str(error.exception).lower())
        self.assertEqual(self.legacy_snapshot(self.path), before)
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'dict_%'").fetchall(), [])
        backups = list(self.path.parent.glob('*.bak'))
        self.assertEqual(len(backups), 1)
        self.assertEqual(self.legacy_snapshot(backups[0]), before)

    def test_rejects_missing_and_unsupported_versions(self):
        from ain.catalog_v3 import migrate_to_v3
        with self.assertRaises(FileNotFoundError):
            migrate_to_v3(self.path)
        self.assertFalse(self.path.exists())
        for version in (0, 1, 3, 99):
            with self.subTest(version=version):
                with closing(sqlite3.connect(self.path)) as db:
                    db.execute(f'PRAGMA user_version={version}')
                    db.commit()
                before = self.path.read_bytes()
                with self.assertRaises(ValueError):
                    migrate_to_v3(self.path)
                self.assertEqual(self.path.read_bytes(), before)
                self.path.unlink()
        self.assertEqual(list(self.path.parent.glob('*.bak')), [])

    def test_new_schema_rejects_fractional_ordinals_and_invalid_hashes(self):
        from ain.catalog_v3 import CatalogV3
        with CatalogV3(self.path) as catalog:
            db = catalog.db
            for sql in (
                "INSERT INTO dict_revision VALUES (1,NULL,'now','fixture')",
                "INSERT INTO dict_source VALUES ('s','" + 'a'*64 + "','" + 'b'*64 + "','property_document','text','{}',X'61')",
            ):
                db.execute(sql)
            for sql in (
                "INSERT INTO dict_revision VALUES (NULL,1,'now','fixture')",
                "INSERT INTO dict_context VALUES (NULL,'unknown','','unknown','','unknown','')",
                "INSERT INTO dict_source VALUES ('bad','" + 'z'*64 + "','" + 'c'*64 + "','property_document','text','{}',X'61')",
                "INSERT INTO dict_member VALUES ('s',1.5,'name','" + 'a'*64 + "')",
                "INSERT INTO dict_revision VALUES (2,NULL,'now','fixture')",
                "INSERT INTO dict_context VALUES (1,'unknown','invented','unknown','','unknown','')",
                "INSERT INTO dict_definition VALUES ('p','Road','X','accredited','d','s',NULL,NULL,NULL)",
            ):
                with self.subTest(sql=sql), self.assertRaises(sqlite3.IntegrityError):
                    db.execute(sql)
            db.execute("INSERT INTO dict_member VALUES ('s',1,'name',?)", ('a'*64,))
            db.execute("INSERT INTO dict_occurrence VALUES ('s',1,1,0,NULL,'property','Road','X','raw')")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO dict_occurrence VALUES ('s',1,1,1,NULL,'option',NULL,'X','raw')")

    def test_v3_rejects_unknown_version_zero_without_initializing(self):
        from ain.catalog_v3 import CatalogV3
        with closing(sqlite3.connect(self.path)) as db:
            db.execute('CREATE VIEW unknown_view AS SELECT 1')
            db.commit()
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            CatalogV3(self.path)
        self.assertEqual(self.path.read_bytes(), before)

    def test_migration_from_v1_to_v2_remains_independent(self):
        from ain.catalog import migrate
        from ain.catalog_v3 import migrate_to_v3
        with closing(sqlite3.connect(self.path)) as db:
            db.executescript(Path(__file__).with_name('legacy_v1.sql').read_text(encoding='utf-8'))
        migrate(self.path)
        before = self.legacy_snapshot(self.path)
        result = migrate_to_v3(self.path)
        self.assertEqual(self.legacy_snapshot(self.path), before)
        self.assertEqual(self.legacy_snapshot(result.backup_path), before)

    def test_wal_backup_captures_committed_rows(self):
        from ain.catalog_v3 import migrate_to_v3
        self.legacy_fixture()
        with closing(sqlite3.connect(self.path)) as writer:
            self.assertEqual(writer.execute('PRAGMA journal_mode=WAL').fetchone(), ('wal',))
            writer.execute('PRAGMA wal_autocheckpoint=0')
            writer.execute("INSERT INTO publication_refs VALUES (1,2,'fixture:wal')")
            writer.commit()
            before = self.legacy_snapshot(self.path)
            result = migrate_to_v3(self.path)
            self.assertEqual(self.legacy_snapshot(result.backup_path), before)
            self.assertEqual(self.legacy_snapshot(self.path), before)

    def test_backup_failure_prevents_ddl(self):
        from unittest.mock import patch
        from ain.catalog_v3 import migrate_to_v3
        before = self.legacy_fixture()
        with patch('ain.catalog_v3.tempfile.NamedTemporaryFile', side_effect=OSError('synthetic disk failure')):
            with self.assertRaises(OSError):
                migrate_to_v3(self.path)
        self.assertEqual(self.legacy_snapshot(self.path), before)
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'dict_%'").fetchall(), [])

    def test_commit_failure_is_rolled_back(self):
        from unittest.mock import patch
        from ain.catalog_v3 import migrate_to_v3
        before = self.legacy_fixture()
        real_connect = sqlite3.connect
        class FailedCommit(sqlite3.Connection):
            def commit(self):
                raise sqlite3.OperationalError('synthetic commit failure')
        first = True
        def connect(*args, **kwargs):
            nonlocal first
            if first:
                first = False
                kwargs['factory'] = FailedCommit
            return real_connect(*args, **kwargs)
        with patch('ain.catalog_v3.sqlite3.connect', side_effect=connect):
            with self.assertRaisesRegex(sqlite3.OperationalError, 'synthetic commit failure'):
                migrate_to_v3(self.path)
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'dict_%'").fetchall(), [])
        self.assertEqual(self.legacy_snapshot(self.path), before)
        self.assertEqual(self.legacy_snapshot(next(self.path.parent.glob('*.bak'))), before)

    def test_claim_states_and_foreign_keys_are_independent(self):
        from ain.catalog_v3 import CatalogV3
        with CatalogV3(self.path) as catalog:
            db = catalog.db
            db.execute("INSERT INTO dict_revision VALUES (1,NULL,'now','fixture')")
            db.execute("INSERT INTO dict_definition VALUES ('p','Road','X','none','',NULL,NULL,NULL,NULL)")
            db.execute("INSERT INTO dict_definition_revision VALUES (1,'p','active',NULL,NULL,NULL,NULL,NULL,NULL)")
            db.execute("INSERT INTO dict_context VALUES (1,'unknown','','unknown','','unknown','')")
            sql = """INSERT INTO dict_claim
                (rev,claim_no,property_id,context_id,role,availability,applicability,value_state,
                value_type,value_text,verification,effect_state,reason,metric_state)
                VALUES (1,?,'p',?,'definition','unknown','pending',?,?,?,'unknown','unknown','fixture','pending')"""
            for row in ((1,1,'known','bool','false'),(2,1,'known','int','0'),
                        (3,1,'native_none',None,None),(4,1,'absent',None,None)):
                db.execute(sql,row)
            self.assertEqual(db.execute('SELECT value_state,value_type,value_text FROM dict_claim ORDER BY claim_no').fetchall(),
                [('known','bool','false'),('known','int','0'),('native_none',None,None),('absent',None,None)])
            for row in ((5,1,'known','bool','0'),(5,1,'known',None,'0'),(5,1,'absent','int','0'),(5,99,'known','int','0')):
                with self.subTest(row=row), self.assertRaises(sqlite3.IntegrityError):
                    db.execute(sql,row)
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE dict_claim SET metric_state='converted' WHERE claim_no=2")
