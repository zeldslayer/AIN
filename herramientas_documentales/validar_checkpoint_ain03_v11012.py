"""Puerta PQA-01. Solo lectura; Python 3, biblioteca estándar."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import zipfile
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'SHA256SUMS_WF_UX_08.txt'
PROTECTED = 'herramientas_documentales/base_protegida_r44b.json'
MIN_TESTS = 45

def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique_object(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, f'Clave JSON duplicada: {k}')
        result[k] = v
    return result

def json_read(data):
    return json.loads(data, object_pairs_hook=unique_object)

def safe_name(name):
    p = PurePosixPath(name)
    require(name and not p.is_absolute() and p.as_posix() == name and '..' not in p.parts and '\\' not in name and ':' not in name, f'Ruta no canónica: {name}')
    return name

def parse_manifest(data):
    result = {}
    for line in data.decode('utf-8').splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  \./(.+)', line)
        require(m is not None, 'Línea de manifiesto inválida')
        name = safe_name(m[2])
        require(name != MANIFEST and name not in result, f'Manifiesto duplicado o autorreferente: {name}')
        result[name] = m[1]
    require(bool(result), 'Manifiesto vacío')
    return result

def compare_inventory(actual, expected, label):
    missing = sorted(expected.keys() - actual.keys())
    extra = sorted(actual.keys() - expected.keys())
    changed = sorted(p for p in actual.keys() & expected.keys() if actual[p] != expected[p])
    require(not (missing or extra or changed), f'{label}: ausentes={missing}; extras={extra}; distintos={changed}')

def tree_inventory(root):
    actual = {}
    for p in root.rglob('*'):
        require(not p.is_symlink(), f'Enlace no permitido en checkpoint: {p.relative_to(root)}')
        if p.is_file():
            name = p.relative_to(root).as_posix()
            if name != MANIFEST:
                actual[safe_name(name)] = sha(p.read_bytes())
    expected = parse_manifest((root / MANIFEST).read_bytes())
    compare_inventory(actual, expected, 'Árbol/manifiesto')
    return actual

def zip_inventory(path):
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None, f'CRC incorrecto: {path.name}')
        names = [i.filename for i in z.infolist()]
        require(len(names)==len(set(names)), 'ZIP contiene rutas duplicadas')
        actual = {}
        for item in z.infolist():
            name = item.filename.rstrip('/') if item.is_dir() else item.filename
            safe_name(name)
            require((item.external_attr >> 16) & 0o170000 != 0o120000, f'Enlace ZIP no permitido: {name}')
            if not item.is_dir() and name != MANIFEST:
                actual[name] = sha(z.read(item))
        manifest_bytes = z.read(MANIFEST)
        compare_inventory(actual, parse_manifest(manifest_bytes), f'ZIP/manifiesto {path.name}')
    return actual, manifest_bytes

def protected_check(root, current):
    snapshot = json_read((root / PROTECTED).read_bytes())
    expected = snapshot['archivos']
    require(isinstance(expected, dict) and expected, 'Referencia protegida vacía')
    profile = json_read((root / 'herramientas_documentales/perfil_ain03_v1101.json').read_bytes())
    require(profile['version'] == 'AIN03-V1101-REV10', 'Perfil AIN03 desconocido')
    require(current[PROTECTED] == profile['base_protegida_sha256'], 'Base histórica alterada')
    change = profile['cambio']
    name = 'codigo/ain/ground_gui.py'
    archive = 'codigo/evidencia/archivo_v1100/ground_gui.py.txt'
    require(change['ruta'] == name and change['archivo_historico'] == archive, 'Excepción fuera de alcance')
    require(expected[name] == change['anterior'] == current[archive], 'Versión histórica no preservada')
    f01 = json_read((root / 'herramientas_documentales/perfil_ain03_v11011.json').read_bytes())
    require(f01['version'] == 'AIN03-V11011-REV10-F01', 'Perfil F01 desconocido')
    require(current['herramientas_documentales/perfil_ain03_v1101.json'] == f01['perfil_previo_sha256'],
            'Perfil v1.101 alterado')
    require(current['herramientas_documentales/validar_checkpoint_ain03_v1101.py'] == f01['validador_previo_sha256'],
            'Validador v1.101 alterado')
    revised = f01['cambio']
    v1101_archive = 'codigo/evidencia/archivo_v1101/ground_gui.py.txt'
    require(revised['ruta'] == name and revised['archivo_historico'] == v1101_archive,
            'Excepción F01 fuera de alcance')
    require(change['vigente'] == revised['anterior'] == current[v1101_archive],
            'Versión v1.101 no preservada')
    r2 = json_read((root / 'herramientas_documentales/perfil_ain03_v11012.json').read_bytes())
    require(r2['version'] == 'AIN03-V11012-REV10-R2', 'Perfil R2 desconocido')
    require(current['herramientas_documentales/perfil_ain03_v11011.json'] == r2['perfil_previo_sha256']
            and current['herramientas_documentales/validar_checkpoint_ain03_v11011.py'] == r2['validador_previo_sha256'],
            'Perfil/validador F01 alterados')
    view = 'codigo/ain/ground_view.py'
    allowed = {name: revised['vigente'], view: expected[view]}
    require(set(r2['cambios']) == set(allowed), 'Excepción R2 fuera de alcance')
    for path, old_hash in allowed.items():
        row = r2['cambios'][path]
        archive = 'codigo/evidencia/archivo_v11011/' + PurePosixPath(path).name + '.txt'
        require(row['archivo_historico'] == archive and row['anterior'] == old_hash == current[archive]
                and current[path] == row['vigente'], f'Historia o código R2 alterado: {path}')
    test_r2 = r2['regresion']
    require(test_r2['ruta'] == 'codigo/tests/test_rev10_r2.py'
            and current[test_r2['ruta']] == test_r2['sha256']
            and test_r2['minimo_producto'] == 35 and test_r2['minimo_documental'] == 45,
            'Regresión R2 alterada')
    require(set(r2['fuentes']) == {
        'continuidad/fuentes/AIN03_REV10_R2_AUTORIZACION.md',
        'continuidad/fuentes/AIN03_V11011_MANUAL.md',
        'continuidad/fuentes/AIN03_V11011_WINDOWS.txt',
        'continuidad/fuentes/AIN03_V1101_MANUAL_F01.md'}, 'Fuentes R2 incompletas')
    for path, h in r2['fuentes'].items():
        require(current[path] == h, f'Fuente R2 alterada: {path}')
    new_test = f01['regresion']
    require(new_test['ruta'] == 'codigo/tests/test_rev10_f01.py'
            and current[new_test['ruta']] == new_test['sha256']
            and new_test['minimo_producto'] == 33, 'Regresión F01 alterada')
    for path, h in expected.items():
        if path not in allowed:
            require(current.get(path) == h, f'Archivo protegido alterado: {path}')
    test = profile['regresion']
    require(test['ruta'] == 'codigo/tests/test_rev10.py' and current[test['ruta']] == test['sha256']
            and test['minimo_producto'] == 32, 'Regresión REV-10 alterada')
    print(f'PASS: {len(expected)} huellas históricas (137 activas, 2 archivadas), REV-10, F01, R2, archivos históricos y pruebas adicionales', flush=True)


def regressions(root):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    cmds = [
        ['herramientas_documentales/extraer_r3.py'],
        ['herramientas_documentales/verificar_grafo.py'],
        ['herramientas_documentales/verificar_precedencia.py'],
        ['-m', 'unittest', 'discover', '-s', 'herramientas_documentales', '-v']
    ]
    for i, args in enumerate(cmds):
        result = subprocess.run([sys.executable, *args], cwd=root, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
        output = result.stdout + result.stderr
        print(output, end='' if output.endswith('\n') else '\n', flush=True)
        require(result.returncode == 0, f'Control fallido: {args[0]}')
        if i < 3:
            require(output.startswith('PASS:'), f'Control sin prueba positiva: {args[0]}')
        else:
            m = re.search(r'^Ran (\d+) tests? in ', output, re.M)
            require(m and int(m[1]) >= MIN_TESTS and re.search(r'^OK\s*$', output, re.M), 'Regresión incompleta, omitida o no aprobada')
    env['QT_QPA_PLATFORM'] = 'offscreen'
    result = subprocess.run([sys.executable, '-B', '-W', 'always::ResourceWarning', '-m', 'unittest',
                             'discover', '-s', 'tests', '-v'], cwd=root/'codigo', env=env,
                            capture_output=True, text=True, encoding='utf-8', errors='replace')
    output = result.stdout + result.stderr
    print(output, end='' if output.endswith('\n') else '\n', flush=True)
    m = re.search(r'^Ran (\d+) tests? in ', output, re.M)
    require(result.returncode == 0 and m and int(m[1]) >= 35 and re.search(r'^OK\s*$', output, re.M)
            and 'ResourceWarning:' not in output and not re.search(r'^.*\.\.\. skipped ', output, re.M), 'Regresión producto incompleta, omitida o fallida')
    print('PASS: controles y regresión producto/Qt', flush=True)

def review_and_diff(root, current, base, base_hash, record):
    require(re.fullmatch(r'[0-9a-f]{64}', base_hash) and sha(base.read_bytes()) == base_hash, 'SHA-256 externo de la base no coincide')
    prior, _ = zip_inventory(base)
    record = safe_name(record)
    data = json_read((root / record).read_bytes())
    require(data['base_sha256'] == base_hash, 'Registro vinculado a otra base')
    for axis in ('revision_estandares', 'revision_especificacion'):
        review = data[axis]
        require(review['estado']=='PASS' and isinstance(review['evidencia'], str) and review['evidencia'].strip() and review['hallazgos_materiales_abiertos']==[], f'Revisión no conforme: {axis}')
    changes = {p: 'nuevo' if p not in prior else 'eliminado' if p not in current else 'modificado' for p in current.keys() | prior.keys() if prior.get(p) != current.get(p)}
    declared = data['cambios']
    require(set(changes)==set(declared), f'Diff no declarado: {sorted(changes.keys()-declared.keys())}; declaración sin diff: {sorted(declared.keys()-changes.keys())}')
    for name, action in changes.items():
        row = declared[name]
        require(row['accion']==action and isinstance(row['justificacion'],str) and row['justificacion'].strip(), f'Declaración incorrecta: {name}')
    for path in ('herramientas_documentales/perfil_ain03_v1101.json',
                 'herramientas_documentales/validar_checkpoint_ain03_v1101.py',
                 'herramientas_documentales/perfil_ain03_v11011.json',
                 'herramientas_documentales/validar_checkpoint_ain03_v11011.py'):
        if path in prior:
            require(prior[path] == current.get(path), 'Perfil/validador previo modificado')
    r2 = json_read((root / 'herramientas_documentales/perfil_ain03_v11012.json').read_bytes())
    require({p for p, action in changes.items() if action != 'nuevo'} ==
            {'codigo/ain/ground_gui.py', 'codigo/ain/ground_view.py', 'INICIO_SIGUIENTE_CHAT.md'},
            'Modificación/eliminación fuera del alcance de R2')
    for path, row in r2['cambios'].items():
        require(prior[path] == row['anterior'] == current[row['archivo_historico']],
                f'Archivo histórico distinto del ZIP base: {path}')
    # A checkpoint cannot silently replace its protection baseline.
    if PROTECTED in prior:
        require(prior[PROTECTED] == current.get(PROTECTED), 'Referencia protegida modificada; exige nuevo perfil autorizado')
    from verificar_continuidad import compare_prior
    compare_prior(prior, current)
    print(f'PASS: base fijada, {len(changes)} cambios exactos y registro de dos ejes conforme', flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo', choices=('entrada','salida'))
    parser.add_argument('--base', type=Path)
    parser.add_argument('--sha256-base')
    parser.add_argument('--registro')
    parser.add_argument('--zip', type=Path)
    args = parser.parse_args()
    try:
        if args.modo=='salida':
            require(all((args.base,args.sha256_base,args.registro,args.zip)), 'Salida requiere --base, --sha256-base, --registro y --zip')
        else:
            require(not any((args.base,args.sha256_base,args.registro,args.zip)), 'Entrada no admite parámetros de salida')
        current = tree_inventory(ROOT)
        print(f'PASS: inventario exacto y manifiesto ({len(current)} archivos)', flush=True)
        protected_check(ROOT,current)
        from verificar_continuidad import verify
        verify(ROOT)
        if args.modo=='salida':
            review_and_diff(ROOT,current,args.base,args.sha256_base,args.registro)
            final, manifest = zip_inventory(args.zip)
            compare_inventory(final,current,'ZIP final/árbol')
            require(manifest==(ROOT/MANIFEST).read_bytes(), 'Manifiesto ZIP no coincide byte a byte')
            print('PASS: CRC y contenido ZIP final', flush=True)
        regressions(ROOT)
        # Ensure the controls did not change the package after verification.
        compare_inventory(tree_inventory(ROOT),current,'Árbol antes/después')
        if args.modo=='salida':
            print(f'SHA256 ZIP: {sha(args.zip.read_bytes())}', flush=True)
        print(f'PQA-01 {args.modo.upper()}: PASS', flush=True)
        return 0
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as exc:
        print(f'PQA-01 {args.modo.upper()}: FAIL — {exc}', file=sys.stderr, flush=True)
        return 1

if __name__=='__main__':
    sys.exit(main())
