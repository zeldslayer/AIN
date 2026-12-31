"""Dictionary source import and revision snapshots."""
from datetime import date, datetime, timezone
import hashlib
import json
from uuid import uuid4

from . import dictionary_propertiesc, dictionary_zip, netinfo_container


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
    if not any(all(value[k] == v for k, v in fmt.items())
               for fmt in (_FORMAT, dictionary_propertiesc.FORMAT, dictionary_zip.FORMAT)):
        raise ValueError('Formato o dialecto UTF-8 no admitido')
    if any(not isinstance(value[k], str) or not value[k] for k in ('name', 'method')):
        raise ValueError('Nombre y método requeridos')
    for key in ('edition', 'tool', 'tool_version', 'origin_date'):
        if value[key] is not None and not isinstance(value[key], str):
            raise ValueError('Metadato de procedencia inválido')
    origin = value['origin_date']
    if origin is not None and date.fromisoformat(origin).isoformat() != origin:
        raise ValueError('Fecha de origen no canónica')
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _parse_records(raw):
    if not isinstance(raw, bytes):
        raise ValueError('Se requieren bytes originales')
    text = raw.decode('utf-8', errors='strict')
    if text.startswith('\ufeff') or '\x00' in text:
        raise ValueError('BOM o NUL no admitido')
    lines = text.split('\n')
    if lines[-1] == '' and text.endswith('\n'):
        lines.pop()
    records = []
    for number, physical in enumerate(lines, 1):
        # A CR is a terminator only immediately before a physical LF.
        terminated = number < len(lines) or text.endswith('\n')
        line = physical[:-1] if terminated and physical.endswith('\r') else physical
        if '\r' in line:
            raise ValueError('Separador de línea inválido')
        fields = line.split('\t')
        kind = fields[0]
        if line == '':
            records.append((number, 'blank', None, None, None, line, ()))
        elif kind == 'heading' and len(fields) == 2:
            records.append((number, kind, None, fields[1], None, line, ()))
        elif kind in ('property', 'flag_description') and len(fields) >= 4:
            _, entity, literal, description, *options = fields
            if entity not in ('Road', 'Lane', 'LaneProp', 'Segment', 'Node') or not literal or any(not option for option in options):
                raise ValueError('Entidad, literal u opción inválidos')
            records.append((number, kind, entity, literal, description, line, tuple((option, option) for option in options)))
        else:
            raise ValueError('Registro TSV-V1 inválido')
    return records


def _identical_prefix(db, rev, size):
    sql = 'SELECT * FROM dict_donor_edge WHERE rev=? AND edge_no<=? ORDER BY edge_no'
    parent = db.execute(sql, (rev-1, size))
    child = db.execute(sql, (rev, size))
    return all(child.fetchone() == (rev, *row[1:]) for row in parent)


def _append_revision(db, latest, reason="synthetic import"):
    rev = latest + 1
    db.execute('INSERT INTO dict_revision VALUES (?,?,?,?)',
               (rev, latest or None, datetime.now(timezone.utc).isoformat(), reason))
    if latest:
        db.execute('INSERT INTO dict_revision_source SELECT ?,source_id FROM dict_revision_source WHERE rev=?', (rev, latest))
        db.execute("""INSERT INTO dict_definition_revision
            SELECT ?,property_id,lifecycle,native_description,translation,interpretation,
                   declared_type,note,superseded_by_property_id
            FROM dict_definition_revision WHERE rev=?""", (rev, latest))
        db.execute("""INSERT INTO dict_occurrence_binding
            SELECT ?,source_id,member_no,record_no,ordinal,property_id,binding_state,reason
            FROM dict_occurrence_binding WHERE rev=?""", (rev, latest))
        db.execute("""INSERT INTO dict_claim
            SELECT ?,claim_no,property_id,context_id,role,availability,applicability,
                   value_state,value_type,value_text,native_unit,verification,effect_state,
                   effect_text,observation,reason,metric_state,metric_unit,metric_text,factor_num,factor_den
            FROM dict_claim WHERE rev=?""", (rev, latest))
        db.execute("""INSERT INTO dict_claim_evidence
            SELECT ?,claim_no,evidence_no,purpose,source_id,member_no,record_no,ordinal,note
            FROM dict_claim_evidence WHERE rev=?""", (rev, latest))
        db.execute("""INSERT INTO dict_donor_edge
            SELECT ?,edge_no,from_source_id,from_member_no,from_record_no,from_ordinal,
                   to_source_id,to_member_no,to_record_no,to_ordinal,relation_literal,raw_reference,
                   relation_state,evidence_source_id,evidence_member_no,evidence_record_no,evidence_ordinal
            FROM dict_donor_edge WHERE rev=?""", (rev, latest))
        size = db.execute('SELECT count(*) FROM dict_donor_edge WHERE rev=?', (latest,)).fetchone()[0]
        copied = db.execute('SELECT count(*) FROM dict_donor_edge WHERE rev=?', (rev,)).fetchone()[0]
        if copied != size or (size and not _identical_prefix(db, rev, size)):
            raise ValueError('Copia de enlaces incompleta')
        # Each inherited physical key and value must survive the additive
        # revision. SQLite RAISE(IGNORE) does not raise or roll back by itself.
        for table in ('dict_revision_source', 'dict_definition_revision',
                      'dict_occurrence_binding', 'dict_claim', 'dict_claim_evidence'):
            columns = ','.join(row[1] for row in db.execute('PRAGMA table_info('+table+')')
                               if row[1] != 'rev')
            selection = f'SELECT {columns} FROM {table} WHERE rev=?'
            if any(db.execute(selection+' EXCEPT '+selection, pair).fetchone()
                   for pair in ((latest, rev), (rev, latest))):
                raise ValueError('Copia histórica incompleta o alterada: '+table)
    return rev


def _property_bindings(db, rev, records):
    descriptions = {}
    for _, kind, entity, literal, description, _, _ in records:
        if kind == 'property':
            descriptions.setdefault((entity, literal), set()).add(description)
    bindings = {}
    for (entity, literal), native_descriptions in descriptions.items():
        prior = db.execute("""SELECT d.property_id,dr.native_description,dr.lifecycle
            FROM dict_definition d JOIN dict_definition_revision dr USING(property_id)
            WHERE dr.rev=? AND entity=? AND native_literal=? AND discriminator_kind='none' """,
            (rev, entity, literal)).fetchone()
        if prior is not None and prior[2] == 'withdrawn':
            bindings[entity, literal] = (None, 'ambiguous', 'prior definition withdrawn')
            continue
        if prior is not None and native_descriptions != {prior[1]}:
            bindings[entity, literal] = (None, 'ambiguous', 'conflict with prior definition')
            continue
        # A prior unresolved identity cannot be resolved by arrival order.
        ambiguous = db.execute("""SELECT 1 FROM dict_occurrence o
            JOIN dict_occurrence_binding b USING(source_id,member_no,record_no,ordinal)
            WHERE b.rev=? AND o.kind='property' AND o.entity_literal=? AND o.literal=?
            AND b.binding_state='ambiguous' LIMIT 1""", (rev, entity, literal)).fetchone()
        if ambiguous is not None:
            bindings[entity, literal] = (None, 'ambiguous', 'unresolved prior identity')
            continue
        if len(native_descriptions) != 1:
            bindings[entity, literal] = (None, 'ambiguous', 'conflicting descriptions')
            continue
        if prior is None:
            property_id = uuid4().hex
            db.execute("INSERT INTO dict_definition VALUES (?,?,?,'none','',NULL,NULL,NULL,NULL)",
                       (property_id, entity, literal))
            db.execute("INSERT INTO dict_definition_revision VALUES (?,?,'active',?,NULL,NULL,NULL,NULL,NULL)",
                       (rev, property_id, next(iter(native_descriptions))))
        else:
            property_id = prior[0]
        bindings[entity, literal] = (property_id, 'linked', 'documentary identity')
    return bindings


def _insert_records(db, rev, source_id, records, property_bindings):
    for number, kind, entity, literal, _, line, options in records:
        binding = (property_bindings[entity, literal] if kind == 'property'
                   else (None, 'not_applicable', 'non-property record'))
        occurrences = [(0, None, kind, literal, line)]
        occurrences.extend((ordinal, 0, 'option', token, raw_text)
                           for ordinal, (token, raw_text) in enumerate(options, 1))
        for ordinal, parent, occurrence_kind, token, raw_text in occurrences:
            db.execute('INSERT INTO dict_occurrence VALUES (?,1,?,?,?,?,?,?,?)',
                       (source_id, number, ordinal, parent, occurrence_kind, entity, token, raw_text))
            db.execute('INSERT INTO dict_occurrence_binding VALUES (?,?,1,?,?,?,?,?)',
                       (rev, source_id, number, ordinal, *binding))


def import_source(catalog, raw, provenance, expected_revision):
    """Import an explicitly selected source atomically, or return its existing identity."""
    canonical = _canonical_provenance(provenance)
    propertiesc = provenance['dialect'] == dictionary_propertiesc.FORMAT['dialect']
    donor = provenance['dialect'] == dictionary_zip.FORMAT['dialect']
    if donor:
        dictionary_zip.check_input(raw)
        reason = 'NetInfo ZIP import'
    else:
        records = dictionary_propertiesc.parse_records(raw) if propertiesc else _parse_records(raw)
        reason = "PropertiesC import" if propertiesc else "synthetic import"
    data_hash = _digest(raw)
    provenance_hash = _digest(canonical.encode('utf-8'))
    db = catalog.db
    with catalog.transaction():
        latest = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0] or 0
        if type(expected_revision) is not int or expected_revision != latest:
            raise ValueError('Revisión esperada obsoleta o inválida')
        existing = db.execute(
            'SELECT source_id,raw_bytes=?,provenance_json FROM dict_source '
            'WHERE content_sha256=? AND provenance_sha256=?',
            (raw, data_hash, provenance_hash)).fetchone()
        if existing is not None:
            if existing[1:] != (1, canonical):
                raise ValueError('Colisión de identidad de fuente')
            return {'revision': latest, 'source_id': existing[0], 'state': 'unchanged'}
        if donor and db.execute('SELECT 1 FROM dict_source WHERE content_sha256=?',
                                (data_hash,)).fetchone():
            raise ValueError('Conflicto de procedencia o de contenido ZIP')
        rev = _append_revision(db, latest, reason)
        source_id = uuid4().hex
        db.execute('INSERT INTO dict_source VALUES (?,?,?,?,?,?,?)',
                   (source_id, data_hash, provenance_hash, provenance['source_kind'],
                    provenance['format'], canonical, raw))
        db.execute('INSERT INTO dict_revision_source VALUES (?,?)', (rev, source_id))
        if donor:
            dictionary_zip.insert(db, rev, source_id, raw)
        else:
            db.execute('INSERT INTO dict_member VALUES (?,1,?,?)',
                       (source_id, provenance['name'], data_hash))
            bindings = _property_bindings(db, rev, records)
            _insert_records(db, rev, source_id, records, bindings)
        # Validate new data before commit, not merely the inherited copy.
        from .dictionary_reconciliation import _sources, _counts
        totals = dict(_counts(), sources=0, members=0)
        verified = _sources(db, rev, totals, [], source_id)
        if (set(verified) != {source_id} or
                (verified[source_id]['content_sha256'],verified[source_id]['provenance_sha256'])
                != (data_hash,provenance_hash)):
            raise ValueError('Fuente nueva ausente en revisión')
        if not donor:
            for number, kind, entity, literal, _, _, options in records:
                expected = (bindings[entity,literal] if kind == 'property'
                            else (None,'not_applicable','non-property record'))
                actual = tuple(db.execute('''SELECT property_id,binding_state,reason
                    FROM dict_occurrence_binding WHERE rev=? AND source_id=?
                    AND member_no=1 AND record_no=? ORDER BY ordinal''',
                    (rev,source_id,number)))
                if actual != (expected,)*(1+len(options)):
                    raise ValueError('Binding nuevo alterado')
    return {'revision': rev, 'source_id': source_id, 'state': 'new'}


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
            if revision == 'latest':
                raise KeyError('Diccionario vacío')
            raise KeyError('Revisión de diccionario inexistente')
        result = _snapshot(db, rev)
        db.commit()
        return result
    except BaseException:
        db.rollback()
        raise


def _snapshot(db, rev):
    """Project V1 data inside the caller's consistent read transaction."""
    if db.execute("""SELECT 1 FROM dict_source s JOIN dict_revision_source rs USING(source_id)
        WHERE rs.rev=? AND s.format='zip' AND length(s.raw_bytes)>? LIMIT 1""",
        (rev, netinfo_container.MAX_ZIP)).fetchone():
        raise ValueError('ZIP persistido fuera de límites')
    source_rows = _rows(db, """SELECT s.source_id,s.raw_bytes,s.provenance_json,
        s.content_sha256,s.provenance_sha256,s.format,s.source_kind FROM dict_source s
        JOIN dict_revision_source rs USING(source_id) WHERE rs.rev=?
        ORDER BY s.source_id""", (rev,))
    member_rows = _rows(db, """SELECT m.source_id,m.member_no,m.member_name,m.member_sha256
        FROM dict_member m JOIN dict_revision_source rs USING(source_id)
        WHERE rs.rev=? ORDER BY m.source_id,m.member_no""", (rev,))
    expected_members = []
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
        if row['format'] != provenance['format'] or row['source_kind'] != provenance['source_kind']:
            raise ValueError('Formato persistido incompatible con procedencia')
        inventory = (dictionary_zip.inventory(raw) if row['format'] == 'zip'
                     else [(1, provenance['name'], digest)])
        expected_members.extend((row['source_id'], *item) for item in inventory)
        sources.append(dict(source_id=row['source_id'], raw_bytes=raw, provenance=provenance))
    if expected_members != [(m['source_id'], m['member_no'], m['member_name'], m['member_sha256'])
                            for m in member_rows]:
        raise ValueError('Miembro no íntegro')
    members = []
    for row in member_rows:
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
    return result
