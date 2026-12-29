"""VT09–VT10: atomic claim batches and cross-version integrity (synthetic only)."""
from contextlib import closing
from dataclasses import replace
import hashlib
from pathlib import Path
import sqlite3
import tempfile
import unittest

from ain.catalog import Catalog, MigrationRequired
from ain.catalog_v3 import CatalogV3, migrate_to_v3
from ain.domain import Candidate
from test_dictionary_v11 import PROVENANCE, RAW


NEXT = b'property\tLane\tAnother\tNew literal\n'
NEXT_PROVENANCE = dict(PROVENANCE, name='next.tsv')


class DictionaryV24Tests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'synthetic.sqlite3'
        self.context = {axis: {'state': 'known', 'literal': value}
                        for axis, value in (('ai', 'SyntheticAI'), ('family', 'Roads'),
                                            ('elevation', 'Ground'))}

    def claim(self, catalog, source):
        property_id = catalog.query_revision(1)['definitions'][0]['property_id']
        return dict(property_id=property_id, context=self.context, role='definition',
                    availability='present', applicability='unknown', value_state='known',
                    value_type='text', value_text='Synthetic claim', native_unit=None,
                    verification='hypothesis', effect_state='unknown', effect_text=None,
                    observation=None, reason='Synthetic reason', metric_state='unknown',
                    evidence=tuple(dict(source_id=source, member_no=1, record_no=1,
                                        ordinal=0, purpose=purpose, note='Synthetic ' + purpose)
                                   for purpose in ('original', 'context')))

    def asset_history(self, catalog):
        first = catalog.create(Candidate('Roads', 'SYNTHETIC first', 'fixture',
                                         references=('fixture:source',)))
        second = catalog.confirm(first.as_id, 1, replace(first.candidate, name='SYNTHETIC revised'))
        # Fixture only: no public publication writer.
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

    def test_vt09_claim_batch_rollback_reopen_and_retry(self):
        with CatalogV3(self.path) as catalog:
            first, _ = self.asset_history(catalog)
            assets = self.asset_snapshot(catalog, first.as_id)
            source = catalog.import_source(RAW, PROVENANCE, 0)['source_id']
            claim = self.claim(catalog, source)
            self.assertEqual(catalog.register_claims(1, [claim]), 2)
            history = [catalog.query_revision(i) for i in (1, 2)]
            expected = dict(revision=2, claims=(dict(claim, claim_no=1),))
            newer = dict(claim, value_text='Second synthetic declaration')
            batch = [claim, newer]

            def unchanged(current):
                self.assertEqual(current.query_revision('latest'), history[1])
                for i, snapshot in enumerate(history, 1):
                    self.assertEqual(current.query_revision(i), snapshot)
                self.assertEqual(current.query_claims(1, claim['property_id'], self.context),
                                 dict(revision=1, claims=()))
                self.assertEqual(current.query_claims('latest', claim['property_id'], self.context), expected)
                self.assertEqual(self.asset_snapshot(current, first.as_id), assets)
                with self.assertRaises(KeyError):
                    current.query_revision(3)

            for stale in (0, 1, 3, True, 2.0, '2'):
                with self.subTest(stale=stale):
                    with self.assertRaisesRegex(ValueError, 'obsoleta o inválida'):
                        catalog.register_claims(stale, [claim])
                    unchanged(catalog)
            with self.assertRaises(ValueError):
                catalog.register_claims(2, [claim, dict(newer, value_text=None)])
            unchanged(catalog)
            # Real SQLite failure after first new claim and during second evidence.
            catalog.db.execute("""CREATE TEMP TRIGGER fail_vt09
                BEFORE INSERT ON main.dict_claim_evidence
                WHEN NEW.rev=3 AND NEW.claim_no=3
                BEGIN SELECT RAISE(ABORT, 'synthetic late evidence failure'); END""")
            try:
                with self.assertRaisesRegex(sqlite3.IntegrityError, 'synthetic late evidence failure'):
                    catalog.register_claims(2, batch)
            finally:
                catalog.db.execute('DROP TRIGGER fail_vt09')
            unchanged(catalog)
        with CatalogV3(self.path) as catalog:
            unchanged(catalog)
            denied = []

            def deny_commit(action, arg1, arg2, database, trigger):
                if action == sqlite3.SQLITE_TRANSACTION and arg1 == 'COMMIT':
                    denied.append(arg1)
                    return sqlite3.SQLITE_DENY
                return sqlite3.SQLITE_OK

            catalog.db.set_authorizer(deny_commit)
            try:
                with self.assertRaisesRegex(sqlite3.DatabaseError, 'not authorized'):
                    catalog.register_claims(2, batch)
            finally:
                catalog.db.set_authorizer(None)
            self.assertEqual(denied, ['COMMIT'])
            unchanged(catalog)
        with CatalogV3(self.path) as catalog:
            unchanged(catalog)
            self.assertEqual(catalog.register_claims(2, batch), 3)
            successor = dict(revision=3, claims=expected['claims'] +
                             (dict(claim, claim_no=2), dict(newer, claim_no=3)))
            self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context), successor)
            self.assertEqual(catalog.query_revision(3), dict(history[1], revision=3))
        with CatalogV3(self.path) as catalog:
            self.assertEqual(catalog.query_claims(2, claim['property_id'], self.context), expected)
            self.assertEqual(catalog.query_claims(3, claim['property_id'], self.context), successor)
            self.assertEqual(catalog.query_revision(1), history[0])
            self.assertEqual(catalog.query_revision(2), history[1])
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets)

    def test_vt10_explicit_fixture_migration_and_interleaved_legacy_integrity(self):
        with Catalog(self.path) as catalog:
            first, second = self.asset_history(catalog)
            assets = self.asset_snapshot(catalog, first.as_id)
            self.assertEqual(assets[-1], ((1, 'fixture:publication'),))
            for method in ('register_claims', 'query_claims', 'import_source', 'query_revision'):
                self.assertFalse(hasattr(catalog, method))
        original = self.path.read_bytes()
        with self.assertRaises(MigrationRequired):
            CatalogV3(self.path)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.glob('*.bak')), [])
        result = migrate_to_v3(self.path)
        self.assertEqual((result.source_version, result.target_version), (2, 3))
        backup = result.backup_path.read_bytes()
        self.assertEqual(result.backup_sha256, hashlib.sha256(backup).hexdigest())
        self.assertEqual(result.backup_size, len(backup))
        with Catalog(result.backup_path) as catalog:
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets)
            self.assertFalse(hasattr(catalog, 'register_claims'))
        with self.assertRaises(MigrationRequired):
            Catalog(self.path)
        with CatalogV3(self.path) as catalog:
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets)
            source = catalog.import_source(RAW, PROVENANCE, 0)['source_id']
            claim = self.claim(catalog, source)
            snapshot1 = catalog.query_revision(1)
            self.assertEqual(catalog.register_claims(1, [claim]), 2)
            snapshot2 = catalog.query_revision(2)
            imported = catalog.import_source(NEXT, NEXT_PROVENANCE, 2)
            self.assertEqual((imported['revision'], imported['state']), (3, 'new'))
            snapshot3 = catalog.query_revision(3)
            self.assertEqual(catalog.import_source(NEXT, NEXT_PROVENANCE, 3),
                             dict(imported, state='unchanged'))
            self.assertEqual(catalog.register_claims(3, [claim]), 4)
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets)
        with CatalogV3(self.path) as catalog:
            one = (dict(claim, claim_no=1),)
            two = one + (dict(claim, claim_no=2),)
            for i, snapshot, claims in ((1, snapshot1, ()), (2, snapshot2, one),
                                        (3, snapshot3, one), (4, dict(snapshot3, revision=4), two)):
                with self.subTest(revision=i):
                    self.assertEqual(catalog.query_revision(i), snapshot)
                    self.assertEqual(catalog.query_claims(i, claim['property_id'], self.context),
                                     dict(revision=i, claims=claims))
            self.assertEqual(catalog.query_revision('latest'), dict(snapshot3, revision=4))
            self.assertEqual({s['source_id']: s['raw_bytes'] for s in snapshot3['sources']},
                             {source: RAW, imported['source_id']: NEXT})
            self.assertEqual(self.asset_snapshot(catalog, first.as_id), assets)
            self.assertEqual(catalog.get(first.as_id), second)
            self.assertEqual(catalog.create(Candidate('Props', 'SYNTHETIC next', 'fixture')).as_id,
                             'AS-000002')
            self.assertEqual(catalog.query_claims('latest', claim['property_id'], self.context),
                             dict(revision=4, claims=two))
        self.assertEqual(result.backup_path.read_bytes(), backup)
