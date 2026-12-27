"""PQA-01 REV-12-F01-R3; candidato, históricos protegidos y regresión acumulativa."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile
import validar_checkpoint_ain03_rev12_f01_r2 as previous
from verificar_continuidad import verify, compare_prior

ROOT = Path(__file__).resolve().parents[1]
r2 = previous.r2
BASE = '280090abd8da81c39bb43310b1bbae07b3a4166faa21be8539ccfbfd0e12a532'
PROFILE = 'herramientas_documentales/perfil_ain03_rev12_f01_r3.json'
RECORD = 'herramientas_documentales/REGISTRO_REVISION_REV12_F01_R3.json'
CHANGED = {
    'INICIO_SIGUIENTE_CHAT.md': 'codigo/evidencia/archivo_v11032/INICIO_SIGUIENTE_CHAT.md.txt',
    'codigo/ain/ground_gui.py': 'codigo/evidencia/archivo_v11032/ground_gui.py.txt',
    'codigo/ain/__main__.py': 'codigo/evidencia/archivo_v11032/__main__.py.txt',
}
NEW_TESTS = {'codigo/tests/test_rev12_f01_r3.py', 'codigo/tests/test_00_typography.py'}


def check(current):
    p = r2.json_read((ROOT / PROFILE).read_bytes())
    r2.require(p['version'] == 'AIN03-V11033-REV12-F01-R3' and p['base_sha256'] == BASE
               and p['archivos_historicos'] == CHANGED and p['minimo_producto'] == 48
               and p['minimo_documental'] == 45, 'Perfil REV-12 incorrecto')
    prior = p['archivos_previos']
    r2.require(len(prior) == 981, 'Población base incorrecta')
    for path, h in prior.items():
        r2.require(current.get(CHANGED.get(path, path)) == h, f'Histórico alterado: {path}')
    for path, h in p['vigentes'].items():
        r2.require(current.get(path) == h, f'Vigente alterado: {path}')
    r2.require(set(CHANGED) | NEW_TESTS <= p['vigentes'].keys(),
               'Falta protección de apuntador/evidencia')
    with tempfile.TemporaryDirectory(prefix='ain_rev12_f01_history_') as tmp:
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
    print('PASS: 981 archivos de base preservados; 3 versiones archivadas; motor, persistencia y 46 pruebas intactos', flush=True)
    verify(ROOT)
    return prior


def diff(current, prior, args):
    r2.require(args.sha256_base == BASE and r2.sha(args.base.read_bytes()) == BASE, 'SHA base distinto')
    old, _ = r2.zip_inventory(args.base)
    r2.compare_inventory(prior, old, 'Perfil REV-12/base')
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
    r2.require(result.returncode == 0 and re.search(r'^Ran 48 tests? in ', log, re.M)
               and re.search(r'^OK\s*$', log, re.M) and 'ResourceWarning:' not in log
               and not re.search(r'^.*\.\.\. skipped ', log, re.M), 'Regresión REV-12 incompleta')
    print('PASS: producto 48/48 sin omisiones', flush=True)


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
