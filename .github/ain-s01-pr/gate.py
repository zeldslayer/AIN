"""PQA-01 Git V3 DOC PR: preparación documental, sin fusión ni producto."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

MAIN = '4b14d4bc2229e8568bd3cdb4ca4641c985d33415'
BASE = 'f4e013ba0104d309c8e1e661ca2812ff278c54b7'
TREE = 'b22718d2975222c2d564a5e55d21cce1f7ac8fe8'
DIR = '.github/ain-s01-pr/'
PROFILE = DIR + 'profile.json'
RECORD = DIR + 'REGISTRO_REVISION.json'
LOT = 'AIN-S01-PREPARACION-CIERRE'
MODIFIED = {'INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml'}
ADDED = {f'continuidad/fuentes/{LOT}_PROPUESTA.md',
         f'continuidad/fuentes/{LOT}_RESPUESTA.md',
         f'continuidad/planes/{LOT}.json', f'continuidad/cierres/{LOT}.json',
         DIR+'gate.py', DIR+'README.md', DIR+'test_gate.py', PROFILE, RECORD}
ALLOWED = MODIFIED | ADDED

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git(repo, *args):
    return subprocess.check_output(['git','-C',str(repo),'-c','core.autocrlf=false','-c','core.eol=lf',*args])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(data):
    def unique(pairs):
        out = {}
        for key, value in pairs:
            require(key not in out, 'clave JSON duplicada: '+key)
            out[key] = value
        return out
    return json.loads(data, object_pairs_hook=unique)

def inventory(repo, ref):
    result = {}
    for row in git(repo,'ls-tree','-r','-z',ref).split(b'\0'):
        if row:
            meta, name = row.split(b'\t',1)
            path = name.decode('utf-8')
            require(path not in result, 'ruta duplicada: '+path)
            result[path] = tuple(meta.decode('ascii').split())
    return result

def verify_base(repo):
    require(git(repo,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'árbol base incorrecto')
    result=inventory(repo,BASE)
    require(len(result)==1082,'inventario base incorrecto')
    return result

def validate_diff(base, candidate):
    require(set(candidate)==set(base)|ADDED,'inventario V3 DOC PR no exacto')
    changed={p for p in base if base[p]!=candidate[p]}
    require(changed==MODIFIED,'diff V3 DOC PR no exacto: '+str(sorted(changed^MODIFIED)))
    require(all(candidate[p][:2]==('100644','blob') for p in ALLOWED),'modo no autorizado')

def export(repo, ref, candidate, temp):
    path=temp/'snapshot.zip'
    git(repo,'archive','--format=zip','--output='+str(path),ref)
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None,'CRC inválido')
        names=[i.filename for i in z.infolist() if not i.is_dir()]
        require(len(names)==len(set(names)) and set(names)==set(candidate),'exportación no exacta')
        data={p:z.read(p) for p in names}
    for p,b in data.items():
        blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        require(blob==candidate[p][2],'blob distinto: '+p)
    return data

def overlay(data):
    expected={'version':'AIN-S01-GIT-V3-DOC-PR','base_commit':BASE,'base_tree':TREE,
              'modificaciones':sorted(MODIFIED),'adiciones':sorted(ADDED),
              'sha256_overlay':{p:sha(data[p]) for p in sorted(ALLOWED-{PROFILE})}}
    require(read_json(data[PROFILE])==expected,'perfil/huellas V3 DOC distintos')
    record=read_json(data[RECORD])
    require(record['base_commit']==BASE and record['base_tree']==TREE and
            set(record['cambios'])==ALLOWED,'registro de revisión distinto')
    for p, item in record['cambios'].items():
        require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and
                item['justificacion'].strip(),'registro incompleto: '+p)
    for key in ('revision_estandares','revision_especificacion'):
        item=record[key]
        require(item['estado']=='PASS' and item['evidencia'].strip() and
                item['hallazgos_materiales_abiertos']==[],'revisión no conforme: '+key)
    answer='Apruebo AIN-S01-PREPARACIÓN-CIERRE, el plan S01.0–S01.7 y el perfil PQA-01 V3 DOC. Prepara el PR documental y ejecuta sus controles. No integres en main, no inicies implementación ni AIN-04'
    ids=['AIN-S01-PREPARACIÓN-CIERRE', 'S01.0–S01.7', 'PQA-01 V3 DOC']
    require(data[f'continuidad/fuentes/{LOT}_RESPUESTA.md'].decode()==answer+'\n','respuesta literal distinta')
    plan=read_json(data[f'continuidad/planes/{LOT}.json'])
    close=read_json(data[f'continuidad/cierres/{LOT}.json'])
    require(plan['ids_esperados']==ids and close['texto_respuesta']==answer and
            [(x['id'],x['estado']) for x in close['resultados']]==
            [(i,'aprobacion_explicita') for i in ids],'población C01 S01 distinta')
    ticket=data['.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S01.md'].decode()
    require('Status: not-started' in ticket and 'Authorization: not-authorized' in ticket,'estado S01 alterado')

def c01(data,temp):
    root=temp/'projection'
    for p,b in data.items():
        f=root/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
    command="from pathlib import Path; import sys; sys.path.insert(0,'herramientas_documentales'); from verificar_continuidad import verify; verify(Path.cwd())"
    env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1')
    result=subprocess.run([sys.executable,'-B','-c',command],cwd=root,env=env,check=True,capture_output=True,text=True,encoding='utf-8')
    print(result.stdout,end='',flush=True)
    require('62 lotes, 346 registros, 0 pendientes' in result.stdout,'población C01 V3 incorrecta')
    require({p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob('*') if p.is_file()}==
            {p:sha(b) for p,b in data.items()},'proyección alterada por C01')

def validate_pr_base(ref):
    require(ref == MAIN, 'base PR cambió: requiere revalidación y nueva aprobación')

def inherited(doc_worktree, main_worktree, mode):
    require(git(doc_worktree,'rev-parse','HEAD').decode().strip()==BASE,'worktree V3 incorrecto')
    require(git(main_worktree,'rev-parse','HEAD').decode().strip()==MAIN,'worktree main incorrecto')
    subprocess.run([sys.executable,'-B','.github/ain-s01/gate.py',mode,
                    '--base-worktree',str(main_worktree.resolve())],cwd=doc_worktree,check=True)

def verify_history(repo, data):
    previous=git(repo,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')
    require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(previous),'continuidad anterior no preservada')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('entrada','salida'))
    parser.add_argument('--repo',type=Path,default=Path.cwd())
    parser.add_argument('--ref',default='HEAD')
    parser.add_argument('--pr-base',required=True)
    parser.add_argument('--doc-worktree',type=Path)
    parser.add_argument('--main-worktree',type=Path)
    parser.add_argument('--integrity-only',action='store_true')
    a=parser.parse_args()
    try:
        validate_pr_base(a.pr_base)
        base=verify_base(a.repo)
        git(a.repo,'merge-base','--is-ancestor',MAIN,BASE)
        if a.mode=='entrada':
            require(not a.integrity_only and a.doc_worktree is not None and a.main_worktree is not None,'entrada requiere bases V3 y V2')
            inherited(a.doc_worktree,a.main_worktree,'entrada')
            print('PASS: PQA-01 entrada V3 DOC PR / base V3 íntegra',flush=True)
        else:
            git(a.repo,'merge-base','--is-ancestor',BASE,a.ref)
            candidate=inventory(a.repo,a.ref)
            validate_diff(base,candidate)
            with tempfile.TemporaryDirectory(prefix='ain_s01_') as tmp:
                temp=Path(tmp);data=export(a.repo,a.ref,candidate,temp)
                overlay(data);verify_history(a.repo,data);c01(data,temp)
            if a.integrity_only:
                print('Integridad V3 DOC conforme; NO es PQA-01 salida completa',flush=True)
                return 0
            require(a.doc_worktree is not None and a.main_worktree is not None,'salida requiere bases V3 y V2')
            inherited(a.doc_worktree,a.main_worktree,'salida')
            print('PASS: PQA-01 salida V3 DOC PR; código, pruebas y grafo intactos; sin autorización de implementación',flush=True)
        return 0
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError,zipfile.BadZipFile) as exc:
        print('FAIL: '+str(exc),file=sys.stderr)
        if isinstance(exc,subprocess.CalledProcessError) and exc.stderr:
            print(exc.stderr,file=sys.stderr)
        return 1
if __name__=='__main__':
    sys.exit(main())
