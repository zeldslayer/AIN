"""Read-only, revision-pinned documentary reconciliation (K01–K03)."""
import hashlib
from itertools import zip_longest
import json

from . import dictionary_v11 as v1, dictionary_propertiesc, dictionary_zip, netinfo_container
from . import dictionary_links, dictionary_donor_claims as donor, dictionary_v21 as v2, dictionary_v31 as v3

_ROOTS = ('property', 'flag_description', 'heading', 'blank', 'other', 'donor_row', 'donor_header')
_CHILDREN = ('option', 'donor_field_header', 'donor_field_data')
_BINDINGS = ('linked', 'candidate', 'ambiguous', 'unmatched', 'not_applicable')
_ROLES = ('definition', 'donor_original', 'adaptation')
_PURPOSES = ('original', 'identity', 'context', 'observation', 'verification', 'conversion', 'donor', 'adaptation')
_EDGES = ('linked', 'unresolved')


def _counts():
    return dict(roots=dict.fromkeys(_ROOTS, 0), children=dict.fromkeys(_CHILDREN, 0),
                bindings=dict.fromkeys(_BINDINGS, 0), evidence=dict.fromkeys(_PURPOSES, 0),
                edges=dict.fromkeys(_EDGES, 0), occurrences=0)


def _add(total, member):
    for key, value in member.items():
        if key not in total:
            continue
        if isinstance(value, dict):
            for category, count in value.items():
                total[key][category] += count
        else:
            total[key] += value


def _rate(numerator, denominator):
    return dict(numerator=numerator, denominator=denominator,
                value=numerator / denominator if denominator else None)


def _resolve(db, revision):
    if revision != 'latest' and (type(revision) is not int or revision <= 0):
        raise ValueError('Revisión positiva o latest requerida')
    if revision == 'latest':
        revision = db.execute('SELECT max(rev) FROM dict_revision').fetchone()[0]
    if revision is None or revision >= 2**63 or not db.execute(
        'SELECT 1 FROM dict_revision WHERE rev=?', (revision,)).fetchone():
        raise KeyError('Revisión inexistente')
    return revision


def _text_occurrences(sid, records):
    for number, kind, entity, literal, _, line, options in records:
        yield sid, 1, number, 0, None, kind, entity, literal, line
        for ordinal, (token, raw) in enumerate(options, 1):
            yield sid, 1, number, ordinal, 0, 'option', entity, token, raw


def _expected_members(sid, raw, provenance, digest):
    if provenance['format'] == 'zip':
        dictionary_zip.check_input(raw)
        # Verify the entire budget before replaying rows; retain only seven hashes.
        inventory = tuple(dictionary_zip.inventory(raw))
        for (number, name, member_hash), (actual_name, blocks) in zip(
            inventory, netinfo_container.read(raw, set(dictionary_zip.WIDTH) | {dictionary_zip.LIST}), strict=True
        ):
            if name != actual_name:
                raise ValueError('Inventario ZIP inconsistente')
            lines = dictionary_zip._lines(name, blocks, hashlib.sha256())
            yield number, name, member_hash, dictionary_zip._occurrences(sid, number, name, lines)
    else:
        parser = (dictionary_propertiesc.parse_records if provenance['dialect'] ==
                  dictionary_propertiesc.FORMAT['dialect'] else v1._parse_records)
        yield 1, provenance['name'], digest, _text_occurrences(sid, parser(raw))


def _source_rows(db, rev, source_id=None):
    # One source blob at a time, never one materialized list of all raw data.
    return db.execute("""SELECT s.source_id,s.content_sha256,s.provenance_sha256,
        s.source_kind,s.format,s.provenance_json,s.raw_bytes FROM dict_source s
        JOIN dict_revision_source rs USING(source_id) WHERE rs.rev=?
        AND (? IS NULL OR s.source_id=?) ORDER BY s.source_id""", (rev,source_id,source_id))


def _member(db, rev, sid, number, name, expected, discrepancies):
    rows = db.execute("""SELECT o.*,b.property_id,b.binding_state,b.reason
        FROM dict_occurrence o LEFT JOIN dict_occurrence_binding b
        ON b.rev=? AND (b.source_id,b.member_no,b.record_no,b.ordinal)=
        (o.source_id,o.member_no,o.record_no,o.ordinal)
        WHERE o.source_id=? AND o.member_no=? ORDER BY o.record_no,o.ordinal""",
        (rev, sid, number))
    counts = _counts()
    for wanted, observed in zip_longest(expected, rows):
        if wanted is None or observed is None or wanted != observed[:9]:
            raise ValueError('Ocurrencia persistida no coincide con fuente')
        _, _, record, ordinal, _, kind, _, _, _ = wanted
        pid, state, reason = observed[9:]
        if state not in _BINDINGS or not isinstance(reason, str) or not reason.strip():
            raise ValueError('Binding ausente o inválido')
        if ((state == 'linked' and pid is None) or
                (state not in ('linked', 'candidate') and pid is not None)):
            raise ValueError('PID de binding inválido')
        if reason == 'documentary identity' and state != 'linked':
            raise ValueError('Binding documental alterado')
        if ordinal == 0:
            root = (kind, pid, state, reason)
        elif kind == 'option' and (pid, state, reason) != root[1:]:
            raise ValueError('Binding de opción incompatible con raíz')
        if kind not in ('property', 'option') and (pid is not None or state != 'not_applicable'):
            raise ValueError('Binding no aplicable alterado')
        if pid is not None and kind == 'property':
            identity = db.execute("""SELECT d.entity,d.native_literal FROM dict_definition d
                JOIN dict_definition_revision r USING(property_id)
                WHERE r.rev=? AND d.property_id=?""", (rev,pid)).fetchone()
            if identity != wanted[6:8]:
                raise ValueError('Identidad de binding incompatible')
        if state in ('candidate','ambiguous','unmatched'):
            discrepancies.append(dict(code='BINDING_'+state.upper(), layer='binding',
                locator=wanted[:4], expected=None, observed=state, state='discrepa', reason=reason))
        counts['bindings'][state] += 1
        if ordinal == 0:
            counts['roots'][kind] += 1
        else:
            category = kind
            if kind == 'donor_field':
                category += '_header' if record == 1 and name != dictionary_zip.LIST else '_data'
            counts['children'][category] += 1
        counts['occurrences'] += 1
    return counts


def _sources(db, rev, totals, discrepancies, source_id=None):
    sources = {}
    for sid, digest, prov_hash, kind, fmt, text, raw in _source_rows(db, rev, source_id):
        metadata = json.loads(text)
        if (v1._digest(raw) != digest or v1._digest(text.encode()) != prov_hash
                or v1._canonical_provenance(metadata) != text
                or (kind, fmt) != (metadata['source_kind'], metadata['format'])):
            raise ValueError('Fuente o procedencia no íntegra')
        members = {}
        inventory = tuple(db.execute('SELECT member_no,member_name,member_sha256 FROM dict_member '
                                     'WHERE source_id=? ORDER BY member_no', (sid,)))
        for entry, stored in zip_longest(_expected_members(sid, raw, metadata, digest), inventory):
            if entry is None or stored is None or entry[:3] != stored:
                raise ValueError('Inventario de miembros inconsistente')
            number, name, member_hash, expected = entry
            counts = _member(db, rev, sid, number, name, expected, discrepancies)
            _add(totals, counts)
            members[number] = dict(name=name, sha256=member_hash, **counts)
        totals['members'] += len(members)
        sources[sid] = dict(content_sha256=digest, provenance_sha256=prov_hash, members=members)
    totals['sources'] = len(sources)
    actual = db.execute('SELECT count(*) FROM dict_occurrence_binding WHERE rev=? AND (? IS NULL OR source_id=?)', (rev,source_id,source_id)).fetchone()[0]
    if actual != totals['occurrences']:
        raise ValueError('Población de bindings inconsistente')
    return sources


def _aggregate(db, rev, sources, totals):
    for table, column, key in (('dict_definition_revision','lifecycle','definitions'),
                               ('dict_claim','role','claims')):
        for category, count in db.execute(f'SELECT {column},count(*) FROM {table} WHERE rev=? GROUP BY {column}', (rev,)):
            totals[key][category] = count
    for table, source, member, axis, layer in (
            ('dict_claim_evidence','source_id','member_no','purpose','evidence'),
            ('dict_donor_edge','from_source_id','from_member_no','relation_state','edges')):
        for sid, number, category, count in db.execute(
            f'SELECT {source},{member},{axis},count(*) FROM {table} WHERE rev=? GROUP BY {source},{member},{axis}', (rev,)):
            if sid not in sources or number not in sources[sid]['members']:
                raise ValueError('Localizador fuera de revisión')
            sources[sid]['members'][number][layer][category] += count
            totals[layer][category] += count


def _read_claim(db, rev, number):
    rows = v1._rows(db, f"""SELECT claim_no,property_id,{','.join(v2._CLAIM_FIELDS)},
        metric_unit,metric_text,factor_num,factor_den,{v2._CONTEXT_FIELDS}
        FROM dict_claim JOIN dict_context USING(context_id) WHERE rev=? AND claim_no=?""",(rev,number))
    if not rows:
        return None
    row, = rows
    row['context'] = {}
    for axis in v2._AXES:
        state, literal = row.pop(axis+'_state'), row.pop(axis+'_literal')
        row['context'][axis] = dict(state=state,literal=literal if state=='known' else None)
    row['evidence'] = v1._rows(db, """SELECT source_id,member_no,record_no,ordinal,purpose,note
        FROM dict_claim_evidence WHERE rev=? AND claim_no=? ORDER BY evidence_no""",(rev,number))
    return row


def _verify_initial_bindings(db, rev):
    # A source first appears in one import revision. Derive the initial
    # classification from the previous revision and physical descriptions.
    for (sid,fmt) in db.execute("""SELECT s.source_id,s.format FROM dict_source s
          JOIN dict_revision_source r USING(source_id) WHERE r.rev=?
          AND NOT EXISTS (SELECT 1 FROM dict_revision_source p
                          WHERE p.rev=? AND p.source_id=s.source_id)""",(rev,rev-1)):
        descriptions = {}
        if fmt != 'zip':
            for entity,literal,raw,prov in db.execute("""SELECT o.entity_literal,o.literal,o.raw_text,s.provenance_json
                FROM dict_occurrence o JOIN dict_source s USING(source_id)
                WHERE o.source_id=? AND o.kind='property'""",(sid,)):
                desc = v3._native_description(dict(raw_text=raw,format=fmt,provenance_json=prov))
                descriptions.setdefault((entity,literal),set()).add(desc)
        classified = {}
        for (entity,literal),values in descriptions.items():
            prior = db.execute("""SELECT d.property_id,r.native_description,r.lifecycle
                FROM dict_definition d JOIN dict_definition_revision r USING(property_id)
                WHERE r.rev=? AND d.entity=? AND d.native_literal=? AND d.discriminator_kind='none'""",
                (rev-1,entity,literal)).fetchone()
            ambiguous = db.execute("""SELECT 1 FROM dict_occurrence o
                JOIN dict_occurrence_binding b USING(source_id,member_no,record_no,ordinal)
                WHERE b.rev=? AND o.kind='property' AND o.entity_literal=? AND o.literal=?
                AND b.binding_state='ambiguous' LIMIT 1""",(rev-1,entity,literal)).fetchone()
            if prior and prior[2]=='withdrawn':
                binding = (None,'ambiguous','prior definition withdrawn')
            elif prior and values != {prior[1]}:
                binding = (None,'ambiguous','conflict with prior definition')
            elif ambiguous:
                binding = (None,'ambiguous','unresolved prior identity')
            elif len(values)!=1:
                binding = (None,'ambiguous','conflicting descriptions')
            else:
                if not prior:
                    prior = db.execute("""SELECT d.property_id,r.native_description,r.lifecycle
                        FROM dict_definition d JOIN dict_definition_revision r USING(property_id)
                        WHERE r.rev=? AND d.entity=? AND d.native_literal=? AND d.discriminator_kind='none'""",
                        (rev,entity,literal)).fetchone()
                    if not prior or prior[1] not in values or prior[2]!='active':
                        raise ValueError('Definición inicial incompatible')
                binding = (prior[0],'linked','documentary identity')
            classified[entity,literal] = binding
        root = None
        for kind,entity,literal,pid,state,reason in db.execute("""SELECT o.kind,o.entity_literal,o.literal,
            b.property_id,b.binding_state,b.reason FROM dict_occurrence o
            JOIN dict_occurrence_binding b USING(source_id,member_no,record_no,ordinal)
            WHERE b.rev=? AND o.source_id=? ORDER BY o.member_no,o.record_no,o.ordinal""",(rev,sid)):
            if kind=='property':
                root = classified[entity,literal]
                wanted = root
            elif kind=='option':
                wanted = root
            else:
                wanted = (None,'not_applicable','documentary donor' if fmt=='zip' else 'non-property record')
                root = wanted
            if (pid,state,reason)!=wanted:
                raise ValueError('Binding inicial no reproducible')


def _verify_binding_history(db, rev):
    keys = 'source_id,member_no,record_no,ordinal'
    expected = f"""SELECT {keys} FROM dict_occurrence
        JOIN dict_revision_source USING(source_id) WHERE rev=?"""
    actual = f'SELECT {keys} FROM dict_occurrence_binding WHERE rev=?'
    for number in range(1, rev+1):
        if any(db.execute(a+' EXCEPT '+b,(number,number)).fetchone()
               for a,b in ((expected,actual),(actual,expected))):
            raise ValueError('Población histórica de bindings incoherente')
        _verify_initial_bindings(db, number)
        if number == 1:
            continue
        checked = set()
        changes = db.execute("""SELECT n.source_id,n.member_no,n.record_no,n.ordinal,
            p.binding_state,p.property_id,n.binding_state,n.property_id,n.reason
            FROM dict_occurrence_binding n JOIN dict_occurrence_binding p
            USING(source_id,member_no,record_no,ordinal)
            WHERE n.rev=? AND p.rev=? AND (n.binding_state IS NOT p.binding_state
            OR n.property_id IS NOT p.property_id OR n.reason IS NOT p.reason)""",
            (number,number-1))
        for sid,member,record,ordinal,old_state,old_pid,state,pid,reason in changes:
            location = (sid,member,record,0)
            if (old_state,old_pid,state) != ('ambiguous',None,'linked') or pid is None:
                raise ValueError('Transición histórica de binding inválida')
            if location in checked:
                continue
            trace = v3._trace(reason)
            if not trace or trace['action'] not in ('correct_metadata','reconcile_binding'):
                raise ValueError('Binding histórico sin traza de transición')
            try:
                selected = v3._locator(trace['selected_root'],set(v2._LOCATOR))
                if selected != location:
                    raise ValueError('Localizador de transición incompatible')
                definition = v3._definition(db,number,pid)
                if definition['note'] != reason:
                    raise ValueError('Traza de definición incompatible')
                if trace['action'] == 'correct_metadata':
                    metadata = {k:definition[k] for k in v3._METADATA}
                    metadata['note'] = trace['note']
                    resolved,prepared,changed,root = v3._prepare(db,number-1,
                        dict(action=trace['action'],property_id=pid,changes=metadata,
                             evidence=trace['evidence'],selected_root=trace['selected_root']),trace['reason'])
                else:
                    resolved,prepared,changed,root,key = v3._prepare_reconciliation(db,number-1,
                        dict(action=trace['action'],property_id=trace['property_id'],
                             evidence=trace['evidence'],selected_root=trace['selected_root']),trace['reason'])
                    if trace['property_id'] is None:
                        resolved = pid
                        if prepared.get('new_identity') != (definition['entity'],definition['native_literal']):
                            raise ValueError('Identidad nueva incompatible')
                if (resolved,changed,root) != (pid,True,location) or any(
                        prepared[k] != definition[k] for k in v3._METADATA):
                    raise ValueError('Transición histórica no reproducible')
                if any((b['binding_state'],b['property_id'],b['reason']) != ('linked',pid,reason)
                       for b in v3._selected_bindings(db,number,location)):
                    raise ValueError('Transición incompleta de raíz y opciones')
            except (KeyError,TypeError,IndexError,AttributeError) as exc:
                raise ValueError('Traza histórica inválida') from exc
            checked.add(location)


def _verify_definition_history(db, rev):
    fields = (*v3._METADATA,'lifecycle','superseded_by_property_id')
    columns = ','.join(fields)
    for number in range(1,rev+1):
        for pid,entity,literal,discriminator,desc,translation,interpretation,declared,note,lifecycle,target in db.execute(
            """SELECT d.property_id,d.entity,d.native_literal,d.discriminator_kind,r.native_description,
            r.translation,r.interpretation,r.declared_type,r.note,r.lifecycle,r.superseded_by_property_id
            FROM dict_definition_revision r JOIN dict_definition d USING(property_id)
            WHERE r.rev=? AND NOT EXISTS (SELECT 1 FROM dict_definition_revision p
                       WHERE p.rev=? AND p.property_id=r.property_id)""",(number,number-1)):
            support = v1._rows(db,"""SELECT o.raw_text,s.format,s.provenance_json,b.reason
                FROM dict_occurrence_binding b JOIN dict_occurrence o USING(source_id,member_no,record_no,ordinal)
                JOIN dict_source s USING(source_id)
                WHERE b.rev=? AND b.property_id=? AND b.binding_state='linked'
                AND o.kind='property' AND o.entity_literal=? AND o.literal=?""",(number,pid,entity,literal))
            if ((discriminator,lifecycle,target,translation,interpretation,declared) != ('none','active',None,None,None,None)
                    or not any(v3._native_description(row)==desc and row['reason']==(note or 'documentary identity')
                               for row in support)):
                raise ValueError('Definición nueva sin respaldo documental')
            if note is not None:
                trace = v3._trace(note)
                if not trace or trace['action']!='reconcile_binding' or trace['property_id'] is not None:
                    raise ValueError('Traza de definición nueva inválida')
        reason, = db.execute('SELECT reason FROM dict_revision WHERE rev=?',(number,)).fetchone()
        changes = v1._rows(db,f"""SELECT property_id,{columns} FROM dict_definition_revision
            WHERE rev=? AND property_id IN (SELECT property_id FROM dict_definition_revision WHERE rev=?)
            EXCEPT SELECT property_id,{columns} FROM dict_definition_revision WHERE rev=?""",
            (number,number-1,number-1))
        for current in changes:
            pid = current['property_id']
            old, = v1._rows(db,f'SELECT {columns} FROM dict_definition_revision WHERE rev=? AND property_id=?',(number-1,pid))
            trace = v3._trace(current['note'])
            if not trace or trace['reason']!=reason:
                raise ValueError('Cambio histórico de definición sin traza')
            try:
                action = dict(action=trace['action'],property_id=pid,evidence=trace['evidence'])
                if trace['action'] in ('withdraw','substitute'):
                    action['note'] = trace['note']
                    if trace['action']=='substitute':
                        action['superseded_by_property_id'] = trace['superseded_by_property_id']
                    _, updated, changed, _ = v3._prepare_withdrawal(db,number-1,action,reason)
                elif trace['action']=='correct_metadata':
                    action['changes'] = {k:current[k] for k in v3._METADATA if k!='note' and current[k]!=old[k]}
                    action['changes']['note'] = trace['note']
                    if trace['selected_root'] is not None:
                        action['selected_root'] = trace['selected_root']
                        action['changes']['native_description'] = current['native_description']
                    _, updated, changed, _ = v3._prepare(db,number-1,action,reason)
                else:
                    action['selected_root'] = trace['selected_root']
                    action['property_id'] = trace['property_id']
                    resolved, updated, changed, _, _ = v3._prepare_reconciliation(db,number-1,action,reason)
                    if resolved != pid:
                        raise ValueError('Conciliación de definición incompatible')
                if not changed or dict(old,**updated) != {k:current[k] for k in fields}:
                    raise ValueError('Cambio histórico de definición no reproducible')
            except (KeyError,TypeError,IndexError,AttributeError) as exc:
                raise ValueError('Traza de definición inválida') from exc
        v3._validate_replacement_paths(db,number,{})


def _verify_history(db, rev):
    for expected, (number, parent) in enumerate(db.execute(
            'SELECT rev,parent_rev FROM dict_revision WHERE rev<=? ORDER BY rev', (rev,)), 1):
        if (number, parent) != (expected, expected-1 or None):
            raise ValueError('Cadena de revisiones incoherente')
    for number in range(2, rev+1):
        for table, columns in (('dict_revision_source','source_id'),
                               ('dict_definition_revision','property_id')):
            select = f'SELECT {columns} FROM {table} WHERE rev=?'
            if db.execute(select+' EXCEPT '+select,(number-1,number)).fetchone():
                raise ValueError('Población histórica perdida')
    _verify_binding_history(db, rev)
    _verify_definition_history(db, rev)
    dictionary_links._history(db, rev, None, False)
    # Claims are additive, including converted definition claims. Reconstruct
    # donor claims with the same V4.4 rules, not a second semantic interpretation.
    for (number,) in db.execute('SELECT DISTINCT claim_no FROM dict_claim WHERE rev<=? ORDER BY claim_no', (rev,)):
        first = donor._history(db, rev, number)
        row = _read_claim(db, rev, number)
        if row is None:
            raise ValueError('Claim histórico perdido')
        if row['role'] in ('donor_original','adaptation'):
            donor._reconstruct(db, rev, row)
        else:
            _verify_definition_claim(db, first, row)
        for entry in row['evidence']:
            v3._occurrence(db, rev, tuple(entry[k] for k in v2._LOCATOR))


def _verify_definition_claim(db, first, row):
    payload = dict(row)
    v2._validate_value(payload)
    v2._context_key(payload['context'])
    v2._active_property(db, first-1, payload['property_id'])
    ordinary = tuple(e for e in row['evidence'] if e['purpose'] != 'conversion')
    payload['evidence'] = ordinary
    if row['metric_state'] == 'converted':
        # V3 conversions preserve original claims and add a new derived claim.
        converted = [e for e in row['evidence'] if e['purpose']=='conversion']
        if len(converted) != 1:
            raise ValueError('Soporte de conversión inválido')
        note = json.loads(converted[0]['note'])
        anchor = note['anchor']
        action = dict(action='convert_dimension', anchor=anchor,
                      evidence={k:converted[0][k] for k in v2._LOCATOR},
                      **{k:note[k] for k in v3._CONVERSION_FIELDS})
        _, prepared, _, _ = v3._prepare_conversion(db,first-1,action,row['reason'])
        if prepared['conversion'] != {k:v for k,v in row.items() if k!='claim_no'}:
            raise ValueError('Conversión histórica inconsistente')
        payload['metric_state'] = 'unknown'
    v2._validate_axes(payload)
    purposes = v2._validate_evidence(db,first-1,payload['property_id'],ordinary)
    v2._validate_support(payload,purposes)


def _documentary_discrepancies(db, rev, discrepancies):
    for sid, member, record, ordinal, number in db.execute(
            """SELECT from_source_id,from_member_no,from_record_no,from_ordinal,edge_no
               FROM dict_donor_edge WHERE rev=? AND relation_state='unresolved'""",(rev,)):
        discrepancies.append(dict(code='EDGE_UNRESOLVED',layer='edge',
            locator=(sid,member,record,ordinal,number),expected=None,observed='unresolved',state='discrepa',
            reason='Relación documental no resuelta; no implica fallo de integridad'))
    for locator in db.execute("""SELECT b.source_id,b.member_no,b.record_no,b.ordinal
        FROM dict_occurrence_binding b JOIN dict_occurrence o USING(source_id,member_no,record_no,ordinal)
        WHERE b.rev=? AND o.kind='property' AND NOT EXISTS
        (SELECT 1 FROM dict_claim_evidence e WHERE e.rev=b.rev AND
        (e.source_id,e.member_no,e.record_no,e.ordinal)=(b.source_id,b.member_no,b.record_no,b.ordinal)
        AND e.purpose='original')""",(rev,)):
        discrepancies.append(dict(code='RAW_WITHOUT_CLAIM',layer='occurrence',locator=locator,
            expected=None,observed='no original claim evidence',state='no_evaluado',
            reason='No se declara equivalencia entre raw y claim; no evaluado'))


def query(catalog, revision):
    db = catalog.db
    db.execute('BEGIN')
    try:
        rev = _resolve(db, revision)
        totals = dict(_counts(), sources=0, members=0,
                      definitions=dict.fromkeys(('active','withdrawn'),0),
                      claims=dict.fromkeys(_ROLES,0))
        discrepancies = []
        sources = _sources(db, rev, totals, discrepancies)
        _verify_history(db, rev)
        _aggregate(db, rev, sources, totals)
        _documentary_discrepancies(db, rev, discrepancies)
        for source in sources.values():
            layer_counts = _counts()
            for member in source['members'].values():
                _add(layer_counts, {k:member[k] for k in layer_counts})
            source['totals'] = dict(layer_counts, members=len(source['members']))
        rates = dict(binding_coverage=_rate(sum(totals['bindings'].values()),totals['occurrences']),
                     claim_evidence_per_claim=_rate(sum(totals['evidence'].values()), sum(totals['claims'].values())))
        return dict(revision=rev, sources=sources, totals=totals, rates=rates, discrepancies=tuple(sorted(discrepancies,key=lambda d:(d["code"],d["locator"]))))
    finally:
        db.rollback()
