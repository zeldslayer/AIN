"""PQA-01 Git V2, exclusivamente cierre documental AIN-03."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

BASE = '6e124bfa5db8540fc75d47920dc55406dd79fac0'
TREE = 'fe24ad4a5ae5790d45b778597f35b7e5991aada2'
ROOT = Path(__file__).resolve().parents[2]
DIR = '.github/ain-cierre/'
PROFILE = DIR + 'profile.json'
RECORD = DIR + 'REGISTRO_REVISION.json'
TRACKER = '.scratch/ain-vanilla-edition/revision_ux/'
GRAPH = TRACKER + 'DEPENDENCIAS.json'
MODIFIED = {
    'INICIO_SIGUIENTE_CHAT.md', TRACKER + 'issues/AIN-03.md',
    TRACKER + 'INDICE.md', GRAPH, '.github/workflows/ain-ci.yml',
}
C01 = {
    'continuidad/fuentes/AIN-03-CIERRE_PROPUESTA.md',
    'continuidad/fuentes/AIN-03-CIERRE_RESPUESTA.md',
    'continuidad/planes/AIN-03-CIERRE.json',
    'continuidad/cierres/AIN-03-CIERRE.json',
}
ADDED = C01 | {
    'codigo/evidencia/AIN03_CIERRE_v1.103.4.md',
    DIR + 'README.md', DIR + 'gate.py', DIR + 'test_gate.py', PROFILE, RECORD,
}
ALLOWED = MODIFIED | ADDED

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), '-c', 'core.autocrlf=false',
                                    '-c', 'core.eol=lf', *args])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(data):
    def unique(pairs):
        d = {}
        for key, value in pairs:
            require(key not in d, 'clave JSON duplicada: ' + key)
            d[key] = value
        return d
    return json.loads(data, object_pairs_hook=unique)

def inventory(repo, ref):
    out = {}
    for row in git(repo, 'ls-tree', '-r', '-z', ref).split(b'\0'):
        if row:
            meta, name = row.split(b'\t', 1)
            path = name.decode('utf-8')
            require(path not in out, 'ruta duplicada')
            out[path] = tuple(meta.decode('ascii').split())
    return out

def base_inventory(repo):
    require(git(repo, 'rev-parse', BASE + '^{tree}').decode().strip() == TREE,
            'árbol base no coincide')
    result = inventory(repo, BASE)
    require(len(result) == 1061, 'población base incorrecta')
    return result

def validate_graph(old, new):
    old = read_json(old)
    new = read_json(new)
    matches = [t for t in old['tickets'] if t['id'] == 'AIN-03']
    require(len(matches) == 1, 'ticket AIN-03 no único')
    ticket = matches[0]
    require(ticket['status'] == 'in-progress', 'estado base incorrecto')
    ticket['status'] = 'closed'
    ticket['authorization'] = 'owner-accepted-AA01-AIN-03-CIERRE-no-new-execution'
    require(old == new, 'grafo alterado fuera de estado/autorización AIN-03')
    require(sum(t['status'] == 'closed' for t in new['tickets']) == 3
            and sum(t['status'] == 'not-started' for t in new['tickets']) == 61,
            'población de estados incorrecta')

def validate_diff(base, candidate):
    require(set(candidate) == set(base) | ADDED, 'inventario V2 no exacto')
    changed = {p for p in base if base[p] != candidate[p]}
    require(changed == MODIFIED, 'diff V2 no exacto: ' + str(sorted(changed ^ MODIFIED)))
    require(all(candidate[p][:2] == ('100644','blob') for p in ALLOWED),
            'modo V2 no autorizado')

def export(repo, ref, candidate, temp):
    archive = temp/'candidate.zip'
    git(repo, 'archive', '--format=zip', '--output='+str(archive), ref)
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None, 'CRC incorrecto')
        names = [i.filename for i in z.infolist() if not i.is_dir()]
        require(len(names) == len(set(names)) and set(names) == set(candidate),
                'exportación V2 no exacta')
        data = {p:z.read(p) for p in names}
    for p, content in data.items():
        blob = hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
        require(blob == candidate[p][2], 'bytes Git no coinciden: '+p)
    return data

def validate_overlay(repo, data):
    profile = read_json(data[PROFILE])
    expected = {
        'version':'AIN-03-CIERRE-GIT-V2', 'base_commit':BASE, 'base_tree':TREE,
        'modificaciones':sorted(MODIFIED), 'adiciones':sorted(ADDED),
        'sha256_overlay':{p:sha(data[p]) for p in sorted(ALLOWED-{PROFILE})},
    }
    require(profile == expected, 'perfil/huellas V2 no coinciden')
    record = read_json(data[RECORD])
    require(record['base_commit'] == BASE and record['base_tree'] == TREE
            and set(record['cambios']) == ALLOWED, 'registro V2 no exacto')
    for p,x in record['cambios'].items():
        require(x['accion'] == ('modificado' if p in MODIFIED else 'nuevo')
                and x['justificacion'].strip(), 'registro V2 incompleto: '+p)
    for axis in ('revision_estandares','revision_especificacion'):
        r = record[axis]
        require(r['estado']=='PASS' and r['evidencia'].strip()
                and r['hallazgos_materiales_abiertos']==[], 'revisión V2 no conforme')
    validate_graph(git(repo, 'show', BASE+':'+GRAPH), data[GRAPH])
    answer = data['continuidad/fuentes/AIN-03-CIERRE_RESPUESTA.md'].decode('utf-8')
    require(answer.startswith('AA01: PASS. Apruebo AIN-03-CIERRE.')
            and 'No inicies AIN-04 ni integres en main sin mi aprobación expresa.' in answer,
            'falta autorización literal o restricciones')
    plan = read_json(data['continuidad/planes/AIN-03-CIERRE.json'])
    close = read_json(data['continuidad/cierres/AIN-03-CIERRE.json'])
    require(plan['ids_esperados'] == ['AA01','AIN-03-CIERRE']
            and [(x['id'],x['estado']) for x in close['resultados']]
            == [('AA01','aprobacion_explicita'),('AIN-03-CIERRE','aprobacion_explicita')],
            'disposición C01 V2 no exacta')

def v1(repo):
    # Ejecutar el gate histórico desde el blob exacto de la base, no una copia mutable.
    source = git(repo, 'show', BASE+':.github/ain-infra/gate.py')
    path = ROOT/'.github/ain-infra/gate.py'
    require(path.read_bytes().replace(b'\r\n',b'\n') ==
            source.replace(b'\r\n',b'\n'), 'gate V1 de trabajo distinto')
    ns = {'__name__':'ain_v1', '__file__':str(path)}
    exec(compile(source, str(path), 'exec'), ns)
    ns['run'](repo, BASE, False)

def c01(data, temp):
    root = temp/'projection'
    for p,blob in data.items():
        target = root/p
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(blob)
    env = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8',
               PYTHONDONTWRITEBYTECODE='1', QT_QPA_PLATFORM='offscreen')
    code = "from pathlib import Path; import sys; sys.path.insert(0,'herramientas_documentales'); from verificar_continuidad import verify; verify(Path.cwd())"
    result = subprocess.run([sys.executable,'-B','-c',code], cwd=root, env=env,
                            check=True,capture_output=True,text=True,encoding='utf-8')
    print(result.stdout,end='',flush=True)
    require('60 lotes, 330 registros, 0 pendientes' in result.stdout, 'población C01 V2 incorrecta')
    require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}
            == {p:sha(b) for p,b in data.items()}, 'C01 modificó la proyección')

def run(repo, ref, mode, integrity_only):
    base = base_inventory(repo)
    if mode == 'entrada':
        require(not integrity_only, 'entrada requiere PQA completa')
        v1(repo)
        print('PASS: PQA-01 entrada Git V2; base V1 íntegra',flush=True)
        return
    candidate = inventory(repo,ref)
    validate_diff(base,candidate)
    with tempfile.TemporaryDirectory(prefix='ain_cierre_') as tmp:
        temp = Path(tmp)
        data = export(repo,ref,candidate,temp)
        validate_overlay(repo,data)
        print('PASS: diff exacto, 1056 archivos previos intactos, 5 modificaciones, 10 adiciones; CRC y bytes Git/SHA-256',flush=True)
        if integrity_only:
            return
        git(repo,'merge-base','--is-ancestor',BASE,ref)
        v1(repo)
        c01(data,temp)
        print('PASS: PQA-01 salida Git V2; producto y pruebas intactos, C01 acumulativo; AIN-04 no iniciado',flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('entrada','salida'))
    parser.add_argument('--repo',type=Path,default=Path.cwd())
    parser.add_argument('--ref',default='HEAD')
    parser.add_argument('--integrity-only',action='store_true')
    a = parser.parse_args()
    try:
        run(a.repo.resolve(),a.ref,a.mode,a.integrity_only)
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError,zipfile.BadZipFile) as exc:
        print('FAIL: '+str(exc),file=sys.stderr)
        if isinstance(exc,subprocess.CalledProcessError) and exc.stderr:
            print(exc.stderr,file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
