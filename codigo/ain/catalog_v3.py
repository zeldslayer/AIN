"""Opt-in catalog v3 and explicit, isolated v2→v3 migration boundary."""
from contextlib import closing
from dataclasses import dataclass
import hashlib
from pathlib import Path
import re
import shutil
import sqlite3
import tempfile

from .catalog import Catalog, SCHEMA, MigrationRequired
from .schema_v3 import DICTIONARY_SCHEMA
from . import dictionary_v11, dictionary_v21, dictionary_v31, dictionary_links, dictionary_donor_claims, dictionary_reconciliation


class CatalogV3(Catalog):
    schema_version = 3
    schema = SCHEMA + DICTIONARY_SCHEMA
    empty_schema_query = "SELECT name FROM sqlite_master"

    def __init__(self, path):
        super().__init__(path)
        try:
            _check_schema(self.db, self.schema)
        except BaseException:
            self.db.close()
            raise

    def register_donor_claims(self, expected_revision, claims):
        return dictionary_donor_claims.register(self, expected_revision, claims)

    def query_donor_claims(self, revision, property_id, context):
        return dictionary_donor_claims.query(self, revision, property_id, context)

    def publish_donor_links(self, expected_revision, source_id):
        return dictionary_links.publish(self, expected_revision, source_id)

    def query_donor_links(self, revision, source_id):
        return dictionary_links.query(self, revision, source_id)

    def import_source(self, raw, provenance, expected_revision):
        return dictionary_v11.import_source(self, raw, provenance, expected_revision)

    def query_reconciliation(self, revision):
        return dictionary_reconciliation.query(self, revision)

    def query_revision(self, revision):
        return dictionary_v11.query_revision(self, revision)

    def register_claims(self, expected_revision, claims):
        return dictionary_v21.register_claims(self, expected_revision, claims)

    def query_claims(self, revision, property_id, context):
        return dictionary_v21.query_claims(self, revision, property_id, context)

    def publish_semantic_revision(self, expected_revision, actions, reason):
        return dictionary_v31.publish_semantic_revision(self, expected_revision, actions, reason)

    def query_semantic_revision(self, revision, *, property_id=None, context=None):
        return dictionary_v31.query_semantic_revision(self, revision, property_id=property_id, context=context)


@dataclass(frozen=True)
class MigrationResult:
    backup_path: Path
    backup_sha256: str
    backup_size: int
    source_version: int = 2
    target_version: int = 3


def _schema(db):
    # Whitespace outside quoted literals is immaterial. Keep literal contents,
    # constraints, collations, and every schema object (including custom ones).
    def normalize(sql):
        if sql is None:
            return None
        return ''.join(token if token.startswith(("'", '"')) else re.sub(r'\s+', '', token)
                       for token in re.split(r"""('(?:[^']|'')*'|"(?:[^"]|"")*")""", sql))
    return tuple((kind, name, table, normalize(sql)) for kind, name, table, sql in
                 db.execute('SELECT type,name,tbl_name,sql FROM sqlite_master ORDER BY type,name'))


def _check_schema(db, statements):
    with closing(sqlite3.connect(':memory:')) as reference:
        for statement in statements:
            reference.execute(statement)
        if _schema(db) != _schema(reference):
            raise ValueError('Esquema SQLite no reconocido o parcial')


def _version(db):
    return db.execute('PRAGMA user_version').fetchone()[0]


def _integrity(db):
    if db.execute('PRAGMA integrity_check').fetchall() != [('ok',)]:
        raise ValueError('Integridad SQLite inválida')
    if db.execute('PRAGMA foreign_key_check').fetchone() is not None:
        raise ValueError('Integridad referencial inválida')


LEGACY_TABLES = ('divisions', 'assets', 'revisions', 'publication_refs', 'sqlite_sequence')


def _legacy(db):
    return tuple(tuple(db.execute(f'SELECT * FROM {table} ORDER BY rowid')) for table in LEGACY_TABLES)


def _connect(path, mode):
    db = sqlite3.connect(path.as_uri() + '?mode=' + mode, uri=True)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        if db.execute('PRAGMA foreign_keys').fetchone() != (1,):
            raise ValueError('No se pudo activar la integridad referencial')
        return db
    except BaseException:
        db.close()
        raise


def _verified(db, version, schema, legacy):
    if _version(db) != version:
        raise ValueError('Versión SQLite inesperada')
    _check_schema(db, schema)
    _integrity(db)
    if _legacy(db) != legacy:
        raise ValueError('Datos históricos AS o secuencia alterados')
    if version == 3:
        tables = db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'dict_%'")
        for (table,) in tables:
            # Names have already been checked against the approved schema.
            if db.execute(f'SELECT 1 FROM {table} LIMIT 1').fetchone():
                raise ValueError('Diccionario inicial no vacío')


def _backup(path, legacy):
    # mkstemp reserves a unique name without replacing an existing backup.
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + '.pre-v3-', suffix='.bak', delete=False) as file:
        backup = Path(file.name)
    try:
        with closing(_connect(path, 'ro')) as source, closing(_connect(backup, 'rw')) as target:
            source.backup(target)
        with closing(_connect(backup, 'ro')) as db:
            _verified(db, 2, SCHEMA, legacy)
        with backup.open('rb') as file:
            digest = hashlib.file_digest(file, 'sha256').hexdigest()
        return MigrationResult(backup, digest, backup.stat().st_size)
    except BaseException as exc:
        # Keep the failed copy for diagnosis; do not certify it as a backup.
        raise RuntimeError(f'Respaldo no verificado: {backup}; no se migra') from exc


def migrate_to_v3(path):
    """Explicit v2→v3 only. Caller coordinates exclusive operation and authorization."""
    path = Path(path).resolve(strict=True)
    if not path.is_file():
        raise ValueError('Se requiere un archivo de base SQLite existente')
    with closing(_connect(path, 'rw')) as db:
        db.execute('BEGIN IMMEDIATE')
        legacy = None
        result = None
        try:
            if _version(db) != 2:
                raise ValueError('Solo se admite migración explícita v2 → v3')
            _check_schema(db, SCHEMA)
            _integrity(db)
            legacy = _legacy(db)
            pages = db.execute('PRAGMA page_count').fetchone()[0]
            page_size = db.execute('PRAGMA page_size').fetchone()[0]
            if shutil.disk_usage(path.parent).free < pages * page_size * 2 + 1024 * 1024:
                raise ValueError('Espacio insuficiente para copia y migración')
            result = _backup(path, legacy)
            for statement in DICTIONARY_SCHEMA:
                db.execute(statement)
            db.execute('PRAGMA user_version=3')
            _verified(db, 3, CatalogV3.schema, legacy)
            db.commit()
        except BaseException:
            try:
                db.rollback()
                if legacy is not None:
                    with closing(_connect(path, 'ro')) as reopened:
                        _verified(reopened, 2, SCHEMA, legacy)
            except BaseException as rollback_error:
                raise RuntimeError('Rollback no verificable: bloquear escrituras y solicitar recuperación autorizada') from rollback_error
            raise
    try:
        with CatalogV3(path) as catalog:
            _verified(catalog.db, 3, CatalogV3.schema, legacy)
    except BaseException as exc:
        raise RuntimeError(f'Migración confirmada; relectura fallida. Aislar BD; respaldo: {result.backup_path}') from exc
    return result
