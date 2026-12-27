"""Control PQA-01/C01: registro documental inmutable por adición, sin red."""
import hashlib
import json
from pathlib import Path
import re

PROFILE = 'continuidad/PERFIL_V1.json'
PREFIXES = ('continuidad/planes/', 'continuidad/cierres/', 'continuidad/fuentes/')


def require(ok, message):
    if not ok:
        raise ValueError('C01: ' + message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    def unique(items):
        out = {}
        for k, v in items:
            require(k not in out, f'clave duplicada {k}')
            out[k] = v
        return out
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def reference(root, ref):
    name = ref['ruta']
    require(isinstance(name, str) and name.startswith(PREFIXES[2])
            and Path(name).as_posix() == name and '..' not in Path(name).parts
            and '\\' not in name and ':' not in name, 'ruta de fuente inválida')
    data = (root / name).read_bytes()
    require(digest(data) == ref['sha256'], f'fuente alterada: {name}')
    lines = data.decode('utf-8').splitlines()
    start, end = ref['desde'], ref['hasta']
    require(type(start) is int and type(end) is int and 1 <= start <= end <= len(lines),
            f'localizador inválido: {name}:{start}-{end}')
    text = '\n'.join(lines[start-1:end])
    require(bool(text.strip()), f'fuente vacía: {name}:{start}-{end}')
    return text


def compare_prior(prior, current):
    """Usado por salida de PQA; ninguna fuente, plan o cierre sellado desaparece."""
    for name, old_hash in prior.items():
        if name == PROFILE or name.startswith(PREFIXES):
            require(current.get(name) == old_hash, f'registro histórico alterado o ausente: {name}')
    if PROFILE in prior:
        require(current.get('herramientas_documentales/validar_checkpoint.py') ==
                prior.get('herramientas_documentales/validar_checkpoint.py'),
                'perfil PQA modificado; exige una migración expresamente autorizada')


def verify(root):
    profile = read_json(root / PROFILE)
    require(profile['version'] == 1, 'versión del perfil no admitida')
    for name, h in profile['huellas'].items():
        require(digest((root / name).read_bytes()) == h, f'huella C01 alterada: {name}')
    plans = {p.stem: read_json(p) for p in (root/'continuidad/planes').glob('*.json')}
    closes = {p.stem: read_json(p) for p in (root/'continuidad/cierres').glob('*.json')}
    require(not closes.keys()-plans.keys(), 'cierre sin plan previo')
    require(set(profile['lotes_genesis']) <= plans.keys() and
            set(profile['lotes_genesis']) <= closes.keys(), 'lote DO histórico ausente')
    ids_global, do_mapping, outcomes = set(), {}, {}
    pending = 0
    for lot, plan in sorted(plans.items()):
        require(plan['version'] == 1 and plan['lote'] == lot and plan['espacio'].strip()
                and plan['origen'].strip(), f'identidad de plan: {lot}')
        expected = plan['ids_esperados']
        decisions = plan['decisiones']
        require(expected and len(set(expected)) == len(expected)
                and [x['id'] for x in decisions] == expected, f'población no exacta: {lot}')
        for item in decisions:
            key = (plan['espacio'], item['id'])
            require(key not in ids_global, f'ID repetido: {key}')
            ids_global.add(key)
            text = reference(root, item['pregunta'])
            require(item['ancla'] and item['ancla'] in text and item['id'] in text,
                    f'anclaje de enunciado incorrecto: {key}')
            require(item['forma'] in ('pregunta_individual','fila_colectiva','correccion','ratificacion'),
                    f'forma desconocida: {key}')
            require(item['referencia'].strip(), f'referencia no declarada: {key}')
            if item['forma'] == 'correccion':
                require(item.get('sustituye'), f'corrección sin antecedente: {key}')
            if lot in profile['lotes_genesis']:
                match = re.search(r'\bP0*(\d+)\b',text.splitlines()[0])
                require(match and f'P{int(match[1]):03}' == item['referencia'],
                        f'P/DO no coincide con fuente: {key}')
                do_mapping[item['id']] = item['referencia']
        if 'marco_colectivo' in plan:
            reference(root, plan['marco_colectivo'])
        if any(i['forma']=='fila_colectiva' for i in decisions):
            require('marco_colectivo' in plan, f'falta el marco de preguntas colectivas: {lot}')
        if lot not in closes:
            pending += len(expected)
            continue
        close = closes[lot]
        require(close['version'] == 1 and close['lote'] == lot and close['origen'].strip(),
                f'identidad de cierre: {lot}')
        answer = reference(root, close['respuesta'])
        require(answer == close['texto_respuesta'], f'literal de respuesta alterado: {lot}')
        results = close['resultados']
        require([x['id'] for x in results] == expected, f'cierre incompleto/desalineado: {lot}')
        if 'confirmacion_asistente' in close:
            reference(root, close['confirmacion_asistente'])
        for result in results:
            state = result['estado']
            require(state in ('aprobacion_explicita','aprobacion_contextual','rechazo','diferido','correccion','pendiente'),
                    f'estado desconocido: {lot}/{result["id"]}')
            evidence = result['evidencia']
            ev = reference(root, evidence)
            main = close['respuesta']
            require(evidence['ruta'] == main['ruta'] and evidence['sha256'] == main['sha256']
                    and main['desde'] <= evidence['desde'] <= evidence['hasta'] <= main['hasta'],
                    f'evidencia fuera de la respuesta del usuario: {lot}/{result["id"]}')
            if state == 'aprobacion_contextual':
                require('confirmacion_asistente' in close, f'aprobación contextual sin confirmación: {lot}')
            if state == 'pendiente':
                pending += 1
            if lot in profile['lotes_genesis']:
                require(ev == answer, f'evidencia DO remite a otra respuesta: {lot}')
                outcomes[result['id']] = state
        if lot in profile['lotes_genesis']:
            span = f'{expected[0]}–{expected[-1]}'
            wanted = '> '+('Apruebo ' if lot not in ('RI11-DO-04','RI11-DO-05') else '')+span
            require(answer == wanted, f'respuesta DO/rango no coincidente: {lot}')
            want_state = 'aprobacion_explicita' if wanted.startswith('> Apruebo ') else 'aprobacion_contextual'
            require(all(x['estado']==want_state for x in results), f'naturaleza de aprobación alterada: {lot}')
    # Referencia independiente: matriz DO/P anterior a la recuperación; no la salida del extractor.
    matrix = (root/'especificacion/ux/RI11_MATRIZ_DO_P.md').read_text(encoding='utf-8')
    expected_do = dict(re.findall(r'^\| (DO\d{3}) \| (P\d{3}) \|',matrix,re.M))
    require(set(expected_do) == {f'DO{i:03}' for i in range(1,116)}
            and do_mapping == expected_do and set(outcomes) == set(expected_do),
            'población o correspondencia DO histórica incorrecta')
    require(sum(x=='aprobacion_explicita' for x in outcomes.values())==85
            and sum(x=='aprobacion_contextual' for x in outcomes.values())==30, 'balance DO incorrecto')
    # Correcciones deben referir a un ID registrado, con espacio explícito.
    for plan in plans.values():
        for item in plan['decisiones']:
            if item['forma']=='correccion':
                parent=item['sustituye']
                require((parent['espacio'],parent['id']) in ids_global and
                        (parent['espacio'],parent['id']) != (plan['espacio'],item['id']),
                        'antecedente de corrección no localizado')
    print(f'PASS: C01 — {len(plans)} lotes, {len(ids_global)} registros, {pending} pendientes; DO 115/115 (85 explícitos, 30 contextuales)',flush=True)
