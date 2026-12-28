"""PQA-01 successor F02; immutable S01.2 gate runs on its original commit."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

BASE = 'a87ec435381a331e005355a31ce35f03839f8732'
TREE = '5e70587d35854eecefd92d62a5f677c8aaba1a4f'
DIR = '.github/ain-s01-2-f02/'
PROFILE = DIR + 'profile.json'
RECORD = DIR + 'REGISTRO_REVISION.json'
MODIFIED = {'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/domain.py', 'codigo/ain/catalog.py',
            '.github/workflows/ain-s01-2.yml'}
ADDED = {DIR+p for p in ('README.md','gate.py','test_gate.py','profile.json','REGISTRO_REVISION.json')} | {
    'codigo/tests/test_s01_persistence_f02.py',
    'codigo/evidencia/AIN-S01.2-F02.md', 'codigo/evidencia/AIN-S01.2-F02-TDD.txt',
    'continuidad/fuentes/AIN-S01-2-F02_PROPUESTA.md',
    'continuidad/fuentes/AIN-S01-2-F02_RESPUESTA.md',
    'continuidad/planes/AIN-S01-2-F02.json',
    'continuidad/cierres/AIN-S01-2-F02.json'}

old_path = Path(__file__).resolve().parent.parent / 'ain-s01-2' / 'gate.py'
spec = importlib.util.spec_from_file_location('s012_historical_gate', old_path)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
require, git, sha, inventory, scan = old.require, old.git, old.sha, old.inventory, old.scan

def validate_diff(base, candidate):
    require(set(candidate) == set(base) | ADDED, 'inventario F02 no exacto')
    require({p for p in base if base[p] != candidate[p]} == MODIFIED,
            'ruta protegida alterada o modificación omitida')
    require(all(candidate[p][:2] == ('100644', 'blob') for p in ADDED | MODIFIED),
            'modo inesperado')

def verify_payload_contract(base, data):
    before, after = (x['codigo/ain/catalog.py'].decode() for x in (base, data))
    def ddl(s):
        return s[s.index('SCHEMA_VERSION'):s.index('class MigrationRequired')], s[s.index('def migrate'):]
    require(ddl(before) == ddl(after), 'DDL/migración alterados')
    require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(base['INICIO_SIGUIENTE_CHAT.md']),
            'historia de continuidad alterada')

def verify_profile(data):
    expected = {'version':'AIN-S01-GIT-V3-EXEC-S01.2-F02', 'base_commit':BASE,
                'base_tree':TREE, 'adiciones':sorted(ADDED), 'modificaciones':sorted(MODIFIED),
                'sha256_overlay':{p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})}}
    require(json.loads(data[PROFILE]) == expected, 'perfil o huellas distintas')
    record = json.loads(data[RECORD])
    require(record['base_commit']==BASE and record['base_tree']==TREE and
            set(record['cambios'])==ADDED|MODIFIED, 'registro incompleto')
    for p,item in record['cambios'].items():
        require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and
                item['justificacion'].strip(), 'justificación ausente')
    for axis in ('revision_estandares','revision_especificacion'):
        require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and
                record[axis]['hallazgos_materiales_abiertos']==[], 'revisión abierta')

def verify_authorization(data):
    require(sha(data['continuidad/fuentes/AIN-S01-2-F02_PROPUESTA.md']) == '401ca552f75fb2c72e5ea3fc38d7579ae541183ae6e2b957cb614bec6b3445f7',
            'propuesta F02 alterada')
    require(sha(data['continuidad/fuentes/AIN-S01-2-F02_RESPUESTA.md']) == 'c72f46cc5fe0e88a3a541ef12b67d77a70d96099e4dfe250b5359d845211e399',
            'respuesta literal F02 alterada')

def c01(data, tmp):
    root = tmp/'projection'
    for p,b in data.items():
        target=root/p
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(b)
    cmd="from pathlib import Path; import sys; sys.path.insert(0,'herramientas_documentales'); from verificar_continuidad import verify; verify(Path.cwd())"
    r=subprocess.run([sys.executable,'-B','-c',cmd],cwd=root,check=True,capture_output=True,
                     text=True,encoding='utf-8',env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'))
    print(r.stdout,end='',flush=True)
    require('66 lotes, 350 registros, 0 pendientes' in r.stdout, 'C01 F02 población distinta')
    require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}
            == {p:sha(b) for p,b in data.items()}, 'C01 alteró proyección')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('entrada','salida'))
    p.add_argument('--repo',type=Path,default=Path.cwd())
    a=p.parse_args()
    try:
        require(git(a.repo,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'base incorrecta')
        git(a.repo,'merge-base','--is-ancestor',BASE,'HEAD')
        base=inventory(a.repo, BASE)
        require(len(base)==1129,'inventario base incorrecto')
        with tempfile.TemporaryDirectory() as t:
            tmp=Path(t)
            historical=scan(a.repo,BASE,base,tmp)
            old.verify_evidence(historical)
            if a.mode=='entrada':
                print('PASS: entrada F02; base exacta, PQA histórica obligatoria',flush=True)
                return 0
            current=inventory(a.repo,'HEAD')
            validate_diff(base,current)
            data=scan(a.repo,'HEAD',current,tmp)
            verify_payload_contract(historical,data)
            verify_profile(data)
            verify_authorization(data)
            old.verify_evidence(data)
            c01(data,tmp)
        print('PASS: salida F02; histórico y 64 pruebas preservados; no S01.3 ni AIN-04',flush=True)
        return 0
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError) as e:
        print('FAIL: '+str(e),file=sys.stderr)
        if isinstance(e,subprocess.CalledProcessError) and e.stderr:
            print(e.stderr,file=sys.stderr)
        return 1

if __name__=='__main__':
    sys.exit(main())
