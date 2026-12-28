"""F03 successor: all product and historical blobs must remain identical."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

BASE='a2166fc2989cbf53523bdfec9d8bdb7afd09f5a0'
TREE='27ce0c86d1981ab0a38d3a0ee026051a04c8e7ce'
DIR='.github/ain-s01-2-f03/'
PROFILE=DIR+'profile.json'
RECORD=DIR+'REGISTRO_REVISION.json'
MODIFIED={'.github/workflows/ain-ci.yml','.github/workflows/ain-s01-2.yml','INICIO_SIGUIENTE_CHAT.md'}
ADDED={DIR+p for p in ('README.md','gate.py','run_ci.py','test_route.py','test_gate.py','profile.json','REGISTRO_REVISION.json','TDD.txt')} | {
 'continuidad/fuentes/AIN-S01-2-F03_PROPUESTA.md','continuidad/fuentes/AIN-S01-2-F03_RESPUESTA.md',
 'continuidad/planes/AIN-S01-2-F03.json','continuidad/cierres/AIN-S01-2-F03.json'}
AUTH={
 'continuidad/fuentes/AIN-S01-2-F03_PROPUESTA.md':'c58798a1293c2d4aa9a8fc9e2286988b7316ad31b5bef9830df1c2abd095fcfc',
 'continuidad/fuentes/AIN-S01-2-F03_RESPUESTA.md':'5d60f4848e64ee9953ab6d93cf05014d6bf8a3e0655352f5bd478869a3c4a87e'}
path=Path(__file__).resolve().parent.parent/'ain-s01-2-f02'/'gate.py'
spec=importlib.util.spec_from_file_location('f02_historical_gate',path)
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
require,git,sha,inventory,scan=old.require,old.git,old.sha,old.inventory,old.scan

def validate_diff(base,candidate):
    require(set(candidate)==set(base)|ADDED,'inventario F03 no exacto')
    require({p for p in base if base[p]!=candidate[p]}==MODIFIED,'ruta protegida alterada o modificación omitida')
    require(all(candidate[p][:2]==('100644','blob') for p in ADDED|MODIFIED),'modo inesperado')

def verify_profile(data,history):
    expected={'version':'AIN-S01-GIT-V3-EXEC-S01.2-F03','base_commit':BASE,'base_tree':TREE,
              'adiciones':sorted(ADDED),'modificaciones':sorted(MODIFIED),
              'sha256_overlay':{p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})}}
    require(json.loads(data[PROFILE])==expected,'perfil/huellas F03')
    record=json.loads(data[RECORD])
    require(record['base_commit']==BASE and record['base_tree']==TREE and set(record['cambios'])==ADDED|MODIFIED,'registro incompleto')
    for p,item in record['cambios'].items():
        require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'justificación ausente')
    for axis in ('revision_estandares','revision_especificacion'):
        require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and record[axis]['hallazgos_materiales_abiertos']==[],'revisión abierta')
    require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(history),'historia alterada')
    for p,h in AUTH.items(): require(sha(data[p])==h,'autorización F03 alterada')

def c01(data,tmp,expected):
    root=tmp/'projection'
    for p,b in data.items():
        target=root/p
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(b)
    cmd="from pathlib import Path; import sys; sys.path.insert(0,'herramientas_documentales'); from verificar_continuidad import verify; verify(Path.cwd())"
    r=subprocess.run([sys.executable,'-B','-c',cmd],cwd=root,check=True,capture_output=True,text=True,encoding='utf-8',env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'))
    print(r.stdout,end='',flush=True)
    require(expected in r.stdout,'C01 F03 población distinta')
    require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}=={p:sha(b) for p,b in data.items()},'C01 alteró proyección')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('entrada','salida'))
    parser.add_argument('--repo',type=Path,default=Path.cwd())
    a=parser.parse_args()
    try:
        require(git(a.repo,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'base incorrecta')
        git(a.repo,'merge-base','--is-ancestor',BASE,'HEAD')
        base=inventory(a.repo,BASE)
        require(len(base)==1141,'inventario base incorrecto')
        if a.mode=='entrada':
            with tempfile.TemporaryDirectory() as t:
                tmp=Path(t)
                historical=scan(a.repo,BASE,base,tmp)
                c01(historical,tmp,'66 lotes, 350 registros, 0 pendientes')
            print('PASS: entrada F03; base F02 exacta, C01 base PASS, gate F02 histórico obligatorio')
            return 0
        current=inventory(a.repo,'HEAD')
        validate_diff(base,current)
        with tempfile.TemporaryDirectory() as t:
            tmp=Path(t)
            data=scan(a.repo,'HEAD',current,tmp)
            verify_profile(data,git(a.repo,'show',BASE+':INICIO_SIGUIENTE_CHAT.md'))
            c01(data,tmp,'67 lotes, 351 registros, 0 pendientes')
        print('PASS: salida F03; producto completo, 71 pruebas y perfiles históricos preservados')
        return 0
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError) as e:
        print('FAIL: '+str(e),file=sys.stderr)
        if isinstance(e,subprocess.CalledProcessError) and e.stderr: print(e.stderr,file=sys.stderr)
        return 1

if __name__=='__main__': sys.exit(main())
