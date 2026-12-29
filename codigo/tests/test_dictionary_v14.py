"""V1 acceptance at the catalog boundary; every database is synthetic."""
from contextlib import closing
from dataclasses import replace
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from ain.catalog import Catalog, MigrationRequired
from ain.catalog_v3 import CatalogV3, migrate_to_v3
from ain.domain import Candidate
from test_dictionary_v11 import PROVENANCE, RAW


NEXT = b'property\tLane\tAnother\tNew literal\n'
NEXT_PROVENANCE = dict(PROVENANCE, name='next.tsv')


class DictionaryV14Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'

    def assert_revision_one_unchanged(self, catalog, snapshot):
        self.assertEqual(catalog.query_revision('latest'), snapshot)
        self.assertEqual(catalog.query_revision(1), snapshot)
        with self.assertRaises(KeyError):
            catalog.query_revision(2)

    def create_asset_history(self, catalog):
        first = catalog.create(Candidate('Roads', 'SYNTHETIC first', 'fixture',
                                         references=('fixture:source',)))
        second = catalog.confirm(first.as_id, 1, replace(first.candidate, name='SYNTHETIC revised'))
        # Fixture setup only; publication does not have a public writer.
        with closing(sqlite3.connect(self.path)) as fixture:
            fixture.execute('PRAGMA foreign_keys=ON')
            fixture.execute('INSERT INTO publication_refs VALUES (1,1,?)', ('fixture:publication',))
            fixture.commit()
        return first, second

    @staticmethod
    def asset_snapshot(catalog, as_id):
        return (catalog.divisions(), catalog.active(), catalog.get(as_id, 1),
                catalog.get(as_id, 2), catalog.get(as_id),
                catalog.publication_references(as_id))

    def test_t09_reject_invalid_source_and_provenance_without_mutation(self):
        invalid_raw = (
            b'\xff', b'\xef\xbb\xbf' + NEXT, b'property\tLane\tName\tde\x00sc',
            b'property\tLane\tName', b'property\tOther\tName\tdesc',
            b'property\tLane\t\tdesc', b'property\tLane\tName\tdesc\t',
            b'heading\ta\tb', b'unknown\tvalue', b'heading\ta\rb',
            NEXT + b'unknown\tvalue',
            'property\tLane\tName\tdesc',
        )
        invalid_provenance = (
            {k: v for k, v in PROVENANCE.items() if k != 'name'},
            dict(PROVENANCE, extra='unexpected'),
            dict(PROVENANCE, version=True), dict(PROVENANCE, version=2),
            dict(PROVENANCE, name=''), dict(PROVENANCE, method=None),
            dict(PROVENANCE, edition=1), dict(PROVENANCE, origin_date='2026-02-30'),
            dict(PROVENANCE, origin_date='20261229'),
            dict(PROVENANCE, source_kind='other'), dict(PROVENANCE, format='csv'),
            dict(PROVENANCE, dialect='real-tsv'), dict(PROVENANCE, encoding='latin-1'),
        )
        with CatalogV3(self.path) as catalog:
            catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_revision(1)
            for raw, provenance in (
                    [(raw, PROVENANCE) for raw in invalid_raw] +
                    [(NEXT, provenance) for provenance in invalid_provenance]):
                with self.subTest(raw=raw, provenance=provenance):
                    with self.assertRaises(ValueError):
                        catalog.import_source(raw, provenance, 1)
                    self.assert_revision_one_unchanged(catalog, before)
        with CatalogV3(self.path) as catalog:
            self.assert_revision_one_unchanged(catalog, before)
            result = catalog.import_source(NEXT, NEXT_PROVENANCE, 1)
            self.assertEqual(result['revision'], 2)
            after = catalog.query_revision(2)
            self.assertCountEqual([s['raw_bytes'] for s in after['sources']], [RAW, NEXT])
            self.assertEqual(catalog.query_revision(1), before)

    def test_t10_stale_revision_rejected_even_for_duplicate(self):
        with CatalogV3(self.path) as catalog:
            first = catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_revision(1)
            for raw, provenance in ((RAW, PROVENANCE), (NEXT, NEXT_PROVENANCE)):
                for expected in (0, 2, -1, True, 1.0, '1'):
                    with self.subTest(raw=raw, expected=expected):
                        with self.assertRaisesRegex(ValueError, 'obsoleta o inválida'):
                            catalog.import_source(raw, provenance, expected)
                        self.assert_revision_one_unchanged(catalog, before)
        with CatalogV3(self.path) as catalog:
            self.assert_revision_one_unchanged(catalog, before)
            self.assertEqual(catalog.import_source(RAW, PROVENANCE, 1), {
                'revision': 1, 'source_id': first['source_id'], 'state': 'unchanged'})
            self.assert_revision_one_unchanged(catalog, before)
            self.assertEqual(catalog.import_source(NEXT, NEXT_PROVENANCE, 1)['revision'], 2)
            self.assertEqual(catalog.query_revision(1), before)

    def test_t11_write_and_commit_failures_rollback_and_allow_retry(self):
        with CatalogV3(self.path) as catalog:
            first, second = self.create_asset_history(catalog)
            assets_before = self.asset_snapshot(catalog, first.as_id)
            self.assertEqual(assets_before[-1], ((1, 'fixture:publication'),))
            catalog.import_source(RAW, PROVENANCE, 0)
            before = catalog.query_revision(1)
            statements = []
            denied = []

            def authorize(action, table, column, database, trigger):
                if action == sqlite3.SQLITE_INSERT and table == 'dict_occurrence':
                    denied.append(table)
                    return sqlite3.SQLITE_DENY
                return sqlite3.SQLITE_OK

            catalog.db.set_trace_callback(statements.append)
            catalog.db.set_authorizer(authorize)
            try:
                with self.assertRaisesRegex(sqlite3.DatabaseError, 'not authorized'):
                    catalog.import_source(NEXT, NEXT_PROVENANCE, 1)
            finally:
                catalog.db.set_authorizer(None)
                catalog.db.set_trace_callback(None)
            self.assertEqual(denied, ['dict_occurrence'])
            self.assertTrue(any(sql.startswith('INSERT INTO dict_source') for sql in statements))
            self.assert_revision_one_unchanged(catalog, before)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets_before)

        class FailingCommit(sqlite3.Connection):
            armed = False
            failed = False

            def commit(self):
                if self.armed:
                    self.failed = True
                    raise sqlite3.OperationalError('synthetic commit failure')
                super().commit()

        real_connect = sqlite3.connect

        def connect_fixture(*args, **kwargs):
            if args[0] == self.path:
                kwargs['factory'] = FailingCommit
            return real_connect(*args, **kwargs)

        with patch('sqlite3.connect', side_effect=connect_fixture):
            catalog = CatalogV3(self.path)
        with catalog:
            self.assert_revision_one_unchanged(catalog, before)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets_before)
            catalog.db.armed = True
            try:
                with self.assertRaisesRegex(sqlite3.OperationalError, 'synthetic commit failure'):
                    catalog.import_source(NEXT, NEXT_PROVENANCE, 1)
            finally:
                catalog.db.armed = False
            self.assertTrue(catalog.db.failed)
            self.assert_revision_one_unchanged(catalog, before)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets_before)
        with CatalogV3(self.path) as catalog:
            self.assert_revision_one_unchanged(catalog, before)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets_before)
            result = catalog.import_source(NEXT, NEXT_PROVENANCE, 1)
            self.assertEqual((result['revision'], result['state']), (2, 'new'))
            successor = catalog.query_revision(2)
            self.assertCountEqual([s['raw_bytes'] for s in successor['sources']], [RAW, NEXT])
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets_before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision('latest'), successor)
            self.assertEqual(catalog.query_revision(1), before)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets_before)
            self.assertEqual(catalog.get(first.as_id), second)
            self.assertEqual(catalog.create(Candidate('Props', 'SYNTHETIC next', 'fixture')).as_id,
                             'AS-000002')

    def test_t12_v2_stays_legacy_explicit_migration_preserves_assets_and_refs(self):
        with Catalog(self.path) as catalog:
            first, second = self.create_asset_history(catalog)
            before = self.asset_snapshot(catalog, first.as_id)
            self.assertEqual(before[-1], ((1, 'fixture:publication'),))
            self.assertFalse(hasattr(catalog, 'import_source'))
            self.assertFalse(hasattr(catalog, 'query_revision'))
        original = self.path.read_bytes()
        with Catalog(self.path) as catalog:
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), before)
            self.assertFalse(hasattr(catalog, 'import_source'))
        with self.assertRaises(MigrationRequired):
            CatalogV3(self.path)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.glob('*.bak')), [])

        result = migrate_to_v3(self.path)
        with Catalog(result.backup_path) as backup:
            self.assertEqual(self.asset_snapshot(backup, first.as_id), before)
            self.assertFalse(hasattr(backup, 'import_source'))
        with self.assertRaises(MigrationRequired):
            Catalog(self.path)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), before)
            imported = catalog.import_source(RAW, PROVENANCE, 0)
            self.assertEqual((imported['revision'], imported['state']), (1, 'new'))
            snapshot = catalog.query_revision(1)
            self.assertEqual(snapshot['sources'], ({
                'source_id': imported['source_id'], 'raw_bytes': RAW, 'provenance': PROVENANCE},))
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), before)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_revision('latest'), snapshot)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), before)
            self.assertEqual(catalog.get(first.as_id), second)
            self.assertEqual(catalog.create(Candidate('Props', 'SYNTHETIC next', 'fixture')).as_id,
                             'AS-000002')
