"""Frozen documentary relations for netinfo-zip-v1. No semantic inference."""
from collections import defaultdict
from itertools import chain
import hashlib
import json

from . import dictionary_zip as dialect, netinfo_container
from .dictionary_v11 import _append_revision, _identical_prefix, _canonical_provenance, _digest

PREFIX = 'AIN/donor-links/v1/'
MASTERS = ('Master', 'Master_v2')
ELEVATIONS = {'Master': (14, 15, 16, 17), 'Master_v2': (11, 12, 13, 14)}


def _source(db, sid):
    source = db.execute(
        'SELECT content_sha256,provenance_sha256,source_kind,format,provenance_json,raw_bytes '
        'FROM dict_source WHERE source_id=?', (sid,)).fetchone()
    if not source:
        raise ValueError('Fuente ausente')
    digest, provenance, kind, fmt, text, raw = source
    metadata = json.loads(text)
    if (_canonical_provenance(metadata) != text
            or metadata['dialect'] != dialect.FORMAT['dialect'] or _digest(text.encode()) != provenance
            or (kind, fmt) != ('donor_export', 'zip') or _digest(raw) != digest):
        raise ValueError('Fuente ZIP inválida')
    members = db.execute('SELECT member_no,member_name,member_sha256 FROM dict_member '
                         'WHERE source_id=? ORDER BY member_no', (sid,))
    if tuple(members) != tuple(dialect.inventory(raw)):
        raise ValueError('Miembros inconsistentes')
    return raw


def _verified_lines(db, sid, number, role, lines, titles, columns):
    relevant = (1, 2, *columns) if role != 'LaneProps' else (1, 2, 4)
    params = ','.join('?' for _ in relevant)
    fields = db.execute(f"""SELECT record_no, ordinal, parent_ordinal, kind, entity_literal,
                             literal, raw_text FROM dict_occurrence
                          WHERE source_id=? AND member_no=? AND (ordinal=0 OR ordinal IN ({params}))
                          ORDER BY record_no, ordinal""", (sid, number, *relevant))
    for record, line in enumerate(chain(['\t'.join(titles)], lines), 1):
        kind = 'donor_header' if record == 1 else 'donor_row'
        if fields.fetchone() != (record, 0, None, kind, None, None, line):
            raise ValueError('Fila de evidencia inconsistente')
        cells = line.split('\t')
        for ordinal in sorted(relevant):
            token = cells[ordinal-1]
            if fields.fetchone() != (record, ordinal, 0, 'donor_field', None, token, token):
                raise ValueError('Campo de evidencia inconsistente')
        if record > 1:
            yield record, {i: cells[i-1] for i in relevant}
    if fields.fetchone():
        raise ValueError('Fila adicional')


def _population(db, sid):
    raw = _source(db, sid)
    rows, headers = [], {}
    names = defaultdict(list)
    pairs = defaultdict(list)
    indices = set()
    members = netinfo_container.read(raw, set(dialect.WIDTH) | {dialect.LIST})
    for number, (name, blocks) in enumerate(members, 1):
        if name == dialect.LIST:
            continue
        role = name.removeprefix('NetInfo_').removesuffix('.tsv')
        lines = dialect._lines(name, blocks, hashlib.sha256())
        titles = next(lines).split('\t')
        headers[role] = titles
        columns = ELEVATIONS.get(role, ())
        for record, cells in _verified_lines(db, sid, number, role, lines, titles, columns):
            loc = (sid, number, record, 0)
            a, b = cells[1], cells[2]
            if role in MASTERS:
                names[role, b].append(loc)
                indices.add((role, a))
            if role in MASTERS or role == 'Lanes':
                pairs[role, a, b].append(loc)
            rows.append((loc, role, cells, columns))
    return rows, headers, names, pairs, indices


def _requests(role, columns, fields):
    if role in MASTERS:
        for col in columns:
            if fields[col]:
                yield role, col, (col,)
    else:
        for master in MASTERS:
            yield master, 1, (1,) if role == 'Lanes' else (1, 2)
        if role == 'LaneProps':
            yield 'Lanes', 4, (2, 4)


def _links(db, sid, start):
    rows, headers, names, pairs, indices = _population(db, sid)
    for origin, role, fields, columns in rows:
        for dest, col, parts in _requests(role, columns, fields):
            key = tuple(fields[i] for i in parts)
            target = reason = count = None
            if '' in key:
                reason = 'incomplete_key'
            else:
                index = names if len(key) == 1 else pairs
                candidates = index.get((dest, *key), ())
                count = len(candidates)
                if count == 1:
                    target = candidates[0]
                elif count:
                    reason = 'ambiguous_target'
                elif (len(key) == 2 and dest in MASTERS and
                      ((dest, key[0]) in indices or (dest, key[1]) in names)):
                    reason = 'conflicting_key'
                else:
                    reason = 'missing_target'
            yield dict(edge_no=start, role=dest, relation_literal=headers[role][col-1],
                       raw_reference=fields[col], state='linked' if target else 'unresolved',
                       reason=reason, origin=origin,
                       target=target, evidence=(*origin[:3], col),
                       components=tuple((*origin[:3], i) for i in parts),
                       candidate_count=count)
            start += 1


def _stored(link):
    return (link['edge_no'], *link['origin'], *(link['target'] or (None,)*4),
            link['relation_literal'], link['raw_reference'], link['state'], *link['evidence'])


def _visible(db, rev, sid):
    return db.execute('SELECT 1 FROM dict_revision_source WHERE rev=? AND source_id=?',
                      (rev, sid)).fetchone() is not None


def _identical(db, table, rev):
    # The remaining columns include the entire non-revision primary key.
    columns = ','.join(r[1] for r in db.execute('PRAGMA table_info('+table+')') if r[1] != 'rev')
    select = f'SELECT {columns} FROM {table} WHERE rev=?'
    return not any(db.execute(select+' EXCEPT '+select, args).fetchone()
                   for args in ((rev, rev-1), (rev-1, rev)))


def _publication(db, rev, reason):
    if not reason.startswith(PREFIX):
        return None
    # A free semantic reason can coincide with the marker.
    tables = ('definition_revision', 'claim', 'claim_evidence', 'revision_source', 'occurrence_binding')
    if not all(_identical(db, 'dict_'+table, rev) for table in tables):
        return None
    return reason[len(PREFIX):]


def _history(db, rev, sid, collect):
    published = set()
    size = linked = unresolved = 0
    links = []
    revisions = db.execute('SELECT rev, reason FROM dict_revision WHERE rev<=? ORDER BY rev', (rev,))
    for number, reason in revisions:
        if size and not _identical_prefix(db, number, size):
            raise ValueError('Copia de enlaces alterada')
        block = _publication(db, number, reason)
        if block is not None:
            if block in published or not _visible(db, number, block) or not _visible(db, rev, block):
                raise ValueError('Publicación incoherente')
            published.add(block)
            cursor = db.execute('SELECT * FROM dict_donor_edge WHERE rev=? AND edge_no>? ORDER BY edge_no',
                                (number, size))
            for link in _links(db, block, size+1):
                if cursor.fetchone() != (number, *_stored(link)):
                    raise ValueError('Enlace ausente o inconsistente')
                size += 1
                if block == sid:
                    linked += link['state'] == 'linked'
                    unresolved += link['state'] == 'unresolved'
                    if collect:
                        links.append(link)
        if db.execute('SELECT count(*) FROM dict_donor_edge WHERE rev=?', (number,)).fetchone()[0] != size:
            raise ValueError('Población de enlaces alterada')
    result = dict(revision=rev, source_id=sid, state='published' if sid in published else 'unpublished',
                  linked=linked, unresolved=unresolved)
    if collect:
        result['links'] = tuple(links)
    return size, result


def _check_id(sid):
    if type(sid) is not str or not sid.strip():
        raise ValueError('Identificador requerido')


def publish(catalog, expected, sid):
    _check_id(sid)
    db = catalog.db
    with catalog.transaction():
        latest = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
        if type(expected) is not int or expected != latest or not _visible(db, latest, sid):
            raise ValueError('Revisión o fuente inválida')
        size, result = _history(db, latest, sid, False)
        if result['state'] == 'published':
            return dict(result, state='unchanged')
        rev = _append_revision(db, latest, PREFIX+sid)
        for link in _links(db, sid, size+1):
            written = db.execute('INSERT INTO dict_donor_edge VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (rev, *_stored(link)))
            if written.rowcount != 1:
                raise ValueError('Escritura incompleta')
            result[link['state']] += 1
        # Re-read within the transaction: triggers may silently rewrite rows.
        _, verified = _history(db, rev, sid, False)
        if verified != dict(result, revision=rev, state='published'):
            raise ValueError('Publicación inconsistente')
        return dict(verified, state='new')


def query(catalog, revision, sid):
    _check_id(sid)
    db = catalog.db
    db.execute('BEGIN')
    try:
        if revision == 'latest':
            revision = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
        elif type(revision) is not int or revision <= 0:
            raise ValueError('Revisión inválida')
        if not revision or revision >= 2**63 or not _visible(db, revision, sid):
            raise KeyError((revision, sid))
        _, result = _history(db, revision, sid, True)
        if result['state'] == 'unpublished':
            _population(db, sid)
        return result
    finally:
        db.rollback()
