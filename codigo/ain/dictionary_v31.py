"""V3.1–V3.4: semantic correction, retirement and consistent snapshots; no DDL."""
import json
import re
from fractions import Fraction
from uuid import uuid4

from .dictionary_v11 import _append_revision, _rows, _snapshot, _canonical_provenance
from .dictionary_v21 import _AXES, _CLAIM_FIELDS, _CONTEXT_FIELDS, _CONTEXT_MATCH, _LOCATOR, _active_property, _context_key, _validate_evidence, _validate_support, _verify_claim_write


_METADATA = ('native_description', 'translation', 'interpretation', 'declared_type', 'note')
_TRACE_KEYS = {'version', 'action', 'reason', 'note', 'evidence', 'selected_root'}


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _trace(text):
    if text is None:
        return None
    try:
        value = json.loads(text)
    except (ValueError, RecursionError):
        return None
    if (isinstance(value, dict) and (set(value) == _TRACE_KEYS and value['action'] == 'correct_metadata'
                 or set(value) == (_TRACE_KEYS - {'selected_root'} | {'superseded_by_property_id'})
                 and value['action'] in ('withdraw','substitute')
                 or set(value) == (_TRACE_KEYS | {'property_id'})
                 and value['action'] == 'reconcile_binding')
            and type(value['version']) is int and value['version'] == 1
            and _canonical(value) == text):
        return value
    return None


def _locator(entry, fields):
    if (not isinstance(entry, dict) or set(entry) != fields
            or not isinstance(entry['source_id'], str) or not entry['source_id']
            or any(type(entry[k]) is not int or not minimum <= entry[k] < 2**63
                   for k, minimum in (('member_no', 1), ('record_no', 1), ('ordinal', 0)))):
        raise ValueError('Localizador inválido')
    return tuple(entry[k] for k in _LOCATOR)


def _occurrence(db, rev, location):
    rows = _rows(db, """SELECT o.kind,o.entity_literal,o.literal,o.raw_text,
        b.property_id,b.binding_state,b.reason,s.format,s.provenance_json FROM dict_occurrence_binding b
        JOIN dict_occurrence o USING(source_id,member_no,record_no,ordinal)
        JOIN dict_source s USING(source_id)
        WHERE rev=? AND source_id=? AND member_no=? AND record_no=? AND ordinal=?""",
                 (rev, *location))
    if not rows:
        raise ValueError('Evidencia fuera de revisión')
    return rows[0]


def _native_description(row):
    provenance = json.loads(row['provenance_json'])
    if (_canonical_provenance(provenance) != row['provenance_json']
            or row['format'] != provenance['format']):
        raise ValueError('Formato persistido incompatible con procedencia')
    if provenance['dialect'] == 'propertiesc-text-v1':
        return row['raw_text'].split(': ', 1)[1]
    if provenance['dialect'] == 'synthetic-tsv-v1':
        return row['raw_text'].split('\t')[3]
    raise ValueError('Formato no admitido')


def _evidence(db, rev, pid, entries, target=None):
    if not isinstance(entries, (list, tuple)) or not entries:
        raise ValueError('Evidencia original requerida')
    originals = {}
    supports = {}
    for entry in entries:
        location = _locator(entry, set(_LOCATOR) | {'purpose', 'note'})
        if (entry['purpose'] not in ('original', 'support')
                or not isinstance(entry['note'], str) or not entry['note'].strip()):
            raise ValueError('Propósito y justificación de evidencia requeridos')
        row = _occurrence(db, rev, location)
        if entry['purpose'] == 'original':
            if (row['kind'], row['binding_state']) != ('property', 'linked') or row['property_id'] not in (pid,target) or row['property_id'] is None:
                raise ValueError('Raíz original no vinculada al PID')
            originals[location] = row
        else:
            supports[location] = row
    if {row['property_id'] for row in originals.values()} != ({pid,target} if target is not None else {pid}):
        raise ValueError('Raíces originales requeridas')
    return originals, supports


def _definition(db, rev, pid):
    _active_property(db, rev, pid)
    return _rows(db, """SELECT d.entity,d.native_literal,d.discriminator_kind,
        dr.native_description,dr.translation,dr.interpretation,dr.declared_type,dr.note
        FROM dict_definition d JOIN dict_definition_revision dr USING(property_id)
        WHERE rev=? AND property_id=?""", (rev, pid))[0]


def _selection(db, rev, pid, current, action, originals, supports):
    location = _locator(action['selected_root'], set(_LOCATOR))
    row = _occurrence(db, rev, location)
    description = action['changes'].get('native_description')
    if (description is None or row['kind'] != 'property'
            or (row['entity_literal'], row['literal']) != (current['entity'], current['native_literal'])
            or current['discriminator_kind'] != 'none'
            or _native_description(row) != description
            or not set(originals) - {location}
            or location not in supports
            or not set(supports) - set(originals) - {location}):
        raise ValueError('Selección sin respaldo documental explícito')
    state = row['binding_state'], row['property_id']
    if state == ('ambiguous', None) and description != current['native_description']:
        return location, True
    if state == ('linked', pid):
        return location, False
    raise ValueError('Raíz no seleccionable para corrección')


def _selected_bindings(db, rev, location):
    return _rows(db, """SELECT o.ordinal,b.binding_state,b.property_id,b.reason FROM dict_occurrence_binding b
        JOIN dict_occurrence o USING(source_id,member_no,record_no,ordinal)
        WHERE rev=? AND source_id=? AND member_no=? AND record_no=?
        AND (o.ordinal=? OR (o.kind='option' AND o.parent_ordinal=?)) ORDER BY o.ordinal""",
                 (rev, *location, location[-1]))


def _prepare(db, rev, action, reason):
    required = {'action', 'property_id', 'changes', 'evidence'}
    if (not isinstance(action, dict) or set(action) not in (required, required | {'selected_root'})
            or action['action'] != 'correct_metadata'):
        raise ValueError('Acción correctiva explícita requerida')
    pid, changes = action['property_id'], action['changes']
    current = _definition(db, rev, pid)
    if (not isinstance(changes, dict) or not changes or not set(changes) <= set(_METADATA)
            or any(value is not None and not isinstance(value, str) for value in changes.values())
            or ('native_description' in changes and changes['native_description'] is None)):
        raise ValueError('Metadato correctivo inválido')
    originals, supports = _evidence(db, rev, pid, action['evidence'])
    selected, link = None, False
    if 'selected_root' in action:
        selected, link = _selection(db, rev, pid, current, action, originals, supports)
    elif 'native_description' in changes and not any(
            _native_description(row) == changes['native_description'] for row in originals.values()):
        raise ValueError('Descripción sin respaldo literal')
    old_trace = _trace(current['note'])
    note = changes.get('note', old_trace['note'] if old_trace is not None else current['note'])
    trace = dict(version=1, action='correct_metadata', reason=reason, note=note,
                 evidence=action['evidence'], selected_root=action.get('selected_root'))
    updated = {key: changes.get(key, current[key]) for key in _METADATA if key != 'note'}
    updated['note'] = _canonical(trace)
    changed = any(current[key] != updated[key] for key in _METADATA)
    if selected is not None:
        bindings = _selected_bindings(db, rev, selected)
        if link:
            if any((b['binding_state'], b['property_id']) != ('ambiguous', None) for b in bindings):
                raise ValueError('Vínculo hijo incompatible')
        elif changed or any((b['binding_state'], b['property_id'], b['reason'])
                            != ('linked', pid, updated['note']) for b in bindings):
            raise ValueError('Selección vinculada solo admite no-op exacto')
    return pid, updated, changed or link, selected if link else None


def _prepare_reconciliation(db, rev, action, reason):
    if set(action) != {'action', 'property_id', 'selected_root', 'evidence'}:
        raise ValueError('Conciliación explícita requerida')
    requested = action['property_id']
    if requested is not None and (not isinstance(requested, str) or not requested):
        raise ValueError('PID explícito o null requerido')
    selected = _locator(action['selected_root'], set(_LOCATOR))
    root = _occurrence(db, rev, selected)
    if root['kind'] != 'property':
        raise ValueError('Solo una raíz property puede conciliarse')
    key = root['entity_literal'], root['literal']
    description = _native_description(root)
    candidates = _rows(db, """SELECT d.property_id,d.discriminator_kind,dr.lifecycle,
        dr.native_description,dr.translation,dr.interpretation,dr.declared_type,dr.note
        FROM dict_definition d JOIN dict_definition_revision dr USING(property_id)
        WHERE rev=? AND entity=? AND native_literal=?""", (rev,*key))
    current = next((row for row in candidates if row['property_id'] == requested), None)
    if requested is None and root['binding_state'] == 'linked':
        current = next((row for row in candidates if row['property_id'] == root['property_id']), None)
    if current is None and (requested is not None or candidates):
        raise ValueError('La clave ya tiene PID o el PID seleccionado no corresponde')
    if current is not None and (current['lifecycle'] != 'active'
            or current['discriminator_kind'] != 'none'
            or current['native_description'] != description):
        raise ValueError('PID activo y descripción compatible requeridos')
    entries = action['evidence']
    if not isinstance(entries, (list,tuple)) or not entries:
        raise ValueError('Evidencia de conciliación requerida')
    locations = set()
    for entry in entries:
        location = _locator(entry, set(_LOCATOR) | {'purpose','note'})
        row = _occurrence(db, rev, location)
        if (entry['purpose'] not in ('original','support')
                or not isinstance(entry['note'],str) or not entry['note'].strip()
                or (entry['purpose'] == 'original' and
                    (current is None or location == selected or
                     (row['kind'],row['binding_state'],row['property_id']) !=
                     ('property','linked',current['property_id'])))):
            raise ValueError('Evidencia de conciliación inválida')
        locations.add(location)
    if selected not in locations or not locations - {selected}:
        raise ValueError('Seleccionar raíz y evidencia adicional distinta')
    old = _trace(current['note']) if current is not None else None
    note = (old['note'] if old is not None else current['note']) if current is not None else None
    trace = _canonical(dict(version=1,action='reconcile_binding',reason=reason,note=note,
                            evidence=entries,selected_root=action['selected_root'],property_id=requested))
    bindings = _selected_bindings(db, rev, selected)
    if current is not None and all((b['binding_state'],b['property_id'],b['reason']) ==
            ('linked',current['property_id'],trace) for b in bindings):
        return current['property_id'], None, False, None, key
    if any((b['binding_state'],b['property_id']) != ('ambiguous',None) for b in bindings):
        raise ValueError('Vínculo histórico no reasignable')
    if requested is None:
        if current is not None:
            raise ValueError('PID existente exige selección explícita')
        updated = dict(native_description=description,translation=None,interpretation=None,
                       declared_type=None,note=trace,new_identity=key)
        return uuid4().hex, updated, True, selected, key
    updated = {k:current[k] for k in _METADATA}
    updated['note'] = trace
    return requested, updated, True, selected, key


def _prepare_withdrawal(db, rev, action, reason):
    required = {'action', 'property_id', 'evidence'}
    if action['action'] == 'substitute':
        required.add('superseded_by_property_id')
    if set(action) not in (required, required | {'note'}):
        raise ValueError('Campos de retiro inválidos')
    pid = action['property_id']
    if not isinstance(pid, str) or not pid:
        raise ValueError('Property ID explícito requerido')
    current = _rows(db, """SELECT lifecycle,note,superseded_by_property_id
        FROM dict_definition_revision WHERE rev=? AND property_id=?""", (rev,pid))
    if not current:
        raise KeyError('Propiedad fuera de revisión')
    current = current[0]
    target = action.get('superseded_by_property_id')
    if action['action'] == 'substitute':
        if not isinstance(target,str) or not target or target == pid:
            raise ValueError('Destino distinto requerido')
    if target is not None and current['lifecycle'] == 'active':
        _active_property(db, rev, target)
    _evidence(db, rev, pid, action['evidence'], target)
    old = _trace(current['note'])
    note = action.get('note', old['note'] if old is not None else current['note'])
    if note is not None and not isinstance(note,str):
        raise ValueError('Nota libre inválida')
    trace = _canonical(dict(version=1,action=action['action'],reason=reason,note=note,
                            evidence=action['evidence'],superseded_by_property_id=target))
    if current['lifecycle'] == 'withdrawn':
        if current['note'] != trace or current['superseded_by_property_id'] != target:
            raise ValueError('Retiro previo solo admite no-op exacto')
        return pid, None, False, None
    return pid, dict(lifecycle='withdrawn',note=trace,superseded_by_property_id=target), True, None


def _validate_replacement_paths(db, rev, pending):
    states = {row['property_id']: (row['lifecycle'],row['superseded_by_property_id'])
              for row in _rows(db, """SELECT property_id,lifecycle,superseded_by_property_id
                  FROM dict_definition_revision WHERE rev=?""", (rev,))}
    for pid,(updated,changed,_) in pending.items():
        if changed and 'lifecycle' in updated:
            states[pid] = (updated['lifecycle'],updated['superseded_by_property_id'])
    for pid,(state,target) in states.items():
        if target is None:
            continue
        seen = {pid}
        while target is not None:
            if target in seen or target not in states:
                raise ValueError('Ciclo o destino inexistente')
            seen.add(target)
            state,target = states[target]
        if state != 'active':
            raise ValueError('Cadena de sustitución sin destino activo')


_CONVERSION_FIELDS = ('property_id', 'context', 'native_unit', 'metric_unit', 'factor_num', 'factor_den')
_METRIC_FIELDS = ('metric_unit', 'metric_text', 'factor_num', 'factor_den')


# Bound every int/text conversion to a small chunk: neither Decimal backend
# nor the process-wide integer string limit participates in exact arithmetic.
_DIGIT_CHUNK = 9
_CHUNK_BASE = 10**_DIGIT_CHUNK


def _unsigned_integer(digits):
    number = 0
    for offset in range(0, len(digits), _DIGIT_CHUNK):
        chunk = digits[offset:offset+_DIGIT_CHUNK]
        number = number * 10**len(chunk) + int(chunk)
    return number


def _integer_text(number):
    sign = '-' if number < 0 else ''
    number = abs(number)
    chunks = []
    while number >= _CHUNK_BASE:
        number, remainder = divmod(number, _CHUNK_BASE)
        chunks.append(f'{remainder:0{_DIGIT_CHUNK}d}')
    return sign + str(number) + ''.join(reversed(chunks))


def _positive_factor(text):
    if not isinstance(text, str) or re.fullmatch(r'[0-9]+', text) is None:
        raise ValueError('Factor exige lexema entero positivo ASCII')
    number = _unsigned_integer(text)
    if number <= 0:
        raise ValueError('Factor debe ser positivo')
    return number


def _exact_metric(text, numerator, denominator):
    # V2 already validates the native ASCII integer/decimal lexeme.
    whole, _, fractional = text.removeprefix('-').partition('.')
    coefficient = _unsigned_integer(whole + fractional)
    if text.startswith('-'):
        coefficient = -coefficient
    value = Fraction(coefficient * numerator, 10**len(fractional) * denominator)
    n, d = value.numerator, value.denominator
    if d == 1:
        return _integer_text(n)
    rest = d
    twos = fives = 0
    while rest % 2 == 0:
        rest //= 2
        twos += 1
    while rest % 5 == 0:
        rest //= 5
        fives += 1
    if rest != 1:
        return _integer_text(n) + '/' + _integer_text(d)
    scale = max(twos, fives)
    digits = _integer_text(abs(n) * 2**(scale-twos) * 5**(scale-fives)).zfill(scale+1)
    return ('-' if n < 0 else '') + digits[:-scale] + '.' + digits[-scale:]


def _prepare_conversion(db, rev, action, reason):
    if set(action) != {'action', 'anchor', 'evidence', *_CONVERSION_FIELDS}:
        raise ValueError('Conversión explícita requiere todos sus campos')
    pid = action['property_id']
    _active_property(db, rev, pid)
    key = _context_key(action['context'])
    anchor = action['anchor']
    if (not isinstance(anchor, dict) or set(anchor) != {'revision', 'claim_no'}
            or type(anchor['revision']) is not int or not 0 < anchor['revision'] <= rev
            or type(anchor['claim_no']) is not int or not 0 < anchor['claim_no'] < 2**63):
        raise ValueError('Ancla de conversión inválida')
    claim = next((c for c in _claims(db, anchor['revision'], pid, key)
                  if c['claim_no'] == anchor['claim_no']), None)
    current = _claims(db, rev, pid, key)
    if (claim is None or claim not in current or claim['context'] != action['context']
            or claim['role'] != 'definition' or claim['value_state'] != 'known'
            or claim['value_type'] not in ('int','decimal')
            or claim['metric_state'] == 'converted'):
        raise ValueError('Ancla numérica, original y vigente requerida')
    if (any(not isinstance(action[k], str) or not action[k].strip()
            for k in ('native_unit','metric_unit'))
            or claim['native_unit'] != action['native_unit']):
        raise ValueError('Unidad nativa y métrica explícitas y compatibles requeridas')
    for entry in claim['evidence']:
        evidence_location = tuple(entry[k] for k in _LOCATOR)
        if _occurrence(db, anchor['revision'], evidence_location) != _occurrence(db, rev, evidence_location):
            raise ValueError('Soporte del ancla ha cambiado')
    purposes = _validate_evidence(db, rev, pid, claim['evidence'])
    _validate_support(claim, purposes)
    numerator = _positive_factor(action['factor_num'])
    denominator = _positive_factor(action['factor_den'])
    location = _locator(action['evidence'], set(_LOCATOR))
    row = _occurrence(db, rev, location)
    declaration = {k: action[k] for k in _CONVERSION_FIELDS}
    if (row['kind'] != 'heading' or location[-1] != 0
            or row['literal'] != 'conversion: ' + _canonical(declaration)
            or any(tuple(e[k] for k in _LOCATOR) == location for e in claim['evidence'])):
        raise ValueError('Factor exige declaración sintética exacta y evidencia adicional')
    note = _canonical(dict(version=1, anchor=anchor, **declaration))
    derived = {k:v for k,v in claim.items() if k != 'claim_no'}
    derived.update(reason=reason, metric_state='converted', metric_unit=action['metric_unit'],
                   factor_num=action['factor_num'], factor_den=action['factor_den'],
                   metric_text=_exact_metric(claim['value_text'], numerator, denominator),
                   evidence=(*claim['evidence'],dict(action['evidence'],purpose='conversion',note=note)))
    changed = not any({k:v for k,v in c.items() if k != 'claim_no'} == derived for c in current)
    return pid, {'conversion': derived}, changed, None


def _apply_conversion(db, rev, claim):
    key = _context_key(claim['context'])
    context_id, = db.execute(f'SELECT context_id FROM dict_context WHERE {_CONTEXT_MATCH}', key).fetchone()
    ordinal, = db.execute('SELECT coalesce(max(claim_no),0)+1 FROM dict_claim WHERE rev=?', (rev,)).fetchone()
    fields = ('rev','claim_no','property_id','context_id',*_CLAIM_FIELDS,*_METRIC_FIELDS)
    values = (rev,ordinal,claim['property_id'],context_id,*(claim[k] for k in (*_CLAIM_FIELDS,*_METRIC_FIELDS)))
    db.execute(f"INSERT INTO dict_claim({','.join(fields)}) VALUES ({','.join('?' for _ in values)})", values)
    for evidence_no, entry in enumerate(claim['evidence'], 1):
        db.execute('INSERT INTO dict_claim_evidence VALUES (?,?,?,?,?,?,?,?,?)',
                   (rev,ordinal,evidence_no,entry['purpose'],*(entry[k] for k in _LOCATOR),entry['note']))
    _verify_claim_write(db,fields,values,key,claim['evidence'])


def _validate_conversion_bindings(db, rev, pending):
    """Reject a conversion whose evidence a sibling action would change."""
    changed_locations = {
        (*selected[:3], row['ordinal'])
        for _, changed, selected in pending.values()
        if changed and selected is not None
        for row in _selected_bindings(db, rev, selected)
    }
    for updated, _, _ in pending.values():
        if updated is not None and 'conversion' in updated:
            support = {tuple(entry[key] for key in _LOCATOR)
                       for entry in updated['conversion']['evidence']}
            if changed_locations & support:
                raise ValueError('Soporte de conversión incompatible con conciliación del lote')


def publish_semantic_revision(catalog, expected_revision, actions, reason):
    if (not isinstance(actions, (list, tuple)) or not actions
            or not isinstance(reason, str) or not reason.strip()):
        raise ValueError('Lote no vacío y motivo explícito requeridos')
    db = catalog.db
    with catalog.transaction():
        latest = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
        if type(expected_revision) is not int or expected_revision <= 0 or expected_revision != latest:
            raise ValueError('Revisión esperada obsoleta o inválida')
        pending = {}
        reconciled_keys = set()
        for action in actions:
            if isinstance(action, dict) and action.get('action') in ('withdraw','substitute'):
                pid, updated, changed, selected = _prepare_withdrawal(db, latest, action, reason)
            elif isinstance(action, dict) and action.get('action') == 'reconcile_binding':
                pid, updated, changed, selected, key = _prepare_reconciliation(db, latest, action, reason)
                if key in reconciled_keys:
                    raise ValueError('Conciliaciones múltiples para la misma clave')
                reconciled_keys.add(key)
            elif isinstance(action, dict) and action.get('action') == 'convert_dimension':
                pid, updated, changed, selected = _prepare_conversion(db, latest, action, reason)
            else:
                pid, updated, changed, selected = _prepare(db, latest, action, reason)
            if pid in pending:
                raise ValueError('Acciones múltiples para el mismo PID')
            pending[pid] = updated, changed, selected
        if not any(changed for _, changed, _ in pending.values()):
            return dict(revision=latest, state='unchanged')
        _validate_replacement_paths(db, latest, pending)
        _validate_conversion_bindings(db, latest, pending)
        rev = _append_revision(db, latest, reason)
        for pid, (updated, changed, selected) in pending.items():
            if changed and 'new_identity' in updated:
                db.execute("INSERT INTO dict_definition VALUES (?,?,?,'none','',NULL,NULL,NULL,NULL)",
                           (pid,*updated['new_identity']))
                db.execute("INSERT INTO dict_definition_revision VALUES (?,?,'active',?,NULL,NULL,NULL,?,NULL)",
                           (rev,pid,updated['native_description'],updated['note']))
            elif changed and 'conversion' in updated:
                _apply_conversion(db, rev, updated['conversion'])
            elif changed and 'lifecycle' in updated:
                db.execute("""UPDATE dict_definition_revision SET lifecycle=?,note=?,superseded_by_property_id=?
                    WHERE rev=? AND property_id=?""",
                           (updated['lifecycle'],updated['note'],updated['superseded_by_property_id'],rev,pid))
            elif changed:
                db.execute("""UPDATE dict_definition_revision SET native_description=?,
                    translation=?,interpretation=?,declared_type=?,note=? WHERE rev=? AND property_id=?""",
                           (*(updated[k] for k in _METADATA), rev, pid))
            if selected is not None:
                db.execute("""UPDATE dict_occurrence_binding SET property_id=?,binding_state='linked',reason=?
                    WHERE rev=? AND source_id=? AND member_no=? AND record_no=? AND ordinal IN (
                    SELECT ordinal FROM dict_occurrence WHERE source_id=? AND member_no=? AND record_no=?
                    AND (ordinal=? OR (kind='option' AND parent_ordinal=?)))""",
                           (pid, updated['note'], rev, *selected[:3], *selected, selected[-1]))
            if changed and 'conversion' not in updated:
                columns = tuple(k for k in (*_METADATA,'lifecycle','superseded_by_property_id') if k in updated)
                actual = db.execute(f"SELECT {','.join(columns)} FROM dict_definition_revision WHERE rev=? AND property_id=?",
                                    (rev,pid)).fetchone()
                if actual != tuple(updated[k] for k in columns):
                    raise ValueError('Revisión semántica incompleta')
            if selected is not None:
                expected = tuple(dict(ordinal=b['ordinal'],binding_state='linked',
                                      property_id=pid,reason=updated['note'])
                                 for b in _selected_bindings(db,latest,selected))
                if _selected_bindings(db,rev,selected) != expected:
                    raise ValueError('Conciliación de binding incompleta')
    return dict(revision=rev, state='new')


def query_semantic_revision(catalog, revision, *, property_id=None, context=None):
    if revision != 'latest' and (type(revision) is not int or revision <= 0):
        raise ValueError('Revisión positiva o latest requerida')
    if property_id is not None and (not isinstance(property_id, str) or not property_id):
        raise ValueError('Property ID explícito requerido')
    key = None if context is None else _context_key(context)
    db = catalog.db
    db.execute('BEGIN')
    try:
        if revision == 'latest':
            rev = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
        elif revision >= 2**63:
            rev = None
        else:
            row = db.execute('SELECT rev FROM dict_revision WHERE rev=?', (revision,)).fetchone()
            rev = row[0] if row else None
        if rev is None:
            raise KeyError('Revisión de diccionario inexistente')
        snapshot = _snapshot(db, rev)
        snapshot['reason'] = db.execute('SELECT reason FROM dict_revision WHERE rev=?', (rev,)).fetchone()[0]
        definitions = _rows(db, """SELECT property_id,translation,interpretation,declared_type,note,
            superseded_by_property_id FROM dict_definition_revision WHERE rev=?""", (rev,))
        by_pid = {row['property_id']: row for row in definitions}
        if property_id is not None and property_id not in by_pid:
            raise KeyError('Propiedad fuera de revisión')
        for row in snapshot['definitions']:
            row.update(by_pid[row['property_id']])
            row['trace'] = _trace(row['note'])
            if row['lifecycle'] == 'withdrawn':
                path = []
                target = row['superseded_by_property_id']
                while target is not None:
                    if target == row['property_id'] or target in path:
                        raise ValueError('Ciclo de sustitución')
                    path.append(target)
                    target = by_pid[target]['superseded_by_property_id']
                row['replacement_path'] = tuple(path)
        for row in snapshot['bindings']:
            row['trace'] = _trace(row['reason'])
        if property_id is not None:
            for collection in ('definitions', 'bindings'):
                snapshot[collection] = tuple(row for row in snapshot[collection]
                                             if row['property_id'] == property_id)
        snapshot['claims'] = _claims(db, rev, property_id, key)
        db.commit()
        return snapshot
    except BaseException:
        db.rollback()
        raise


def _claims(db, rev, property_id, key):
    conditions = ['rev=?']
    args = [rev]
    if property_id is not None:
        conditions.append('property_id=?')
        args.append(property_id)
    if key is not None:
        conditions.append(_CONTEXT_MATCH)
        args.extend(key)
    rows = _rows(db, f"""SELECT claim_no,property_id,{','.join(_CLAIM_FIELDS)},
        metric_unit,metric_text,factor_num,factor_den,{_CONTEXT_FIELDS}
        FROM dict_claim JOIN dict_context USING(context_id)
        WHERE {' AND '.join(conditions)} ORDER BY claim_no""", args)
    for row in rows:
        row['context'] = {}
        for axis in _AXES:
            state, literal = row.pop(axis+'_state'), row.pop(axis+'_literal')
            row['context'][axis] = dict(state=state, literal=literal if state == 'known' else None)
        row['evidence'] = _rows(db, """SELECT source_id,member_no,record_no,ordinal,purpose,note
            FROM dict_claim_evidence WHERE rev=? AND claim_no=? ORDER BY evidence_no""",
                                (rev, row['claim_no']))
    return rows
