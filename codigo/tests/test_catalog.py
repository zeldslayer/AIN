import tempfile
import unittest
from pathlib import Path
from ain.catalog import Catalog
from ain.domain import Candidate, Datum


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / 'catalog.sqlite3'

    def test_create_confirm_reopen(self):
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.divisions(), ('Roads', 'Auxiliary Networks', 'Props', 'Decals'))
            first = catalog.create(Candidate('Roads', 'SYNTHETIC A', 'fixture'))
            self.assertEqual((first.as_id, first.revision), ('AS-000001', 1))
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get(first.as_id), first)

    def test_identity_history_and_retirement(self):
        from dataclasses import replace
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'SYNTHETIC A', 'fixture'))
            b = catalog.confirm(a.as_id, a.revision, replace(a.candidate, name='B', code='DEMO', regions=('PE',), width=Datum('conocido', '8.0')))
            self.assertEqual((b.as_id, b.revision), (a.as_id, 2))
            self.assertEqual(catalog.get(a.as_id, 1), a)
            self.assertEqual(catalog.confirm(b.as_id, 2, b.candidate), b)
            catalog.retire(a.as_id)
            c = catalog.create(Candidate('Props', 'SYNTHETIC C', 'fixture'))
            self.assertEqual(c.as_id, 'AS-000002')
            self.assertEqual(catalog.get(a.as_id), b)
            with self.assertRaises(ValueError):
                catalog.confirm(a.as_id, 2, a.candidate)

    def test_data_states_original_and_adaptation_survive_reopen(self):
        from dataclasses import replace
        states = (Datum('conocido', 0), Datum('conocido', False), Datum('conocido', None),
                  Datum('desconocido', reason='no observation'), Datum('no aplicable', reason='synthetic context'),
                  Datum('pendiente', reason='decision needed', candidate='8.7'))
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'SYNTHETIC states', 'fixture',
                original=Datum('conocido', '8.76'), geometry={'synthetic': True}, references=('fixture:1',)))
            for datum in states:
                a = catalog.confirm(a.as_id, a.revision, replace(a.candidate, adaptation=datum))
        with Catalog(self.path) as catalog:
            for i, datum in enumerate(states, 2):
                c = catalog.get(a.as_id, i).candidate
                self.assertEqual(c.adaptation.to_dict(), datum.to_dict())
                self.assertIs(type(c.adaptation.value), type(datum.value))
                self.assertEqual(c.original.value, '8.76')
                self.assertEqual(c.geometry, {'synthetic': True})
                self.assertEqual(c.references, ('fixture:1',))

    def test_failure_after_insert_rolls_back_and_stale_write_rejected(self):
        from dataclasses import replace
        with Catalog(self.path) as catalog:
            a = catalog.create(Candidate('Roads', 'SYNTHETIC A', 'fixture'))
            bad = Candidate('Roads', 'SYNTHETIC invalid', 'fixture')
            bad.geometry['invalid'] = 1.25  # serialization fails after asset insert
            with self.assertRaises(ValueError):
                catalog.create(bad)
            self.assertEqual(catalog.active(), (a,))
            with self.assertRaises(KeyError):
                catalog.get('AS-000002')
            b = catalog.confirm(a.as_id, 1, replace(a.candidate, name='B'))
            with self.assertRaises(ValueError):
                catalog.confirm(a.as_id, 1, a.candidate)
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.active(), (b,))

    def test_migration_explicit_backup_history_and_publication_reference(self):
        from contextlib import closing
        import sqlite3
        import json
        from ain.catalog import migrate, MigrationRequired
        # Synthetic previous schema, not a previously released AIN database.
        legacy = Path(__file__).with_name('legacy_v1.sql')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executescript(legacy.read_text(encoding='utf-8'))
            for i in (1, 2):
                payload = Candidate('Roads', f'SYNTHETIC revision {i}', 'fixture', references=('fixture:source',)).payload()
                db.execute('INSERT INTO revisions(asset_id,revision,payload) VALUES (1,?,?)', (i, json.dumps(payload)))
            db.execute("INSERT INTO publication_refs VALUES (1,1,'fixture:publication')")
        with self.assertRaises(MigrationRequired):
            Catalog(self.path)
        backup = migrate(self.path)
        self.assertTrue(backup.is_file())
        with closing(sqlite3.connect(backup)) as db, db:
            self.assertEqual(db.execute('PRAGMA user_version').fetchone()[0], 1)
            self.assertEqual(db.execute('SELECT count(*) FROM revisions').fetchone()[0], 2)
            self.assertEqual(db.execute('SELECT reference FROM publication_refs').fetchone()[0], 'fixture:publication')
        with Catalog(self.path) as catalog:
            self.assertEqual(catalog.get('AS-000001', 1).candidate.name, 'SYNTHETIC revision 1')
            self.assertEqual(catalog.get('AS-000001').revision, 2)
            self.assertEqual(catalog.publication_references('AS-000001'), ((1, 'fixture:publication'),))
            self.assertEqual(catalog.get('AS-000001').candidate.references, ('fixture:source',))
            self.assertEqual(catalog.create(Candidate('Decals', 'SYNTHETIC next', 'fixture')).as_id, 'AS-000002')
