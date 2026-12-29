"""Public use-case boundary; SQLite is the only master."""
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path
import json
import sqlite3
from .domain import Candidate, Revision, DIVISIONS, json_text

SCHEMA_VERSION = 2
SCHEMA = (
    'CREATE TABLE divisions(name TEXT PRIMARY KEY)',
    'CREATE TABLE assets(id INTEGER PRIMARY KEY AUTOINCREMENT, division TEXT NOT NULL REFERENCES divisions(name), retired INTEGER NOT NULL DEFAULT 0 CHECK(retired IN (0,1)))',
    "CREATE TABLE revisions(asset_id INTEGER NOT NULL REFERENCES assets(id), revision INTEGER NOT NULL CHECK(revision>0), payload TEXT NOT NULL, production_state TEXT NOT NULL DEFAULT 'Propuesto', confirmed_at TEXT, PRIMARY KEY(asset_id,revision))",
    "CREATE TABLE publication_refs(asset_id INTEGER NOT NULL, revision INTEGER NOT NULL, reference TEXT NOT NULL, PRIMARY KEY(asset_id,revision,reference), FOREIGN KEY(asset_id,revision) REFERENCES revisions(asset_id,revision))",
)


class MigrationRequired(ValueError):
    pass


class Catalog:
    schema_version = SCHEMA_VERSION
    schema = SCHEMA
    empty_schema_query = "SELECT name FROM sqlite_master WHERE type='table'"

    def __init__(self, path):
        self.path = Path(path)
        self.db = sqlite3.connect(self.path)
        self.db.execute('PRAGMA foreign_keys=ON')
        try:
            version = self.db.execute('PRAGMA user_version').fetchone()[0]
            if version == 0 and not self.db.execute(self.empty_schema_query).fetchone():
                with self.transaction():
                    for sql in self.schema:
                        self.db.execute(sql)
                    self.db.executemany('INSERT INTO divisions VALUES (?)', [(x,) for x in DIVISIONS])
                    self.db.execute(f'PRAGMA user_version={self.schema_version}')
            elif version != self.schema_version:
                raise MigrationRequired(f'Esquema {version}: requiere migración explícita o versión compatible')
        except BaseException:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.db.close()

    @contextmanager
    def transaction(self):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            yield
            self.db.commit()
        except BaseException:
            self.db.rollback()
            raise

    def divisions(self):
        return tuple(row[0] for row in self.db.execute('SELECT name FROM divisions ORDER BY rowid'))

    @staticmethod
    def _number(as_id):
        if not isinstance(as_id, str) or not as_id.startswith('AS-') or not as_id[3:].isascii() or not as_id[3:].isdigit():
            raise ValueError('AS inválido')
        number = int(as_id[3:])
        if as_id != f'AS-{number:06d}' or number <= 0:
            raise ValueError('AS inválido')
        return number

    def create(self, candidate):
        with self.transaction():
            asset_id = self.db.execute('INSERT INTO assets(division) VALUES (?)', (candidate.division,)).lastrowid
            self._insert(asset_id, 1, candidate)
            # Decode before commit so an unreadable revision cannot survive an error.
            return self.get(f'AS-{asset_id:06d}')

    def _insert(self, asset_id, revision, candidate):
        self.db.execute('INSERT INTO revisions(asset_id,revision,payload,confirmed_at) VALUES (?,?,?,CURRENT_TIMESTAMP)',
                        (asset_id, revision, json_text(candidate.payload())))

    def get(self, as_id, revision=None):
        number = self._number(as_id)
        row = self.db.execute('SELECT a.division,r.revision,r.payload,r.production_state FROM assets a JOIN revisions r ON a.id=r.asset_id WHERE a.id=? AND (? IS NULL OR r.revision=?) ORDER BY r.revision DESC LIMIT 1', (number, revision, revision)).fetchone()
        if row is None:
            raise KeyError(as_id)
        return Revision(as_id, row[1], Candidate.from_payload(row[0], json.loads(row[2])), row[3])

    def confirm(self, as_id, expected_revision, candidate):
        number = self._number(as_id)
        with self.transaction():
            previous = self.get(as_id)
            if self.db.execute('SELECT retired FROM assets WHERE id=?', (number,)).fetchone()[0]:
                raise ValueError('AS retirado')
            if previous.revision != expected_revision:
                raise ValueError('Revisión obsoleta; reabrir antes de confirmar')
            if previous.candidate.division != candidate.division:
                raise ValueError('La división no se modifica en AIN-01')
            # A caller built against the previous interface omits classification;
            # omission is not a request to erase an explicitly stored Datum.
            retained = {key: getattr(previous.candidate, key)
                        for key in ('family', 'ai', 'shader')
                        if candidate.classification_field_absent(key)}
            if 'family' in retained:
                retained['family_reference'] = previous.candidate.family_reference
            if candidate.observations is None:
                retained['observations'] = previous.candidate.observations
            candidate = replace(candidate, **retained)
            if previous.candidate.family.state == 'conocido' and (
                    candidate.family.state != 'conocido' or candidate.family.value != previous.candidate.family.value):
                raise ValueError('La familia conocida no se reclasifica en S01')
            if (candidate.family.state == 'conocido' and
                    previous.candidate.family.state not in ('desconocido', 'conocido')):
                raise ValueError('Primera asignación de familia requiere estado desconocido')
            if json_text(previous.candidate.payload()) != json_text(candidate.payload()):
                self._insert(number, expected_revision + 1, candidate)
            return self.get(as_id)

    def retire(self, as_id):
        with self.transaction():
            self.get(as_id)
            self.db.execute('UPDATE assets SET retired=1 WHERE id=?', (self._number(as_id),))

    def active(self):
        return tuple(self.get(f'AS-{row[0]:06d}') for row in self.db.execute('SELECT id FROM assets WHERE retired=0 ORDER BY id'))

    def publication_references(self, as_id):
        self.get(as_id)
        return tuple(self.db.execute('SELECT revision,reference FROM publication_refs WHERE asset_id=? ORDER BY revision,reference', (self._number(as_id),)))


def migrate(path):
    """Explicit v1 -> v2; backup under write reservation before schema changes."""
    from datetime import datetime, timezone
    from contextlib import closing
    path = Path(path).resolve(strict=True)
    backup = path.with_name(path.name + '.pre-v2-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ') + '.bak')
    with closing(sqlite3.connect(path)) as db:
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('BEGIN IMMEDIATE')
        try:
            if db.execute('PRAGMA user_version').fetchone()[0] != 1:
                raise ValueError('Solo se admite migración explícita v1 → v2')
            if db.execute('PRAGMA foreign_key_check').fetchone():
                raise ValueError('Relaciones de origen inválidas')
            with backup.open('xb'):
                pass
            with closing(sqlite3.connect(path)) as source, closing(sqlite3.connect(backup)) as target:
                source.backup(target)
                if target.execute('PRAGMA integrity_check').fetchone() != ('ok',):
                    raise ValueError('Copia no íntegra; no se migra')
            db.execute('ALTER TABLE revisions ADD COLUMN confirmed_at TEXT')
            db.execute('PRAGMA user_version=2')
            if db.execute('PRAGMA foreign_key_check').fetchone():
                raise ValueError('Relaciones inválidas después de migrar')
            db.commit()
        except BaseException:
            db.rollback()
            raise
    return backup
