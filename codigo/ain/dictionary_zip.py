"""Documentary NetInfo ZIP dialect. No filesystem extraction or semantic links."""
import hashlib

from . import netinfo_container

FORMAT = dict(source_kind='donor_export', format='zip', dialect='netinfo-zip-v1', encoding='utf-8')
LIST = 'NetInfo_List.txt'
WIDTH = {
    'NetInfo_LaneProps.tsv': 27,
    'NetInfo_Lanes.tsv': 11,
    'NetInfo_Master.tsv': 17,
    'NetInfo_Master_v2.tsv': 51,
    'NetInfo_Nodes.tsv': 30,
    'NetInfo_Segments.tsv': 31,
}
HEADERS = {
    'NetInfo_LaneProps.tsv': '6c8a1057657a7bbbc6b96d795ee1caab16856bce52660ecad7a8fcf24cc5a3e2',
    'NetInfo_Lanes.tsv': '8dcfc17f24b06e4559e4baa2a0a18aa109bccf42c4995fe5bc1111c187a06a8f',
    'NetInfo_Master.tsv': '93332b52c3ccd929ed8cc4bab5302ee7a9ca877fc08581a630c9abd8cdc8279e',
    'NetInfo_Master_v2.tsv': 'a43d9628b29844aac42cbb2b5985d0be1a879be97b11bb0a31dba1665d3214a4',
    'NetInfo_Nodes.tsv': 'b315b1d2039c96adb3d26108145c64fc13bdf61cd9795cc492cf86f2ec109c5d',
    'NetInfo_Segments.tsv': 'f45c7935f5a94c804a8d0f3dcf296c6107fd29d0fc076e29421bd4e2f69956dc',
}


MAX_LINES = 80_000
MAX_MEMBER_LINES = 50_000
MAX_OCCURRENCES = 2_000_000
MAX_LINE = 16 * 1024
MAX_CELL = 4096


def check_input(raw):
    if type(raw) is not bytes or len(raw) > netinfo_container.MAX_ZIP:
        raise ValueError('ZIP requiere bytes dentro del límite')


def _check_cells(line, width, complete):
    if len(line) > MAX_LINE:
        raise ValueError('Línea demasiado larga')
    if b'\r' in line or b'\0' in line or line.count(b'\t') >= width:
        raise ValueError('Gramática de fila inválida')
    if complete and (not line or line.count(b'\t') != width - 1):
        raise ValueError('Anchura de fila inválida')
    if any(len(cell) > MAX_CELL for cell in line.split(b'\t')):
        raise ValueError('Celda demasiado larga')


def _lines(name, blocks, digest):
    width = 1 if name == LIST else WIDTH[name]
    pending = b''
    count = 0
    for chunk in blocks:
        digest.update(chunk)
        pieces = (pending + chunk).split(b'\n')
        pending = pieces.pop()
        for line in pieces:
            if name != LIST:
                if not line.endswith(b'\r'):
                    raise ValueError('Se requiere CRLF')
                line = line[:-1]
            _check_cells(line, width, True)
            if not count:
                if line.startswith(b'\xef\xbb\xbf'):
                    raise ValueError('BOM inválido')
                if name != LIST and hashlib.sha256(line).hexdigest() != HEADERS[name]:
                    raise ValueError('Cabecera incompatible')
            count += 1
            if count > MAX_MEMBER_LINES:
                raise ValueError('Exceso de líneas por miembro')
            yield line.decode('utf-8')
        _check_cells(pending if name == LIST else pending.removesuffix(b'\r'), width, False)
    if pending or count < (1 if name == LIST else 2):
        raise ValueError('Falta terminador o fila de datos')


def inventory(raw):
    lines = occurrences = 0
    for number, (name, blocks) in enumerate(netinfo_container.read(raw, set(WIDTH) | {LIST}), 1):
        digest = hashlib.sha256()
        for _ in _lines(name, blocks, digest):
            lines += 1
            occurrences += 2 if name == LIST else WIDTH[name] + 1
            if lines > MAX_LINES or occurrences > MAX_OCCURRENCES:
                raise ValueError('Población ZIP fuera de límites')
        yield number, name, digest.hexdigest()


def _occurrences(sid, number, name, lines):
    for record, line in enumerate(lines, 1):
        kind = 'donor_header' if record == 1 and name != LIST else 'donor_row'
        yield sid, number, record, 0, None, kind, None, None, line
        for ordinal, token in enumerate(line.split('\t'), 1):
            yield sid, number, record, ordinal, 0, 'donor_field', None, token, token


def insert(db, rev, sid, raw):
    # First pass verifies all budgets and hashes. Replay immutable bytes to avoid
    # buffering rows or inserting provisional hashes for foreign-key parents.
    verified = tuple(inventory(raw))
    db.executemany('INSERT INTO dict_member VALUES (?,?,?,?)',
                   ((sid, *member) for member in verified))
    for number, (name, blocks) in enumerate(netinfo_container.read(raw, set(WIDTH) | {LIST}), 1):
        lines = _lines(name, blocks, hashlib.sha256())
        db.executemany('INSERT INTO dict_occurrence VALUES (?,?,?,?,?,?,?,?,?)',
                       _occurrences(sid, number, name, lines))
    db.execute("""INSERT INTO dict_occurrence_binding
        SELECT ?,source_id,member_no,record_no,ordinal,NULL,'not_applicable','documentary donor'
        FROM dict_occurrence WHERE source_id=?""", (rev, sid))
