"""PQA-01 Git V3 EXEC: persistencia aditiva S01.2."""
import argparse, hashlib, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path

BASE = '32a5f8e726762632b0830c2fe8e04b1848368399'
TREE = 'a9fa78c3fa60c68a7388afaa886d5551f200d902'
DIR = '.github/ain-s01-2/'
PROFILE = DIR + 'profile.json'
RECORD = DIR + 'REGISTRO_REVISION.json'
MODIFIED = {"INICIO_SIGUIENTE_CHAT.md", "codigo/ain/catalog.py", "codigo/ain/domain.py"}
ADDED = {".github/ain-s01-2/README.md",
         ".github/ain-s01-2/REGISTRO_REVISION.json",
         ".github/ain-s01-2/gate.py",
         ".github/ain-s01-2/profile.json",
         ".github/ain-s01-2/test_gate.py",
         ".github/workflows/ain-s01-2.yml",
         "codigo/evidencia/AIN-S01.2-TDD.txt",
         "codigo/evidencia/AIN-S01.2.md",
         "codigo/tests/test_s01_persistence.py",
         "continuidad/cierres/AIN-S01-2-DP01.json",
         "continuidad/fuentes/AIN-S01-2-DP01_PROPUESTA.md",
         "continuidad/fuentes/AIN-S01-2-DP01_RESPUESTA.md",
         "continuidad/planes/AIN-S01-2-DP01.json"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git(repo,*args):
    return subprocess.check_output(['git','-C',str(repo),'-c','core.autocrlf=false','-c','core.eol=lf',*args])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def inventory(repo,ref):
    result={}
    for row in git(repo,'ls-tree','-r','-z',ref).split(b'\0'):
        if row:
            meta, name = row.split(b'\t',1)
            path=name.decode('utf-8')
            require(path not in result,'ruta duplicada')
            result[path]=tuple(meta.decode('ascii').split())
    return result

def validate_diff(base,candidate):
    require(set(candidate)==set(base)|ADDED,'inventario S01.2 no exacto')
    require({p for p in base if base[p]!=candidate[p]}==MODIFIED,'ruta protegida o apuntador no actualizado')
    require(all(candidate[p][:2]==('100644','blob') for p in ADDED|MODIFIED),'modo inesperado')

def scan(repo,ref,inv,tmp):
    archive=tmp/'snapshot.zip'
    git(repo,'archive','--format=zip','--output='+str(archive),ref)
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None,'CRC inválido')
        names=[i.filename for i in z.infolist() if not i.is_dir()]
        require(len(names)==len(set(names)) and set(names)==set(inv),'exportación no exacta')
        data={p:z.read(p) for p in names}
    for p,b in data.items():
        require(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==inv[p][2],'blob distinto: '+p)
    return data

def c01(data,tmp):
    root=tmp/'projection'
    for p,b in data.items():
        file=root/p
        file.parent.mkdir(parents=True,exist_ok=True)
        file.write_bytes(b)
    command="from pathlib import Path; import sys; sys.path.insert(0,'herramientas_documentales'); from verificar_continuidad import verify; verify(Path.cwd())"
    r=subprocess.run([sys.executable,'-B','-c',command],cwd=root,env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'),check=True,capture_output=True,text=True,encoding='utf-8')
    print(r.stdout,end='',flush=True)
    require('65 lotes, 349 registros, 0 pendientes' in r.stdout,'C01 S01.2 población distinta')
    require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}=={p:sha(b) for p,b in data.items()},'C01 alteró proyección')

def verify_evidence(data):
    import csv, io
    rows=list(csv.DictReader(io.StringIO(data['especificacion/ux/G7_EVIDENCIA_R3/NetInfo_AI_current.tsv'].decode('utf-8-sig')),delimiter='\t'))
    require(len(rows)==771,'población G7 distinta')
    p={r['PrefabName']:r['AIType'] for r in rows}
    require(len(p)==771,'prefab duplicado')
    for name, ai in {'Basic Road':'RoadAI','Quay':'QuayAI','Flood Wall':'FloodWallAI','Canal':'CanalAI','Suburban Fence':'DecorationWallAI'}.items():
        require(p.get(name)==ai,'donante literal distinto: '+name)
    require(json.loads(data['especificacion/ux/G7_EVIDENCIA_R3/COTEJO.json'])['historicos']==761,'población histórica distinta')
    print('PASS: G7 771 filas; cinco pares literales; no asignación de AS',flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('entrada','salida'))
    parser.add_argument('--repo',type=Path,default=Path.cwd())
    a=parser.parse_args()
    try:
        require(git(a.repo,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'base incorrecta')
        git(a.repo,'merge-base','--is-ancestor',BASE,'HEAD')
        base=inventory(a.repo,BASE)
        require(len(base)==1116,'inventario base incorrecto')
        if a.mode=='entrada':
            with tempfile.TemporaryDirectory() as t:
                data=scan(a.repo,BASE,base,Path(t))
                verify_evidence(data)
            print('PASS: entrada S01.2 / base exacta; CI heredada obligatoria',flush=True)
            return 0
        current=inventory(a.repo,'HEAD')
        validate_diff(base,current)
        with tempfile.TemporaryDirectory() as t:
            tmp=Path(t)
            data=scan(a.repo,'HEAD',current,tmp)
            profile=json.loads(data[PROFILE])
            require(profile=={'version':'AIN-S01-GIT-V3-EXEC-S01.2','base_commit':BASE,'base_tree':TREE,'adiciones':sorted(ADDED),'modificaciones':sorted(MODIFIED),'sha256_overlay':{p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})}},'perfil o huellas distintas')
            record=json.loads(data[RECORD])
            require(record['base_commit']==BASE and record['base_tree']==TREE and set(record['cambios'])==ADDED|MODIFIED,'registro de revisión distinto')
            for p,item in record['cambios'].items():
                require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'registro incompleto')
            for axis in ('revision_estandares','revision_especificacion'):
                require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and record[axis]['hallazgos_materiales_abiertos']==[],'revisión abierta')
            require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(git(a.repo,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')),'historia no preservada')
            require(data["continuidad/fuentes/AIN-S01-2-DP01_RESPUESTA.md"].decode()=="[$mattpocock-skills](app://Plugin_a0c3a02aaba88191b9e13b5f5bb2ce75)  Apruebo S01.2-DP01, DP01.1–DP01.7. Ejecuta íntegramente AIN-S01.2 con payload aditivo, sin migración DDL, mediante TDD, regresión integral, C01 y PQA-01. No inicies S01.3 ni AIN-04 ni integres en main.\n",'respuesta no literal')
            for p in ('continuidad/fuentes/AIN-S01-2-DP01_PROPUESTA.md','continuidad/planes/AIN-S01-2-DP01.json'):
                require(data[p]==git(a.repo,'show','99c9c68ae8bf4d50185387348b902374be0a326b:'+p),'plan prospectivo alterado')
            verify_evidence(data)
            c01(data,tmp)
        print('PASS: salida S01.2; persistencia aditiva; históricos intactos, sin autorización S01.3',flush=True)
        return 0
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError,zipfile.BadZipFile) as e:
        print('FAIL: '+str(e),file=sys.stderr)
        if isinstance(e,subprocess.CalledProcessError) and e.stderr:
            print(e.stderr,file=sys.stderr)
        return 1

if __name__=='__main__':
    sys.exit(main())
