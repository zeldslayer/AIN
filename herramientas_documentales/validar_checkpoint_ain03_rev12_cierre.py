"""PQA-01 REV-12-CIERRE; preservación integral del candidato y evidencia Windows."""
import argparse
import ast
from collections import Counter
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile
import validar_checkpoint_ain03_rev12_f02 as previous
from verificar_continuidad import verify, compare_prior

ROOT = Path(__file__).resolve().parents[1]
r2 = previous.r2
BASE = '692d7b26b6a40d356bf9d5d696b2a87c8d4fb3745b53392a7e134872f29db0ef'
PROFILE = 'herramientas_documentales/perfil_ain03_rev12_cierre.json'
RECORD = 'herramientas_documentales/REGISTRO_REVISION_REV12_CIERRE.json'
CHANGED = {'INICIO_SIGUIENTE_CHAT.md': 'codigo/evidencia/archivo_v11034/INICIO_SIGUIENTE_CHAT.md.txt'}
WINDOWS = 'continuidad/fuentes/AIN03-v1103.4-Windows.txt'
MANUAL = {'AIN03_V1101_MANUAL_F01.md': 8, 'AIN03_V11011_MANUAL.md': 3,
          'AIN03_V11012_MANUAL.md': 6, 'REV-11-VM_RESPUESTA.md': 8,
          'REV-11-F01-VM_RESPUESTA.md': 6}
WARNINGS = {'OpenThemeData() failed': 1166, 'propagateSizeHints()': 80,
            'Cannot find font directory': 0, 'QFont::setPointSizeF': 0,
            'does not support raise()': 1, 'does not support grabbing the keyboard': 1,
            'ResourceWarning': 0}


def acceptance():
    # Compare the actual Windows test identities to the unchanged suite.
    expected = set()
    for path in (ROOT/'codigo/tests').glob('test_*.py'):
        for cls in ast.parse(path.read_text(encoding='utf-8')).body:
            if isinstance(cls, ast.ClassDef):
                for method in cls.body:
                    if isinstance(method, ast.FunctionDef) and method.name.startswith('test_'):
                        expected.add((method.name, path.stem, cls.name))
    b = (ROOT/WINDOWS).read_bytes()
    r2.require(r2.sha(b) == '9f0a7170002580b2a864da58a2f279a3d182becd86acd9d0fe84f1874fbac68f',
               'Registro Windows distinto del original recibido')
    log = b.decode('utf-8-sig')
    pattern = r'^test_\w+ \(test_\w+\.\w+\.test_\w+\) \.\.\. *'
    matches = list(re.finditer(pattern, log, re.M))
    seen = []
    for i, match in enumerate(matches):
        fields = re.fullmatch(r'(test_\w+) \((test_\w+)\.(\w+)\.(test_\w+)\) \.\.\. *',match.group())
        r2.require(fields and fields[1] == fields[4], 'Identidad Windows inválida')
        seen.append(tuple(fields.group(j) for j in (1,2,3)))
        block = log[match.end():matches[i+1].start() if i+1<len(matches) else log.index('----------------------------------------------------------------------',match.end())]
        r2.require(block.strip().splitlines()[-1] == 'ok', f'Prueba Windows no aprobada: {fields[1]}')
    r2.require(len(expected) == len(seen) == len(set(seen)) == 49 and set(seen) == expected,
               'Población Windows distinta de suite sellada')
    r2.require(re.search(r'^Ran 49 tests in 4\.353s\s*\n\s*OK\s*$', log,re.M), 'Resumen Windows inválido')
    counts = {k:log.count(k) for k in WARNINGS}
    r2.require(counts == WARNINGS, 'Advertencias de evidencia Windows distintas')
    for filename, count in MANUAL.items():
        lines = (ROOT/'continuidad/fuentes'/filename).read_text(encoding='utf-8').splitlines()
        r2.require(sum(line.startswith('PASS — ') for line in lines) == count, 'Evidencia manual incompleta: '+filename)
    print('PASS: 49/49 identidades Windows únicas e iguales a suite; 4.353 s; 0 ResourceWarning; 1248 avisos Qt preservados',flush=True)
    print('PASS: 31/31 aprobaciones manuales acumuladas (8+3+6+8+6), observaciones originales intactas',flush=True)

    current = r2.json_read((ROOT/'continuidad/cierres/REV-12-VM-V11033.json').read_bytes())
    r2.require(len(current['resultados']) == 20 and all(x['estado']=='aprobacion_explicita' for x in current['resultados']), '20 PASS previos incompletos')
    for lot, n in [('REV-12-F02-VM',4),('REV-12-VM',8),('REV-12-F01-VM',6)]:
        close = r2.json_read((ROOT/f'continuidad/cierres/{lot}.json').read_bytes())
        r2.require(len(close['resultados']) == n and all(x['estado']=='aprobacion_explicita' for x in close['resultados']) and 'cubrieron también los 14 criterios anteriores' in close['texto_respuesta'], 'Cobertura manual incompleta')
    print('PASS: 55 aprobaciones acumuladas (31+20+4); 14 criterios cubiertos sin doble conteo', flush=True)


def check(current):
    p = r2.json_read((ROOT / PROFILE).read_bytes())
    r2.require(p['version'] == 'AIN03-V11034-REV12-CIERRE' and p['base_sha256'] == BASE
               and p['archivos_historicos'] == CHANGED and p['minimo_producto'] == 49
               and p['minimo_documental'] == 45, 'Perfil cierre incorrecto')
    prior = p['archivos_previos']
    r2.require(len(prior) == 1039, 'Población base incorrecta')
    for path, h in prior.items():
        r2.require(current.get(CHANGED.get(path, path)) == h, f'Histórico alterado: {path}')
    for path, h in p['vigentes'].items():
        r2.require(current.get(path) == h, f'Vigente alterado: {path}')
    r2.require(set(CHANGED) | {WINDOWS} <= p['vigentes'].keys(),
               'Falta protección de apuntador/evidencia')
    with tempfile.TemporaryDirectory(prefix='ain_rev12_close_history_') as tmp:
        historic = Path(tmp)
        for path in prior:
            dest = historic / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((ROOT / CHANGED.get(path, path)).read_bytes())
        previous_root = previous.ROOT
        try:
            previous.ROOT = historic
            previous.check(prior)
        finally:
            previous.ROOT = previous_root
    print('PASS: 1039 archivos de base preservados, único apuntador archivado; código y pruebas idénticos', flush=True)
    verify(ROOT)
    acceptance()
    return prior


def diff(current, prior, args):
    r2.require(args.sha256_base == BASE and r2.sha(args.base.read_bytes()) == BASE, 'SHA base distinto')
    old, _ = r2.zip_inventory(args.base)
    r2.compare_inventory(prior, old, 'Perfil cierre/base')
    r2.require(args.registro == RECORD, 'Registro incorrecto')
    record = r2.json_read((ROOT / RECORD).read_bytes())
    r2.require(record['base_sha256'] == BASE, 'Registro de otra base')
    changes = {p: 'nuevo' if p not in old else 'eliminado' if p not in current else 'modificado'
               for p in current.keys() | old.keys() if current.get(p) != old.get(p)}
    r2.require(set(changes) == set(record['cambios']), 'Diff no declarado')
    r2.require({p for p, a in changes.items() if a != 'nuevo'} == set(CHANGED)
               and all(changes[p] == 'modificado' for p in CHANGED), 'Alteración fuera de alcance')
    for path, action in changes.items():
        row = record['cambios'][path]
        r2.require(row['accion'] == action and row['justificacion'].strip(), f'Justificación inválida: {path}')
    for axis in ('revision_estandares', 'revision_especificacion'):
        review = record[axis]
        r2.require(review['estado'] == 'PASS' and review['evidencia'].strip()
                   and review['hallazgos_materiales_abiertos'] == [], 'Revisión no conforme')
    compare_prior(old, current)
    final, manifest = r2.zip_inventory(args.zip)
    r2.compare_inventory(final, current, 'ZIP/árbol')
    r2.require(manifest == (ROOT / r2.MANIFEST).read_bytes(), 'Manifiesto ZIP distinto')
    print(f'PASS: {len(changes)} cambios declarados; diff, CRC, historial y contenido del ZIP', flush=True)


def regressions():
    r2.regressions(ROOT)
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen', PYTHONDONTWRITEBYTECODE='1')
    result = subprocess.run([sys.executable, '-B', '-W', 'always::ResourceWarning', '-m', 'unittest',
                             'discover', '-s', 'tests', '-v'], cwd=ROOT/'codigo', env=env,
                            capture_output=True, text=True, encoding='utf-8', errors='replace')
    log = result.stdout + result.stderr
    print(log, flush=True)
    r2.require(result.returncode == 0 and re.search(r'^Ran 49 tests? in ', log, re.M)
               and re.search(r'^OK\s*$', log, re.M) and 'ResourceWarning:' not in log
               and not re.search(r'^.*\.\.\. skipped ', log, re.M), 'Regresión cierre incompleta')
    print('PASS: producto 49/49 sin omisiones', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo', choices=('entrada', 'salida'))
    parser.add_argument('--base', type=Path)
    parser.add_argument('--sha256-base')
    parser.add_argument('--registro')
    parser.add_argument('--zip', type=Path)
    args = parser.parse_args()
    try:
        if args.modo == 'salida':
            r2.require(all((args.base, args.sha256_base, args.registro, args.zip)), 'Salida requiere base/hash/registro/zip')
        else:
            r2.require(not any((args.base, args.sha256_base, args.registro, args.zip)), 'Entrada no admite parámetros de salida')
        current = r2.tree_inventory(ROOT)
        print(f'PASS: inventario exacto y manifiesto ({len(current)} archivos)', flush=True)
        prior = check(current)
        if args.modo == 'salida':
            diff(current, prior, args)
        regressions()
        r2.compare_inventory(r2.tree_inventory(ROOT), current, 'Árbol antes/después')
        if args.modo == 'salida':
            print(f'SHA256 ZIP: {r2.sha(args.zip.read_bytes())}', flush=True)
        print(f'PQA-01 {args.modo.upper()}: PASS', flush=True)
        return 0
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as exc:
        print(f'PQA-01 {args.modo.upper()}: FAIL — {exc}', file=sys.stderr, flush=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
