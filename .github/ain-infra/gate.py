"""WF-INFRA-01-CI V1: audita el candidato sin alterar el producto sellado."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

BASE_COMMIT = '58f386cacf07464d3ae6057db85c3256a1298756'
BASE_TREE = 'cad784b66cd0f933dd127a47324781cefcb65b93'
ZIP_SHA256 = '6ddde47bcfeea12b372d74c038a0ba19ebb70807d3247e3061948848ae1769a9'
MANIFEST = 'SHA256SUMS_WF_UX_08.txt'
MANIFEST_SHA256 = '5bd83e9ef2f463d374fabcb311756b7c1d3e88fd2c144ef85823f485c8e3ecee'
C01 = {
    'continuidad/fuentes/WF-INFRA-01-CI_PROPUESTA.md',
    'continuidad/fuentes/WF-INFRA-01-CI_RESPUESTA.md',
    'continuidad/planes/WF-INFRA-01-CI.json',
    'continuidad/cierres/WF-INFRA-01-CI.json',
}
C01_HASHES = {
    'continuidad/fuentes/WF-INFRA-01-CI_PROPUESTA.md':'f30fbb76683657da4e1ed298d83f775987121dd87d429a72341361f60f46af23',
    'continuidad/fuentes/WF-INFRA-01-CI_RESPUESTA.md':'45810456b7a6b3861bf132e81c493677cb7dcac46a6432141e4dff684129de9e',
    'continuidad/planes/WF-INFRA-01-CI.json':'6ded258d2587064a4b0d36dc842ca81faf56af82cf76af4db32c2fc8e508fdae',
    'continuidad/cierres/WF-INFRA-01-CI.json':'7f114c732225add57112e0e68fc493dbaab6c66a394af6d15dbc4abdea920cd6',
}
PROFILE = '.github/ain-infra/profile.json'
RECORD = '.github/ain-infra/REGISTRO_REVISION.json'
ALLOWED = C01 | {
    '.github/workflows/ain-ci.yml',
    '.github/ain-infra/gate.py',
    '.github/ain-infra/test_gate.py',
    '.github/ain-infra/README.md',
    PROFILE, RECORD,
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), '-c', 'core.autocrlf=false', '-c', 'core.eol=lf', *args])

def inventory(repo, ref):
    result = {}
    for row in git(repo, 'ls-tree', '-r', '-z', ref).split(b'\0'):
        if row:
            meta, name = row.split(b'\t', 1)
            path = name.decode('utf-8')
            require(path not in result, 'ruta Git duplicada')
            result[path] = tuple(meta.decode('ascii').split())
    return result

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(data):
    def unique(items):
        out = {}
        for key, value in items:
            require(key not in out, f'clave duplicada: {key}')
            out[key] = value
        return out
    return json.loads(data, object_pairs_hook=unique)

def run(repo, ref, integrity_only):
    base = inventory(repo, BASE_TREE)
    candidate = inventory(repo, ref)
    require(len(base) == 1051 and all(x[:2] == ('100644','blob') for x in base.values()),
            'base sellada inválida')
    require(all(candidate.get(path) == item for path, item in base.items()),
            'contenido sellado modificado, eliminado o con modo distinto')
    extras = candidate.keys() - base.keys()
    require(extras == ALLOWED, f'inventario de infraestructura distinto: {sorted(extras ^ ALLOWED)}')
    require(all(candidate[path][:2] == ('100644','blob') for path in extras),
            'modo de infraestructura no autorizado')
    print('PASS: 1051 archivos sellados intactos; 10 adiciones de infraestructura sin cambios de producto', flush=True)

    with tempfile.TemporaryDirectory(prefix='ain_ci_') as temp:
        temp = Path(temp)
        archive = temp/'candidate.zip'
        git(repo, 'archive', '--format=zip', '--output='+str(archive), ref)
        with zipfile.ZipFile(archive) as z:
            require(z.testzip() is None, 'CRC de exportación incorrecto')
            names = [i.filename for i in z.infolist() if not i.is_dir()]
            require(len(names) == len(set(names)) and set(names) == candidate.keys(),
                    'exportación Git distinta del candidato')
            data = {name:z.read(name) for name in names}
        for name, content in data.items():
            blob = hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
            require(blob == candidate[name][2], f'exportación no conserva bytes: {name}')
        require(sha(data[MANIFEST]) == MANIFEST_SHA256, 'manifiesto sellado alterado')
        manifest = {}
        for line in data[MANIFEST].decode('utf-8').splitlines():
            digest, name = line.split('  ./', 1)
            require(name not in manifest, 'ruta duplicada en manifiesto')
            manifest[name] = digest
        base_hashes = {p:sha(data[p]) for p in base if p != MANIFEST}
        require(base_hashes == manifest, 'manifiesto SHA-256 no coincide con exportación')
        require(C01_HASHES.keys() == C01 and all(sha(data[p]) == h for p,h in C01_HASHES.items()),
                'ratificación C01 alterada')
        profile = read_json(data[PROFILE])
        require(profile == {'version':'WF-INFRA-01-CI-V1', 'base_commit':BASE_COMMIT,
                            'base_tree':BASE_TREE, 'zip_sha256':ZIP_SHA256,
                            'manifest_sha256':MANIFEST_SHA256,
                            'adiciones':sorted(ALLOWED)}, 'perfil de infraestructura inválido')
        record = read_json(data[RECORD])
        require(record['base_sha256'] == ZIP_SHA256 and set(record['cambios']) == ALLOWED
                and all(x['accion']=='nuevo' and x['justificacion'].strip()
                        for x in record['cambios'].values()), 'registro de cambio incompleto')
        for axis in ('revision_estandares','revision_especificacion'):
            review = record[axis]
            require(review['estado']=='PASS' and review['evidencia'].strip()
                    and review['hallazgos_materiales_abiertos']==[], 'registro de revisión no conforme')
        print('PASS: exportación Git íntegra, CRC, SHA-256 de 1050 archivos, perfil y diff exacto',flush=True)
        if integrity_only:
            return
        root = temp/'sealed'
        for name in base:
            p = root/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data[name])
        env = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8',
                   PYTHONDONTWRITEBYTECODE='1', QT_QPA_PLATFORM='offscreen')
        subprocess.run([sys.executable, '-B',
                        'herramientas_documentales/validar_checkpoint_ain03_rev12_cierre.py', 'entrada'],
                       cwd=root, env=env, check=True)
        require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}
                == {p:sha(data[p]) for p in base}, 'PQA alteró el árbol sellado')
        # Añade únicamente el nuevo lote a la proyección desechable después de
        # pasar la puerta histórica; verifica C01 acumulativo con su verificador original.
        for name in C01:
            p = root/name
            p.write_bytes(data[name])
        code = (
            "from pathlib import Path; import sys; "
            "sys.path.insert(0,'herramientas_documentales'); "
            "from verificar_continuidad import verify; verify(Path.cwd())"
        )
        result = subprocess.run([sys.executable, '-B', '-c', code], cwd=root,
                                env=env, check=True, capture_output=True, text=True, encoding='utf-8')
        print(result.stdout, end='', flush=True)
        require('59 lotes, 328 registros, 0 pendientes' in result.stdout,
                'población C01 acumulativa inesperada')
        require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}
                == {p:sha(data[p]) for p in base.keys() | C01}, 'proyección C01 alterada')
        print('PASS: salida Git V1; PQA-01 histórica, C01 acumulativo y árbol candidato preservados',flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--ref', default='HEAD')
    parser.add_argument('--integrity-only', action='store_true', help='Solo pruebas negativas; no autoriza fusión')
    args = parser.parse_args()
    try:
        run(args.repo.resolve(), args.ref, args.integrity_only)
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        print(f'FAIL: {exc}',file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
