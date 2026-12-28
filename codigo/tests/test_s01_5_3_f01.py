"""Regression for the real SQLite fixture transaction lifecycle."""
from contextlib import ExitStack, closing
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3
import unittest

from test_s01_5_3 import _fixture_transaction


class FixtureLifecycleTests(unittest.TestCase):
    def test_fixture_commits_rolls_back_and_closes(self):
        with TemporaryDirectory() as tmp, ExitStack() as cleanup:
            path = Path(tmp) / 'synthetic.sqlite3'
            with _fixture_transaction(path) as db:
                cleanup.callback(db.close)
                db.execute('CREATE TABLE fixture (value TEXT)')
                db.execute('INSERT INTO fixture VALUES (?)', ('committed',))
            with self.assertRaisesRegex(sqlite3.ProgrammingError, 'closed database'):
                db.execute('SELECT 1')
            with self.assertRaisesRegex(RuntimeError, 'rollback fixture'):
                with _fixture_transaction(path) as failed:
                    cleanup.callback(failed.close)
                    failed.execute('INSERT INTO fixture VALUES (?)', ('rolled back',))
                    raise RuntimeError('rollback fixture')
            with self.assertRaisesRegex(sqlite3.ProgrammingError, 'closed database'):
                failed.execute('SELECT 1')
            with closing(sqlite3.connect(path)) as check:
                self.assertEqual(check.execute('SELECT value FROM fixture').fetchall(),
                                 [('committed',)])
