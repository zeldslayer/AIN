"""First dictionary vertical: one synthetic property in an empty v3 dictionary."""
from datetime import date, datetime, timezone
import hashlib
import json
from uuid import uuid4


_FIELDS = {'version', 'name', 'source_kind', 'format', 'dialect', 'encoding',
           'edition', 'tool', 'tool_version', 'origin_date', 'method'}
_FORMAT = {'source_kind': 'property_document', 'format': 'tsv',
           'dialect': 'synthetic-tsv-v1', 'encoding': 'utf-8'}


def _digest(value):
    return hashlib.sha256(value).hexdigest()


def _canonical_provenance(value):
    if not isinstance(value, dict) or value.keys() != _FIELDS:
        raise ValueError('Procedencia incompleta o desconocida')
    if type(value['version']) is not int or value['version'] != 1:
        raise ValueError('Versión de procedencia no admitida')
    if any(value[k] != v for k, v in _FORMAT.items()):
        raise ValueError('Solo se admite TSV-V1 sintético UTF-8')
    if any(not isinstance(value[k], str) or not value[k] for k in ('name', 'method')):
        raise ValueError('Nombre y método requeridos')
    for key in ('edition', 'tool', 'tool_version', 'origin_date'):
        if value[key] is not None and not isinstance(value[key], str):
            raise ValueError('Metadato de procedencia inválido')
    origin = value['origin_date']
    if origin is not None and date.fromisoformat(origin).isoformat() != origin:
        raise ValueError('Fecha de origen no canónica')
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _single_property(raw):
    if not isinstance(raw, bytes):
        raise ValueError('Se requieren bytes originales')
    line = raw.decode('utf-8', errors='strict')
    if line.startswith('\ufeff') or '\x00' in line:
        raise ValueError('BOM o NUL no admitido')
    if line.endswith('\r\n'):
        line = line[:-2]
    elif line.endswith('\n'):
        line = line[:-1]
    if '\n' in line or '\r' in line:
        raise ValueError('V1.1 admite una sola línea de propiedad')
    fields = line.split('\t')
    if len(fields) != 4 or fields[0] != 'property':
        raise ValueError('V1.1 admite una propiedad sin opciones')
    _, entity, literal, description = fields
    if entity not in ('Road', 'Lane', 'LaneProp', 'Segment', 'Node') or not literal:
        raise ValueError('Entidad o literal inválido')
    return line, entity, literal, description


def import_source(catalog, raw, provenance, expected_revision):
    """Publish only revision 1; later-source semantics are reserved for V1.2."""
    canonical = _canonical_provenance(provenance)
    line, entity, literal, description = _single_property(raw)
    data_hash = _digest(raw)
    provenance_hash = _digest(canonical.encode('utf-8'))
    source_id, property_id = uuid4().hex, uuid4().hex
    db = catalog.db
    with catalog.transaction():
        latest = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0] or 0
        if type(expected_revision) is not int or expected_revision != latest:
            raise ValueError('Revisión esperada obsoleta o inválida')
        if latest:
            raise ValueError('Importaciones posteriores reservadas para V1.2')
        db.execute('INSERT INTO dict_revision VALUES (1,NULL,?,?)',
                   (datetime.now(timezone.utc).isoformat(), 'synthetic V1.1 import'))
        db.execute('INSERT INTO dict_source VALUES (?,?,?,?,?,?,?)',
                   (source_id, data_hash, provenance_hash, 'property_document',
                    'tsv', canonical, raw))
        db.execute('INSERT INTO dict_member VALUES (?,1,?,?)',
                   (source_id, provenance['name'], data_hash))
        db.execute('INSERT INTO dict_occurrence VALUES (?,1,1,0,NULL,?,?,?,?)',
                   (source_id, 'property', entity, literal, line))
        db.execute('INSERT INTO dict_revision_source VALUES (1,?)', (source_id,))
        db.execute("INSERT INTO dict_definition VALUES (?,?,?,'none','',NULL,NULL,NULL,NULL)",
                   (property_id, entity, literal))
        db.execute("INSERT INTO dict_definition_revision VALUES (1,?,'active',?,NULL,NULL,NULL,NULL,NULL)",
                   (property_id, description))
        db.execute("INSERT INTO dict_occurrence_binding VALUES (1,?,1,1,0,?,'linked',?)",
                   (source_id, property_id, 'documentary identity'))
    return {'revision': 1, 'source_id': source_id, 'state': 'new'}


def _rows(db, sql, args=()):
    cursor = db.execute(sql, args)
    keys = [item[0] for item in cursor.description]
    return tuple(dict(zip(keys, row)) for row in cursor)


def query_revision(catalog, revision):
    """Read a consistent snapshot of the selected committed dictionary revision."""
    if revision != 'latest' and (type(revision) is not int or revision <= 0):
        raise ValueError('Revisión positiva o latest requerida')
    db = catalog.db
    db.execute('BEGIN')
    try:
        if revision == 'latest':
            rev = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
        else:
            row = db.execute('SELECT rev FROM dict_revision WHERE rev=?', (revision,)).fetchone()
            rev = row[0] if row else None
        if rev is None:
            raise KeyError('Revisión de diccionario no disponible')
        source_rows = _rows(db, """SELECT s.source_id,s.raw_bytes,s.provenance_json,
            s.content_sha256,s.provenance_sha256 FROM dict_source s
            JOIN dict_revision_source rs USING(source_id) WHERE rs.rev=?
            ORDER BY s.source_id""", (rev,))
        member_rows = _rows(db, """SELECT m.source_id,m.member_no,m.member_name,m.member_sha256
            FROM dict_member m JOIN dict_revision_source rs USING(source_id)
            WHERE rs.rev=? ORDER BY m.source_id,m.member_no""", (rev,))
        raw_hashes = {}
        sources = []
        for row in source_rows:
            raw = row['raw_bytes']
            canonical = row['provenance_json']
            digest = _digest(raw)
            if digest != row['content_sha256'] or _digest(canonical.encode('utf-8')) != row['provenance_sha256']:
                raise ValueError('Fuente no íntegra')
            provenance = json.loads(canonical)
            if _canonical_provenance(provenance) != canonical:
                raise ValueError('Procedencia no canónica')
            raw_hashes[row['source_id']] = digest
            sources.append(dict(source_id=row['source_id'], raw_bytes=raw, provenance=provenance))
        members = []
        for row in member_rows:
            if row['member_sha256'] != raw_hashes[row['source_id']]:
                raise ValueError('Miembro no íntegro')
            members.append({k: row[k] for k in ('source_id', 'member_no', 'member_name')})
        occurrences = _rows(db, """SELECT o.* FROM dict_occurrence o
            JOIN dict_revision_source rs USING(source_id) WHERE rs.rev=?
            ORDER BY o.source_id,o.member_no,o.record_no,o.ordinal""", (rev,))
        definitions = _rows(db, """SELECT d.property_id,d.entity,d.native_literal,
            d.discriminator_kind,d.discriminator,dr.lifecycle,dr.native_description
            FROM dict_definition d JOIN dict_definition_revision dr USING(property_id)
            WHERE dr.rev=? ORDER BY d.property_id""", (rev,))
        bindings = _rows(db, """SELECT source_id,member_no,record_no,ordinal,
            property_id,binding_state,reason FROM dict_occurrence_binding WHERE rev=?
            ORDER BY source_id,member_no,record_no,ordinal""", (rev,))
        result = dict(revision=rev, sources=tuple(sources), members=tuple(members),
                      occurrences=occurrences, definitions=definitions, bindings=bindings)
        db.commit()
        return result
    except BaseException:
        db.rollback()
        raise
