"""PQA-01 de cierre REV-10: reutiliza controles R2 y añade protección acumulativa."""
import argparse
import ast
import sys
from pathlib import Path
import validar_checkpoint_ain03_v11012 as r2

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'herramientas_documentales/perfil_ain03_rev10_cierre.json'
POINTER = 'INICIO_SIGUIENTE_CHAT.md'
RECORD = 'herramientas_documentales/REGISTRO_REVISION_REV10_CIERRE.json'
BASE = '35bf2b9cb31fcef6ea796286d1a14ff1db4f6c5259914969de11a06746878419'


def closure_checks(current):
    r2.protected_check(ROOT, current)
    p = r2.json_read((ROOT / PROFILE).read_bytes())
    r2.require(p['version'] == 'AIN03-REV10-CIERRE-V11012' and p['base_sha256'] == BASE,
               'Identidad de cierre inválida')
    for path, h in p['archivos_previos'].items():
        r2.require(current.get(path) == h, f'Archivo de base alterado: {path}')
    for path, h in p['nuevas_fuentes'].items():
        r2.require(current.get(path) == h, f'Evidencia de cierre alterada: {path}')
    # El apuntador anterior queda completo, no se borra el historial.
    text = (ROOT / POINTER).read_bytes()
    first, _, _ = text.partition(b'\n')
    _, sep, previous = text.partition(b'## Antecedentes hist\xc3\xb3ricos (no operativos)\n')
    r2.require(sep and r2.sha(first + b'\n' + previous) == p['apuntador_previo_sha256'],
               'Historial del apuntador no preservado')
    sources = [('continuidad/fuentes/AIN03_V1101_MANUAL_F01.md', 8),
               ('continuidad/fuentes/AIN03_V11011_MANUAL.md', 3),
               ('continuidad/fuentes/AIN03_V11012_MANUAL.md', 6)]
    for path, n in sources:
        lines = (ROOT / path).read_text(encoding='utf-8').splitlines()
        r2.require(sum(line.startswith('PASS — ') for line in lines) == n, 'Validación manual incompleta')
    r2.require(p['manual_por_version'] == {'1.101': 8, '1.101.1': 3, '1.101.2': 6},
               'Población manual incorrecta')
    observed = []
    import re
    log = (ROOT / 'continuidad/fuentes/AIN03_V11012_WINDOWS_TRANSCRIPCION.md').read_text(encoding='utf-8')
    for line in log.splitlines():
        m = re.fullmatch(r'\| (\d+) \| ([\w.]+) \| ok \| ok \|', line)
        if m:
            r2.require(int(m[1]) == len(observed) + 1, 'Secuencia Windows no canónica')
            observed.append(m[2])
    expected = []
    for path in (ROOT / 'codigo/tests').glob('test_*.py'):
        for cls in ast.parse(path.read_text(encoding='utf-8')).body:
            if isinstance(cls, ast.ClassDef):
                expected += [f'{path.stem}.{cls.name}.{m.name}' for m in cls.body
                             if isinstance(m, ast.FunctionDef) and m.name.startswith('test_')]
    r2.require(observed == p['poblacion_windows'] and len(observed) == len(set(observed)) == len(expected) == 35
               and set(observed) == set(expected)
               and 'Ran 35 tests in 1.569s\n\nOK' in log
               and 'Ran 35 tests in 1.101s\n\nOK' in log,
               'Transcripción Windows incompleta o población distinta de la suite')
    close = r2.json_read((ROOT/'continuidad/cierres/REV-10-CIERRE.json').read_bytes())
    r2.require([x['id'] for x in close['resultados']] == [f'C{i:02}' for i in range(1,8)]
               and all(x['estado']=='aprobacion_explicita' for x in close['resultados']),
               'Ratificación C01–C07 incompleta')
    print(f"PASS: cierre REV-10 — {len(p['archivos_previos'])} archivos previos intactos más historial del apuntador; 17 manuales, Windows 35/35 x2 (evidencia transcrita), C01–C07 ratificados", flush=True)
    return p


def closure_diff(current, profile, base, base_hash, record):
    r2.require(base_hash == BASE and r2.sha(base.read_bytes()) == BASE, 'SHA-256 base no coincide')
    prior, _ = r2.zip_inventory(base)
    r2.require(profile['archivos_previos'] == {k:v for k,v in prior.items() if k != POINTER}
               and profile['apuntador_previo_sha256'] == prior[POINTER], 'Perfil de cierre no coincide con base')
    r2.require(record == RECORD, 'Registro no autorizado')
    data = r2.json_read((ROOT / record).read_bytes())
    r2.require(data['base_sha256'] == BASE, 'Base de revisión incorrecta')
    for axis in ('revision_estandares', 'revision_especificacion'):
        review = data[axis]
        r2.require(review['estado'] == 'PASS' and review['evidencia'].strip()
                   and review['hallazgos_materiales_abiertos'] == [], f'Revisión no conforme: {axis}')
    changes = {p: 'nuevo' if p not in prior else 'eliminado' if p not in current else 'modificado'
               for p in current.keys() | prior.keys() if prior.get(p) != current.get(p)}
    declared = data['cambios']
    r2.require(set(changes) == set(declared), 'Diff no declarado o declaración sin diff')
    r2.require({p for p, action in changes.items() if action != 'nuevo'} == {POINTER}
               and changes[POINTER] == 'modificado', 'Alteración no autorizada de base')
    for path, action in changes.items():
        r2.require(declared[path]['accion'] == action and declared[path]['justificacion'].strip(),
                   f'Declaración incorrecta de {path}')
    from verificar_continuidad import compare_prior
    compare_prior(prior, current)
    print(f'PASS: base fijada, {len(changes)} cambios documentales; código, pruebas, tickets, grafo y fuentes históricas intactos', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo', choices=('entrada','salida'))
    parser.add_argument('--base', type=Path)
    parser.add_argument('--sha256-base')
    parser.add_argument('--registro')
    parser.add_argument('--zip', type=Path)
    args = parser.parse_args()
    try:
        if args.modo == 'salida':
            r2.require(all((args.base,args.sha256_base,args.registro,args.zip)), 'Salida requiere base, hash, registro y zip')
        else:
            r2.require(not any((args.base,args.sha256_base,args.registro,args.zip)), 'Entrada no admite parámetros de salida')
        current = r2.tree_inventory(ROOT)
        print(f'PASS: inventario exacto y manifiesto ({len(current)} archivos)', flush=True)
        profile = closure_checks(current)
        from verificar_continuidad import verify
        verify(ROOT)
        if args.modo == 'salida':
            closure_diff(current, profile, args.base, args.sha256_base, args.registro)
            final, manifest = r2.zip_inventory(args.zip)
            r2.compare_inventory(final,current,'ZIP final/árbol')
            r2.require(manifest == (ROOT/r2.MANIFEST).read_bytes(), 'Manifiesto ZIP no coincide')
            print('PASS: CRC y contenido ZIP final', flush=True)
        r2.regressions(ROOT)
        r2.compare_inventory(r2.tree_inventory(ROOT),current,'Árbol antes/después')
        if args.modo == 'salida':
            print(f'SHA256 ZIP: {r2.sha(args.zip.read_bytes())}', flush=True)
        print(f'PQA-01 {args.modo.upper()}: PASS', flush=True)
        return 0
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f'PQA-01 {args.modo.upper()}: FAIL — {exc}', file=sys.stderr, flush=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
