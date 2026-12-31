"""V4.4 explicit donor claims; synthetic evidence only, no schema changes."""
import hashlib
import json

from . import dictionary_zip, netinfo_container
from .dictionary_links import _source, _identical
from .dictionary_v11 import _append_revision, _canonical_provenance, _digest, _parse_records
from .dictionary_v21 import (_AXES, _CLAIM_FIELDS, _CONTEXT_FIELDS, _CONTEXT_MATCH,
                             _LOCATOR, _active_property, _context_key, _validate_axes,
                             _validate_evidence, _validate_support, _validate_value)
from .dictionary_v31 import (_canonical, _claims, _locator, _METRIC_FIELDS,
                             _occurrence, _positive_factor, _exact_metric)

_ROLES = ('donor_original', 'adaptation')
_FIELDS = (*_CLAIM_FIELDS, *_METRIC_FIELDS)
_REQUIRED = set(_CLAIM_FIELDS) | {'property_id', 'context', 'evidence', 'anchor', 'conversion'}
_ORDINARY = {'original', 'identity', 'context', 'observation', 'verification'}


def _context(context):
    key = _context_key(context)
    return {axis: dict(state=state, literal=literal if state == 'known' else None)
            for axis, state, literal in zip(_AXES, key[::2], key[1::2])}


def _location(entry):
    return {k: entry[k] for k in _LOCATOR}


def _single(entries, purpose):
    found = [e for e in entries if e['purpose'] == purpose]
    if len(found) != 1:
        raise ValueError('Una evidencia requerida: '+purpose)
    return found[0]


def _heading(db, rev, loc):
    """Read a synthetic heading from immutable bytes, not just its SQL projection."""
    row = _occurrence(db, rev, _locator(loc, set(_LOCATOR)))
    source, member, record, ordinal = (loc[k] for k in _LOCATOR)
    data = db.execute('SELECT content_sha256,provenance_sha256,provenance_json,raw_bytes '
                      ' ,source_kind,format FROM dict_source WHERE source_id=?', (source,)).fetchone()
    if data is None:
        raise ValueError('Fuente de declaración ausente')
    digest, provenance_hash, provenance, raw, source_kind, fmt = data
    metadata = json.loads(provenance)
    if (row['kind'] != 'heading' or member != 1 or ordinal != 0
            or (source_kind,fmt)!=('property_document','tsv')
            or _canonical_provenance(metadata) != provenance
            or metadata['dialect'] != 'synthetic-tsv-v1' or _digest(provenance.encode()) != provenance_hash
            or _digest(raw) != digest
            or db.execute('SELECT member_name,member_sha256 FROM dict_member WHERE source_id=? AND member_no=1',
                          (source,)).fetchone() != (metadata['name'], digest)):
        raise ValueError('Declaración sintética inválida')
    records = _parse_records(raw)
    if record > len(records):
        raise ValueError('Declaración inexistente')
    actual = records[record-1]
    if (actual[1] != 'heading' or row['literal'] != actual[3] or row['raw_text'] != actual[5]
            or db.execute('SELECT parent_ordinal,entity_literal FROM dict_occurrence '
                          'WHERE source_id=? AND member_no=? AND record_no=? AND ordinal=?',
                          (source,member,record,ordinal)).fetchone() != (None,None)):
        raise ValueError('Declaración no coincide con bytes')
    return row['literal']


def _donor_field(db, rev, loc):
    sid, member, record, ordinal = _locator(loc, set(_LOCATOR))
    if record < 2 or ordinal < 1:
        raise ValueError('Se requiere campo de fila física')
    raw = _source(db, sid)
    for number, (name, blocks) in enumerate(netinfo_container.read(
            raw, set(dictionary_zip.WIDTH) | {dictionary_zip.LIST}), 1):
        if number != member:
            continue
        if name == dictionary_zip.LIST or ordinal > dictionary_zip.WIDTH[name]:
            break
        lines = dictionary_zip._lines(name, blocks, hashlib.sha256())
        header = next(lines)
        for index, line in enumerate(lines, 2):
            if index != record:
                continue
            for rec, kind, text in ((1,'donor_header',header),(record,'donor_row',line)):
                token = text.split('\t')[ordinal-1]
                for position, parent, expected_kind, literal, raw_text in (
                    (0,None,kind,None,text),(ordinal,0,'donor_field',token,token)):
                    actual = db.execute("""SELECT o.parent_ordinal,o.kind,o.entity_literal,o.literal,o.raw_text,
                        b.binding_state,b.property_id FROM dict_occurrence o JOIN dict_occurrence_binding b
                        USING(source_id,member_no,record_no,ordinal)
                        WHERE b.rev=? AND source_id=? AND member_no=? AND record_no=? AND ordinal=?""",
                        (rev,sid,member,rec,position)).fetchone()
                    if actual != (parent,expected_kind,None,literal,raw_text,'not_applicable',None):
                        raise ValueError('Campo o cabecera no coincide con ZIP')
            return line.split('\t')[ordinal-1], dict(loc, record_no=1)
        break
    raise ValueError('Campo de donante inexistente')


def _mapping(db, rev, claim):
    donor = _location(_single(claim['evidence'], 'donor'))
    original = _location(_single(claim['evidence'], 'original'))
    raw, header = _donor_field(db, rev, donor)
    state = claim['value_state']
    if (claim['availability'] != 'present' or state == 'absent'
            or (state == 'known' and claim['value_text'] != raw)
            or (state == 'native_none' and raw != 'None')):
        raise ValueError('Estado o lexema no corresponde al campo presente')
    expected = dict(property_id=claim['property_id'], context=claim['context'], donor=donor,
                    header=header, original=original, raw_reference=raw,
                    **{k:claim[k] for k in ('value_state','value_type','value_text','native_unit')})
    literal = 'AIN/donor-map/v1: '+_canonical(expected)
    locations = []
    for purpose in ('identity','context'):
        matching = [tuple(e[k] for k in _LOCATOR) for e in claim['evidence']
                    if e['purpose'] == purpose
                    and _occurrence(db,rev,tuple(e[k] for k in _LOCATOR))['kind']=='heading'
                    and _occurrence(db,rev,tuple(e[k] for k in _LOCATOR))['literal']==literal
                    and _heading(db, rev, _location(e)) == literal]
        if not matching:
            raise ValueError('Mapeo explícito no acreditado')
        locations.append(set(matching))
    if not locations[0] & locations[1]:
        raise ValueError('Identidad y contexto no comparten declaración')
    return locations[0] & locations[1]


def _prepare_original(db, rev, claim):
    if claim['anchor'] is not None or claim['conversion'] is not None or claim['metric_state'] == 'converted':
        raise ValueError('Un original no tiene ancla ni conversión')
    _ordinary(db, rev, claim, {'donor'})
    _mapping(db, rev, claim)
    return dict(claim, **dict.fromkeys(_METRIC_FIELDS))


def _ordinary(db, rev, claim, extra):
    _validate_axes(dict(claim, role='definition', metric_state=(
        'unknown' if claim['metric_state']=='converted' else claim['metric_state'])))
    _validate_value(claim)
    if not isinstance(claim['evidence'], (list,tuple)) or not claim['evidence']:
        raise ValueError('Evidencias requeridas')
    ordinary = []
    for e in claim['evidence']:
        _locator(e, set(_LOCATOR)|{'purpose','note'})
        if (not isinstance(e['note'],str) or not e['note'].strip()
                or not isinstance(e['purpose'],str) or e['purpose'] not in _ORDINARY|extra):
            raise ValueError('Propósito o nota inválidos')
        _occurrence(db, rev, tuple(e[k] for k in _LOCATOR))
        if e['purpose'] in _ORDINARY:
            ordinary.append(e)
    purposes = _validate_evidence(db,rev,claim['property_id'],ordinary)
    _validate_support(claim,purposes)
    if len([e for e in ordinary if e['purpose']=='original']) != 1:
        raise ValueError('Raíz original única requerida')


def _prepare(db, rev, claim):
    if not isinstance(claim, dict) or set(claim) != _REQUIRED or claim['role'] not in _ROLES:
        raise ValueError('Campos explícitos de donante requeridos')
    _active_property(db,rev,claim['property_id'])
    claim = dict(claim, context=_context(claim['context']))
    return (_prepare_original(db,rev,claim) if claim['role']=='donor_original'
            else _prepare_adaptation(db,rev,claim))


def _insert(db, rev, number, claim):
    key = _context_key(claim['context'])
    row = db.execute(f'SELECT context_id FROM dict_context WHERE {_CONTEXT_MATCH}',key).fetchone()
    if row is None:
        cid, = db.execute('SELECT coalesce(max(context_id),0)+1 FROM dict_context').fetchone()
        db.execute(f'INSERT INTO dict_context(context_id,{_CONTEXT_FIELDS}) VALUES (?,?,?,?,?,?,?)',
                   (cid,*key))
    else:
        cid, = row
    fields = ('rev','claim_no','property_id','context_id',*_FIELDS)
    values = (rev,number,claim['property_id'],cid,*(claim[k] for k in _FIELDS))
    db.execute(f"INSERT INTO dict_claim({','.join(fields)}) VALUES ({','.join('?' for _ in values)})",values)
    for i,e in enumerate(claim['evidence'],1):
        db.execute('INSERT INTO dict_claim_evidence VALUES (?,?,?,?,?,?,?,?,?)',
                   (rev,number,i,e['purpose'],*(e[k] for k in _LOCATOR),e['note']))


def register(catalog, expected_revision, claims):
    if not isinstance(claims,(list,tuple)) or not claims:
        raise ValueError('Lote no vacío requerido')
    db = catalog.db
    with catalog.transaction():
        latest, = db.execute('SELECT max(rev) FROM dict_revision').fetchone()
        if type(expected_revision) is not int or not latest or expected_revision != latest:
            raise ValueError('Revisión esperada obsoleta o inválida')
        prior_roles = {n for n, in db.execute(
            "SELECT DISTINCT claim_no FROM dict_claim WHERE rev<=? AND role IN ('donor_original','adaptation')",
            (latest,))}
        for number in prior_roles:
            row = _read_claim(db,latest,number)
            if row is None or row['role'] not in _ROLES:
                raise ValueError('Claim histórico perdido')
            _reconstruct(db,latest,row)
        prepared = [_prepare(db,latest,c) for c in claims]
        context_max, = db.execute('SELECT coalesce(max(context_id),0) FROM dict_context').fetchone()
        historical = _prefix(db,latest,context_max)
        new = _append_revision(db,latest,'synthetic donor claims')
        number, = db.execute('SELECT coalesce(max(claim_no),0) FROM dict_claim WHERE rev=?',(latest,)).fetchone()
        for i,claim in enumerate(prepared,number+1):
            _insert(db,new,i,claim)
        if (db.execute('SELECT max(rev) FROM dict_revision').fetchone() != (new,)
                or db.execute('SELECT parent_rev,reason FROM dict_revision WHERE rev=?',(new,)).fetchone()
                   != (latest,'synthetic donor claims')):
            raise ValueError('Revisión publicada inconsistente')
        if _prefix(db,latest,context_max)!=historical:
            raise ValueError('Historia modificada durante publicación')
        new_contexts = {tuple(row) for row in db.execute(
            f'SELECT {_CONTEXT_FIELDS} FROM dict_context WHERE context_id>?',(context_max,))}
        expected_contexts = {_context_key(c['context']) for c in prepared
                             if not db.execute(f'SELECT 1 FROM dict_context WHERE context_id<=? AND {_CONTEXT_MATCH}',
                                               (context_max,*_context_key(c['context']))).fetchone()}
        if new_contexts != expected_contexts:
            raise ValueError('Población de contextos inconsistente')
        for table in ('dict_revision_source','dict_definition_revision','dict_occurrence_binding','dict_donor_edge'):
            if not _identical(db,table,new):
                raise ValueError('Copia transversal incompleta')
        for n,claim in enumerate(prepared,number+1):
            actual = _read_claim(db,new,n)
            if (actual is None or any(actual[k]!=claim[k] for k in (*_FIELDS,'property_id','context'))
                    or tuple(actual['evidence'])!=tuple(claim['evidence'])):
                raise ValueError('Bloque de publicación inconsistente')
            _fingerprint(db,new,n)
            _reconstruct(db,new,actual)
        prior = tuple(_fingerprint(db,latest,n) for n in range(1,number+1))
        if prior!=tuple(_fingerprint(db,new,n) for n in range(1,number+1)):
            raise ValueError('Copia de claims incompleta')
        if db.execute('SELECT count(*) FROM dict_claim WHERE rev=?',(new,)).fetchone()[0]!=len(prior)+len(prepared):
            raise ValueError('Población de claims inconsistente')
    return new


def _prefix(db,rev,context_max):
    digest = hashlib.sha256()
    historical = ('dict_revision','dict_claim','dict_claim_evidence','dict_donor_edge',
                  'dict_definition_revision','dict_revision_source','dict_occurrence_binding')
    immutable = ('dict_source','dict_member','dict_occurrence','dict_definition',
                 'assets','revisions','publication_refs','divisions','sqlite_sequence')
    for table in (*historical,'dict_context',*immutable):
        primary = sorted((row[5],row[1]) for row in db.execute('PRAGMA table_info('+table+')') if row[5])
        columns = ','.join(name for _,name in primary) or 'name'
        where, params = (' WHERE rev<=?',(rev,)) if table in historical else (
            (' WHERE context_id<=?',(context_max,)) if table=='dict_context' else ('',()))
        digest.update(table.encode()+b'\n')
        for row in db.execute(f'SELECT * FROM {table}{where} ORDER BY {columns}',params):
            digest.update(repr(row).encode()+b'\n')
    return digest.digest()


def query(catalog, revision, property_id, context):
    if revision != 'latest' and (type(revision) is not int or revision <= 0):
        raise ValueError('Revisión positiva o latest requerida')
    if not isinstance(property_id,str) or not property_id:
        raise ValueError('PID explícito requerido')
    ctx = _context(context)
    db = catalog.db
    db.execute('BEGIN')
    try:
        rev = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0] if revision=='latest' else revision
        if rev is None or rev >= 2**63 or db.execute('SELECT 1 FROM dict_revision WHERE rev=?',(rev,)).fetchone() is None:
            raise KeyError('Revisión inexistente')
        lifecycle = db.execute('SELECT lifecycle FROM dict_definition_revision WHERE rev=? AND property_id=?',
                               (rev,property_id)).fetchone()
        if lifecycle is None:
            raise KeyError('PID fuera de revisión')
        key = _context_key(ctx)
        numbers = {n for n, in db.execute(f"""SELECT DISTINCT claim_no FROM dict_claim JOIN dict_context USING(context_id)
            WHERE rev<=? AND property_id=? AND {_CONTEXT_MATCH} AND role IN ('donor_original','adaptation')""",
            (rev,property_id,*key))}
        current = [c for c in _claims(db,rev,property_id,key) if c['role'] in _ROLES]
        if {c['claim_no'] for c in current}!=numbers:
            raise ValueError('Claim histórico perdido')
        rows = tuple(dict(c,anchor=_reconstruct(db,rev,c),lifecycle=lifecycle[0]) for c in current)
        db.commit()
        return dict(revision=rev,property_id=property_id,context=ctx,claims=rows)
    except BaseException:
        db.rollback()
        raise


def _anchor(value, rev):
    if (not isinstance(value,dict) or set(value) != {'revision','claim_no'}
            or type(value['revision']) is not int or not 0 < value['revision'] <= rev
            or type(value['claim_no']) is not int or not 0 < value['claim_no'] < 2**63):
        raise ValueError('Ancla histórica inválida')
    return value


def _read_claim(db,rev,number):
    row = db.execute(f'SELECT property_id,{_CONTEXT_FIELDS} FROM dict_claim JOIN dict_context USING(context_id) '
                     'WHERE rev=? AND claim_no=?',(rev,number)).fetchone()
    return (next((c for c in _claims(db,rev,row[0],row[1:]) if c['claim_no']==number),None)
            if row else None)


def _fingerprint(db,rev,number):
    row = db.execute('SELECT * FROM dict_claim WHERE rev=? AND claim_no=?',(rev,number)).fetchone()
    if row is None:
        return None
    entries = tuple(e[1:] for e in db.execute(
        'SELECT * FROM dict_claim_evidence WHERE rev=? AND claim_no=? ORDER BY evidence_no',(rev,number)))
    if [e[1] for e in entries] != list(range(1,len(entries)+1)):
        raise ValueError('Orden de evidencia incompleto')
    return row[1:],entries


def _history(db,rev,number):
    first, = db.execute('SELECT min(rev) FROM dict_claim WHERE claim_no=? AND rev<=?',(number,rev)).fetchone()
    if first is None or first<=1:
        raise ValueError('No existe publicación documentada del claim')
    fingerprint = _fingerprint(db,first,number)
    for r in range(first,rev+1):
        if (db.execute('SELECT parent_rev FROM dict_revision WHERE rev=?',(r,)).fetchone() != (r-1,)
                or _fingerprint(db,r,number)!=fingerprint):
            raise ValueError('Copia histórica de claim o evidencia inconsistente')
    return first


def _claim_payload(row):
    return {k:row[k] for k in _REQUIRED-{'anchor','conversion'}} | dict(anchor=None,conversion=None)


def _original_anchor(db,rev,claim):
    anchor = _anchor(claim['anchor'],rev)
    number = anchor['claim_no']
    original = _read_claim(db,anchor['revision'],number)
    if (original is None or original['role']!='donor_original'
            or original['property_id']!=claim['property_id'] or original['context']!=claim['context']
            or _fingerprint(db,anchor['revision'],number)!=_fingerprint(db,rev,number)):
        raise ValueError('Original histórico exacto y copia vigente requeridos')
    first = _history(db,rev,number)
    payload = _claim_payload(original)
    prepared = _prepare_original(db,first-1,payload)
    if any(original[k]!=prepared[k] for k in _METRIC_FIELDS):
        raise ValueError('Métrica original inconsistente')
    _active_property(db,rev,original['property_id'])
    _ordinary(db,rev,payload,{'donor'})
    mapping = _mapping(db,rev,payload)
    return original,mapping


_PROPOSAL = ('availability','applicability','value_state','value_type','value_text','native_unit',
             'verification','effect_state','effect_text','observation','reason')


def _json_declaration(literal,prefix):
    if not isinstance(literal,str) or not literal.startswith(prefix):
        raise ValueError('Declaración incompatible')
    text=literal[len(prefix):]
    try:
        value=json.loads(text)
        if not isinstance(value,dict) or _canonical(value)!=text:
            raise ValueError('JSON no canónico')
    except (ValueError,RecursionError) as exc:
        raise ValueError('JSON de declaración inválido') from exc
    return value


def _prepare_adaptation(db,rev,claim):
    _ordinary(db,rev,claim,{'donor','adaptation'})
    original,mapping = _original_anchor(db,rev,claim)
    donor = _single(claim['evidence'],'donor')
    if _location(donor)!=_location(_single(original['evidence'],'donor')):
        raise ValueError('Campo distinto del ancla')
    for purpose in ('identity','context'):
        if not any(e['purpose']==purpose and tuple(e[k] for k in _LOCATOR) in mapping
                   for e in claim['evidence']):
            raise ValueError('Mapeo original no retenido')
    loc = _location(_single(claim['evidence'],'adaptation'))
    if tuple(loc.values()) in mapping or loc == _location(donor):
        raise ValueError('Declaración de adaptación debe ser distinta')
    declaration = _json_declaration(_heading(db,rev,loc),'AIN/adaptation/v1: ')
    authorization = declaration.get('authorization')
    expected = dict(anchor=claim['anchor'],property_id=claim['property_id'],context=claim['context'],
                    proposal={k:claim[k] for k in _PROPOSAL},metric_state=claim['metric_state'],
                    conversion=claim['conversion'],authorization=authorization)
    try:
        canonical_expected = _canonical(expected)
    except (TypeError,ValueError,RecursionError) as exc:
        raise ValueError('Propuesta no representable') from exc
    if (_canonical(declaration)!=canonical_expected or not isinstance(authorization,str)
            or not authorization.strip()):
        raise ValueError('Propuesta o autorización no acreditada')
    encoded = _canonical(dict(version=1,kind='donor_original_anchor',anchor=claim['anchor'],note=donor['note']))
    entries = tuple(dict(e,note=encoded) if e is donor else dict(e) for e in claim['evidence'])
    metrics = dict.fromkeys(_METRIC_FIELDS)
    if claim['metric_state']=='converted':
        conversion = claim['conversion']
        required = {'native_unit','metric_unit','factor_num','factor_den','evidence'}
        if (not isinstance(conversion,dict) or set(conversion)!=required
                or claim['value_state']!='known' or claim['value_type'] not in ('int','decimal')
                or claim['native_unit'] is None or conversion['native_unit']!=claim['native_unit']
                or not isinstance(conversion['metric_unit'],str) or not conversion['metric_unit'].strip()):
            raise ValueError('Conversión explícita incompatible')
        numerator = _positive_factor(conversion['factor_num'])
        denominator = _positive_factor(conversion['factor_den'])
        factor_loc = conversion['evidence']
        factor_doc = dict(property_id=claim['property_id'],context=claim['context'],
                          **{k:conversion[k] for k in required-{'evidence'}})
        if (_heading(db,rev,factor_loc)!='conversion: '+_canonical(factor_doc)
                or any(_location(e)==factor_loc for e in entries)):
            raise ValueError('Factor independiente no acreditado')
        metrics = dict(metric_unit=conversion['metric_unit'],factor_num=conversion['factor_num'],
                       factor_den=conversion['factor_den'],
                       metric_text=_exact_metric(claim['value_text'],numerator,denominator))
        entries += (dict(factor_loc,purpose='conversion',note=_canonical(
            dict(version=1,anchor=claim['anchor'],**factor_doc))),)
    elif claim['conversion'] is not None:
        raise ValueError('Factor sin estado convertido')
    return dict(claim,evidence=entries,**metrics)


def _reconstruct(db,rev,row):
    first = _history(db,rev,row['claim_no'])
    payload = _claim_payload(row)
    if row['role']=='adaptation':
        donor = _single(row['evidence'],'donor')
        marker = _json_declaration(donor['note'],'')
        if (set(marker)!={'version','kind','anchor','note'} or type(marker['version']) is not int
                or marker['version']!=1 or marker['kind']!='donor_original_anchor'
                or not isinstance(marker['note'],str) or not marker['note'].strip()):
            raise ValueError('Nota de ancla inválida')
        payload['anchor'] = marker['anchor']
        payload['evidence'] = tuple(dict(e,note=marker['note']) if e is donor else dict(e)
                                     for e in row['evidence'] if e['purpose']!='conversion')
        if row['metric_state']=='converted':
            conversion = _single(row['evidence'],'conversion')
            payload['conversion'] = {k:row[k] for k in ('native_unit','metric_unit','factor_num','factor_den')}
            payload['conversion']['evidence'] = _location(conversion)
    prepared = _prepare(db,first-1,payload)
    if any(row[k]!=prepared[k] for k in _FIELDS) or tuple(row['evidence'])!=tuple(prepared['evidence']):
        raise ValueError('Claim persistido no coincide con declaración')
    if row['role']=='adaptation':
        anchor = payload['anchor']
        if _fingerprint(db,anchor['revision'],anchor['claim_no'])!=_fingerprint(db,rev,anchor['claim_no']):
            raise ValueError('Original anclado no conservado')
        _history(db,rev,anchor['claim_no'])
    # Recheck source and support in the publication and requested revisions.
    # Withdrawn definitions stay archived; their original binding need not be reactivated.
    for r in {first,rev}:
        active = db.execute('SELECT lifecycle FROM dict_definition_revision WHERE rev=? AND property_id=?',
                            (r,row['property_id'])).fetchone()
        if active is None:
            raise ValueError('Definición histórica perdida')
        if r==first or active==('active',):
            _ordinary(db,r,payload,{'donor','adaptation'} if row['role']=='adaptation' else {'donor'})
        if row['role']=='donor_original':
            _mapping(db,r,payload)
        else:
            original = _read_claim(db,r,payload['anchor']['claim_no'])
            if original is None:
                raise ValueError('Original histórico ausente')
            if r==first or active==('active',):
                _ordinary(db,r,_claim_payload(original),{'donor'})
            _mapping(db,r,_claim_payload(original))
        for e in row['evidence']:
            _occurrence(db,r,tuple(e[k] for k in _LOCATOR))
    return payload['anchor']
