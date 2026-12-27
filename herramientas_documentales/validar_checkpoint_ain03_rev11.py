"""Puerta REV-11: preservación acumulativa y regresión completa."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile
import validar_checkpoint_ain03_rev10_cierre as closure
from verificar_continuidad import verify, compare_prior

r2 = closure.r2
ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'herramientas_documentales/perfil_ain03_rev11.json'
RECORD = 'herramientas_documentales/REGISTRO_REVISION_REV11.json'
BASE = '902958ed3eafb5d274b7896ec875b99ef3cf5ea279d4da001daa4372baa53dcd'
CHANGED = {'codigo/ain/ground_gui.py': 'codigo/evidencia/archivo_v11012/ground_gui.py.txt',
           'INICIO_SIGUIENTE_CHAT.md': 'codigo/evidencia/archivo_v11012/INICIO_SIGUIENTE_CHAT.md.txt'}


def check(current):
    p = r2.json_read((ROOT / PROFILE).read_bytes())
    r2.require(p['version']=='AIN03-V1102-REV11' and p['base_sha256']==BASE
               and p['archivos_historicos']==CHANGED
               and p['minimo_producto']==39 and p['minimo_documental']==45,
               'Perfil REV-11 incorrecto')
    prior = p['archivos_previos']
    r2.require(len(prior)==858 and set(CHANGED)<=prior.keys(), 'Población base incorrecta')
    for path, h in prior.items():
        archived = CHANGED.get(path, path)
        r2.require(current.get(archived)==h, f'Base histórica alterada: {path}')
    for path,h in p['vigentes'].items():
        r2.require(current.get(path)==h, f'Vigente REV-11 alterado: {path}')
    r2.require(set(CHANGED)|{'codigo/tests/test_rev11.py'} <= p['vigentes'].keys(),
               'Código y nueva prueba no protegidos')
    # Reejecutar el control histórico completo con los 858 archivos previos
    # reconstruidos byte a byte (sin la nueva prueba). Nunca modificar el árbol vivo.
    with tempfile.TemporaryDirectory(prefix='ain_rev10_history_') as tmp:
        historic = Path(tmp)
        for path in prior:
            dest = historic/path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((ROOT/CHANGED.get(path,path)).read_bytes())
        previous_root = closure.ROOT
        try:
            closure.ROOT = historic
            closure.closure_checks(prior)
        finally:
            closure.ROOT = previous_root
    print('PASS: 858 archivos históricos preservados, dos excepciones autorizadas archivadas; R2 y REV-10-CIERRE intactos', flush=True)
    verify(ROOT)
    return prior


def diff(current, prior, args):
    r2.require(args.sha256_base==BASE and r2.sha(args.base.read_bytes())==BASE, 'SHA-256 base distinto')
    old,_ = r2.zip_inventory(args.base)
    r2.compare_inventory(prior,old,'Perfil REV-11/base')
    r2.require(args.registro==RECORD,'Registro incorrecto')
    d = r2.json_read((ROOT/RECORD).read_bytes())
    r2.require(d['base_sha256']==BASE,'Registro de otra base')
    changes = {p:'nuevo' if p not in old else 'eliminado' if p not in current else 'modificado'
               for p in current.keys()|old.keys() if current.get(p)!=old.get(p)}
    r2.require(set(changes)==set(d['cambios']), 'Diff no declarado')
    r2.require({p for p,a in changes.items() if a!='nuevo'}==set(CHANGED)
               and all(changes[p]=='modificado' for p in CHANGED), 'Alteración no autorizada')
    for path, action in changes.items():
        row=d['cambios'][path]
        r2.require(row['accion']==action and row['justificacion'].strip(),f'Justificación inválida: {path}')
    for axis in ('revision_estandares','revision_especificacion'):
        review=d[axis]
        r2.require(review['estado']=='PASS' and review['evidencia'].strip()
                   and review['hallazgos_materiales_abiertos']==[], 'Revisión no conforme')
    compare_prior(old,current)
    final,m=r2.zip_inventory(args.zip)
    r2.compare_inventory(final,current,'ZIP final/árbol')
    r2.require(m==(ROOT/r2.MANIFEST).read_bytes(),'Manifiesto ZIP distinto')
    print(f'PASS: {len(changes)} cambios declarados; CRC, contenido ZIP y fuentes protegidas', flush=True)


def regressions():
    # Controles R2 íntegros. Segundo pase de producto exige el mínimo aumentado.
    r2.regressions(ROOT)
    env=dict(os.environ, QT_QPA_PLATFORM='offscreen', PYTHONDONTWRITEBYTECODE='1')
    result=subprocess.run([sys.executable,'-B','-W','always::ResourceWarning','-m','unittest','discover',
                           '-s','tests','-v'],cwd=ROOT/'codigo',env=env,capture_output=True,text=True,
                          encoding='utf-8',errors='replace')
    log=result.stdout+result.stderr
    print(log,flush=True)
    r2.require(result.returncode==0 and re.search(r'^Ran 39 tests? in ',log,re.M)
               and re.search(r'^OK\s*$',log,re.M) and 'ResourceWarning:' not in log
               and not re.search(r'^.*\.\.\. skipped ',log,re.M), 'Regresión REV-11 incompleta')
    print('PASS: mínimo producto REV-11 39/39, sin omisiones', flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo',choices=('entrada','salida'))
    parser.add_argument('--base',type=Path)
    parser.add_argument('--sha256-base')
    parser.add_argument('--registro')
    parser.add_argument('--zip',type=Path)
    args=parser.parse_args()
    try:
        if args.modo=='salida':
            r2.require(all((args.base,args.sha256_base,args.registro,args.zip)), 'Salida requiere base, hash, registro y zip')
        else:
            r2.require(not any((args.base,args.sha256_base,args.registro,args.zip)), 'Entrada no admite parámetros de salida')
        current=r2.tree_inventory(ROOT)
        print(f'PASS: inventario exacto y manifiesto ({len(current)} archivos)',flush=True)
        prior=check(current)
        if args.modo=='salida':diff(current,prior,args)
        regressions()
        r2.compare_inventory(r2.tree_inventory(ROOT),current,'Árbol antes/después')
        if args.modo=='salida':print(f'SHA256 ZIP: {r2.sha(args.zip.read_bytes())}',flush=True)
        print(f'PQA-01 {args.modo.upper()}: PASS',flush=True)
        return 0
    except (ValueError,KeyError,TypeError,OSError,zipfile.BadZipFile) as exc:
        print(f'PQA-01 {args.modo.upper()}: FAIL — {exc}',file=sys.stderr,flush=True)
        return 1


if __name__=='__main__':
    sys.exit(main())
