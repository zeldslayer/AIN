"""VT01–VT08: synthetic definition claims, typed values and exact context in schema v3."""
import re

from .dictionary_v11 import _append_revision, _rows


_AXES = ('ai', 'family', 'elevation')
_CONTEXT_FIELDS = ','.join(f'{axis}_{field}' for axis in _AXES for field in ('state', 'literal'))
_CONTEXT_MATCH = ' AND '.join(f'{field}=?' for field in _CONTEXT_FIELDS.split(','))
_CLAIM_FIELDS = ('role', 'availability', 'applicability', 'value_state', 'value_type',
                 'value_text', 'native_unit', 'verification', 'effect_state',
                 'effect_text', 'observation', 'reason', 'metric_state')
_STATE_CHOICES = {
    'applicability': ('applicable', 'not_applicable', 'unknown', 'pending'),
    'verification': ('observed', 'verified', 'hypothesis', 'unknown', 'pending'),
    'effect_state': ('observed_effect', 'no_effect_observed', 'unknown', 'not_applicable', 'pending'),
    'metric_state': ('unknown', 'not_applicable', 'pending'),
}
_LOCATOR = ('source_id', 'member_no', 'record_no', 'ordinal')


def _validate_value(claim):
    state, kind, text = (claim[k] for k in ('value_state', 'value_type', 'value_text'))
    availability = claim['availability']
    if availability not in ('present', 'field_absent', 'unknown'):
        raise ValueError('Disponibilidad inválida')
    if state == 'known':
        if not isinstance(text, str) or kind not in ('bool', 'int', 'decimal', 'text'):
            raise ValueError('Valor conocido exige tipo y lexema textual')
        if ((kind == 'bool' and text not in ('true', 'false'))
                or (kind == 'int' and re.fullmatch(r'-?[0-9]+', text) is None)
                or (kind == 'decimal' and re.fullmatch(r'-?[0-9]+\.[0-9]+', text) is None)):
            raise ValueError('Lexema incompatible con tipo declarado')
    elif state not in ('native_none', 'absent', 'unknown', 'not_applicable', 'pending') or kind is not None or text is not None:
        raise ValueError('Estado no conocido exige tipo y valor nulos')
    if ((state in ('known', 'native_none') and availability != 'present')
            or ((state == 'absent') != (availability == 'field_absent'))):
        raise ValueError('Disponibilidad y estado del valor incompatibles')


def _validate_axes(claim):
    if claim['role'] != 'definition' or not isinstance(claim['reason'], str) or not claim['reason'].strip():
        raise ValueError('Definición y razón explícita requeridas')
    for axis, choices in _STATE_CHOICES.items():
        if claim[axis] not in choices:
            raise ValueError(f'Estado inválido: {axis}')
    for key in ('native_unit', 'effect_text', 'observation'):
        if claim[key] is not None and not isinstance(claim[key], str):
            raise ValueError(f'Literal textual requerido: {key}')
    if claim['native_unit'] is not None and not claim['native_unit'].strip():
        raise ValueError('Unidad nativa vacía')
    if claim['effect_state'] == 'observed_effect' and not (claim['effect_text'] or '').strip():
        raise ValueError('Efecto observado exige texto explícito')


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
        if purpose not in ('original', 'identity', 'context', 'observation', 'verification'):
            raise ValueError('Propósito fuera de V2.3')
        if not isinstance(entry['note'], str) or not entry['note'].strip():
            raise ValueError('Justificación explícita de evidencia requerida')
        if (not isinstance(entry['source_id'], str) or not entry['source_id']
                or any(type(entry[k]) is not int or not minimum <= entry[k] < 2**63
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
    if not {'original', 'context'} <= purposes:
        raise ValueError('Evidencia original y contexto requeridos')
    return purposes


def _validate_support(claim, purposes):
    if claim['verification'] == 'observed' or claim['effect_state'] in ('observed_effect', 'no_effect_observed'):
        if not (claim['observation'] or '').strip() or 'observation' not in purposes:
            raise ValueError('Observación y evidencia explícitas requeridas')
    if claim['effect_state'] == 'no_effect_observed':
        # Parse only LF/CRLF and one optional terminal newline; retain the
        # original observation for storage. Other line separators are not scope text.
        lines = claim['observation'].replace('\r\n', '\n').removesuffix('\n').split('\n')
        if (len(lines) != 2 or not lines[0].startswith('scope: ')
                or not lines[0][len('scope: '):].strip()
                or lines[0].splitlines() != [lines[0]]
                or lines[1] not in ('result: no_effect_observed', 'No effect observed')):
            raise ValueError('Ausencia de efecto exige alcance y resultado explícitos de observación')
    if claim['verification'] == 'verified' and 'verification' not in purposes:
        raise ValueError('Verificación exige evidencia explícita')
    unit = claim['native_unit']
    if unit is not None and not any(
        entry['purpose'] == 'original' and 'native_unit: ' + unit in entry['note'].splitlines()
        for entry in claim['evidence']
    ):
        raise ValueError('Unidad nativa exige declaración literal en evidencia original')


def _verify_claim_write(db, fields, values, key, evidence):
    rev, number, _, cid = values[:4]
    actual = db.execute(f"SELECT {','.join(fields)} FROM dict_claim WHERE rev=? AND claim_no=?",
                        (rev,number)).fetchone()
    if actual != values or db.execute(f'SELECT {_CONTEXT_FIELDS} FROM dict_context WHERE context_id=?',
                                      (cid,)).fetchone() != key:
        raise ValueError('Claim o contexto publicado incompleto')
    expected = tuple((rev,number,i,e['purpose'],*(e[k] for k in _LOCATOR),e['note'])
                     for i,e in enumerate(evidence,1))
    if tuple(db.execute('SELECT * FROM dict_claim_evidence WHERE rev=? AND claim_no=? ORDER BY evidence_no',
                        (rev,number))) != expected:
        raise ValueError('Evidencia publicada incompleta')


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
            _validate_axes(claim)
            _validate_value(claim)
            _active_property(db, latest, claim['property_id'])
            key = _context_key(claim['context'])
            purposes = _validate_evidence(db, latest, claim['property_id'], claim['evidence'])
            _validate_support(claim, purposes)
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
            _verify_claim_write(db,fields,values,key,claim['evidence'])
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
        elif revision >= 2**63:
            # Positive revisions outside SQLite INTEGER cannot exist.
            rev = None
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
