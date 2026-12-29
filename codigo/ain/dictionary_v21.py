"""VT01–VT02: synthetic definition claims and exact context in existing schema v3."""
from .dictionary_v11 import _append_revision, _rows


_AXES = ('ai', 'family', 'elevation')
_CONTEXT_FIELDS = ','.join(f'{axis}_{field}' for axis in _AXES for field in ('state', 'literal'))
_CONTEXT_MATCH = ' AND '.join(f'{field}=?' for field in _CONTEXT_FIELDS.split(','))
_CLAIM_FIELDS = ('role', 'availability', 'applicability', 'value_state', 'value_type',
                 'value_text', 'native_unit', 'verification', 'effect_state',
                 'effect_text', 'observation', 'reason', 'metric_state')
# Only the minimal literal-text vertical is enabled in V2.1.
_MINIMAL = dict(role='definition', availability='present', applicability='unknown',
                value_state='known', value_type='text', native_unit=None,
                verification='hypothesis', effect_state='unknown', effect_text=None,
                observation=None, metric_state='unknown')
_LOCATOR = ('source_id', 'member_no', 'record_no', 'ordinal')


def _context_key(context):
    if not isinstance(context, dict) or set(context) != set(_AXES):
        raise ValueError('Contexto completo AI/familia/elevación requerido')
    key = []
    for axis in _AXES:
        datum = context[axis]
        if not isinstance(datum, dict) or set(datum) not in ({'state'}, {'state', 'literal'}):
            raise ValueError('Estado explícito requerido; literal solo si conocido')
        state, literal = datum['state'], datum.get('literal')
        if state == 'known' and isinstance(literal, str) and literal != '':
            key.extend((state, literal))
        elif state in ('unknown', 'absent', 'not_applicable') and literal is None:
            key.extend((state, ''))
        else:
            raise ValueError('Eje de contexto inválido')
    return tuple(key)


def _active_property(db, rev, property_id):
    if not isinstance(property_id, str) or not property_id:
        raise ValueError('Property ID explícito requerido')
    if db.execute("""SELECT 1 FROM dict_definition_revision
                     WHERE rev=? AND property_id=? AND lifecycle='active'""",
                  (rev, property_id)).fetchone() is None:
        raise KeyError('Propiedad activa fuera de revisión')


def _validate_evidence(db, rev, property_id, evidence):
    if not isinstance(evidence, (list, tuple)) or not evidence:
        raise ValueError('Evidencia original y contexto requeridos')
    purposes = set()
    for entry in evidence:
        if not isinstance(entry, dict) or set(entry) != set(_LOCATOR) | {'purpose', 'note'}:
            raise ValueError('Localizador completo requerido')
        purpose = entry['purpose']
        if purpose not in ('original', 'context'):
            raise ValueError('Propósito fuera de V2.1')
        if not isinstance(entry['note'], str) or not entry['note'].strip():
            raise ValueError('Justificación explícita de evidencia requerida')
        if (not isinstance(entry['source_id'], str) or not entry['source_id']
                or any(type(entry[k]) is not int or entry[k] < minimum
                       for k, minimum in (('member_no', 1), ('record_no', 1), ('ordinal', 0)))):
            raise ValueError('Localizador inválido')
        locator = tuple(entry[k] for k in _LOCATOR)
        row = db.execute("""SELECT b.binding_state,b.property_id,o.kind
            FROM dict_occurrence_binding b JOIN dict_occurrence o
            USING(source_id,member_no,record_no,ordinal)
            WHERE b.rev=? AND b.source_id=? AND b.member_no=? AND b.record_no=? AND b.ordinal=?""",
                         (rev, *locator)).fetchone()
        if row is None or (purpose == 'original' and row != ('linked', property_id, 'property')):
            raise ValueError('Evidencia original no vinculada o localizador fuera de revisión')
        purposes.add(purpose)
    if purposes != {'original', 'context'}:
        raise ValueError('Evidencia original y contexto requeridos')


def register_claims(catalog, expected_revision, claims):
    """Publish a complete additive revision, with no implicit value or context."""
    if not isinstance(claims, (list, tuple)) or not claims:
        raise ValueError('Lote explícito no vacío requerido')
    db = catalog.db
    with catalog.transaction():
        latest = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0] or 0
        if type(expected_revision) is not int or expected_revision != latest or not latest:
            raise ValueError('Revisión esperada obsoleta o inválida')
        validated = []
        for claim in claims:
            if not isinstance(claim, dict) or set(claim) != set(_CLAIM_FIELDS) | {'property_id', 'context', 'evidence'}:
                raise ValueError('Campos explícitos de claim requeridos')
            if (any(claim[k] != value for k, value in _MINIMAL.items())
                    or not isinstance(claim['value_text'], str)
                    or not isinstance(claim['reason'], str) or not claim['reason'].strip()):
                raise ValueError('Claim fuera de la vertical sintética mínima V2.1')
            _active_property(db, latest, claim['property_id'])
            key = _context_key(claim['context'])
            _validate_evidence(db, latest, claim['property_id'], claim['evidence'])
            validated.append((claim, key))
        rev = _append_revision(db, latest, 'synthetic claims')
        ordinal = db.execute('SELECT coalesce(max(claim_no),0) FROM dict_claim WHERE rev=?', (rev,)).fetchone()[0]
        for claim, key in validated:
            context_id = db.execute(f'SELECT context_id FROM dict_context WHERE {_CONTEXT_MATCH}', key).fetchone()
            if context_id is None:
                number = db.execute('SELECT coalesce(max(context_id),0)+1 FROM dict_context').fetchone()[0]
                db.execute(f'INSERT INTO dict_context(context_id,{_CONTEXT_FIELDS}) VALUES (?,?,?,?,?,?,?)',
                           (number, *key))
            else:
                number = context_id[0]
            ordinal += 1
            fields = ('rev', 'claim_no', 'property_id', 'context_id', *_CLAIM_FIELDS)
            values = (rev, ordinal, claim['property_id'], number, *(claim[k] for k in _CLAIM_FIELDS))
            db.execute(f"INSERT INTO dict_claim({','.join(fields)}) VALUES ({','.join('?' for _ in values)})", values)
            for evidence_no, entry in enumerate(claim['evidence'], 1):
                db.execute('INSERT INTO dict_claim_evidence VALUES (?,?,?,?,?,?,?,?,?)',
                           (rev, ordinal, evidence_no, entry['purpose'], *(entry[k] for k in _LOCATOR), entry['note']))
    return rev


def query_claims(catalog, revision, property_id, context):
    """Read only claims belonging to the exact revision and six-field context."""
    if revision != 'latest' and (type(revision) is not int or revision <= 0):
        raise ValueError('Revisión positiva o latest requerida')
    key = _context_key(context)
    db = catalog.db
    db.execute('BEGIN')
    try:
        if revision == 'latest':
            rev = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
        else:
            row = db.execute('SELECT rev FROM dict_revision WHERE rev=?', (revision,)).fetchone()
            rev = row[0] if row else None
        if rev is None:
            raise KeyError('Revisión de diccionario inexistente')
        _active_property(db, rev, property_id)
        claims = _rows(db, f"""SELECT claim_no,property_id,{','.join(_CLAIM_FIELDS)}
            FROM dict_claim JOIN dict_context USING(context_id)
            WHERE rev=? AND property_id=? AND {_CONTEXT_MATCH} ORDER BY claim_no""",
                       (rev, property_id, *key))
        for row in claims:
            row['context'] = {axis: {'state': key[i], 'literal': key[i+1] if key[i]=='known' else None}
                              for i, axis in zip(range(0, len(key), 2), _AXES)}
            row['evidence'] = _rows(db, """SELECT source_id,member_no,record_no,ordinal,purpose,note
                FROM dict_claim_evidence WHERE rev=? AND claim_no=? ORDER BY evidence_no""",
                                   (rev, row['claim_no']))
        db.commit()
        return dict(revision=rev, claims=claims)
    except BaseException:
        db.rollback()
        raise
