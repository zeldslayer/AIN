"""S01.3.4 execution gate; no persistence or later cut allowed."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN = '8384da7553d05330968fdac4b0363359edbb6fca'
BASE = '2fcbe3377d4ce1056f944a812d49ef2dedd14e3b'
BRANCH = 'ain-s01/s01-3'
REPO = 'zeldslayer/AIN'
DIR = '.github/ain-s01-3-4/'
RESPONSE = 'continuidad/fuentes/AIN-S01-3-4_RESPUESTA.md'
PROPOSAL = 'continuidad/fuentes/AIN-S01-3-4_PROPUESTA.md'
PLAN = 'continuidad/planes/AIN-S01-3-4.json'
CLOSE = 'continuidad/cierres/AIN-S01-3-4.json'
ADDED = {RESPONSE, PROPOSAL, PLAN, CLOSE, 'codigo/tests/test_s01_nsw.py',
         } | {DIR+p for p in (
             'gate.py','run_ci.py','test_gate.py','README.md','REGISTRO_REVISION.json','TDD.txt','profile.json')}
MODIFIED = {'codigo/ain/domain.py','INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml','.github/workflows/ain-s01-3.yml'}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def validate_diff(base, candidate):
    require(set(candidate)==set(base)|ADDED, 'inventario no exacto')
    require({p for p in base if base[p]!=candidate[p]}==MODIFIED, 'ruta protegida alterada')
    require(all(candidate[p][:2]==('100644','blob') for p in ADDED|MODIFIED), 'modo inesperado')

def validate_domain_history(previous, current):
    # Only the reviewed omission-marker correction may change the historical body.
    old=b'if not isinstance(datum, Datum) or not isinstance(datum.reason, str):'
    new=b'if not isinstance(datum, Datum) or isinstance(datum, _AbsentClassification) or not isinstance(datum.reason, str):'
    require(previous.count(old)==1, 'seam histórica inesperada')
    require(current.startswith(previous.replace(old,new,1)), 'histórico de dominio reescrito')

def validate_event(event, ref, repo, head, main, event_sha, payload):
    require(repo==REPO and main==MAIN and bool(head), 'repo o main incorrectos')
    if event=='push':
        require(ref=='refs/heads/'+BRANCH and event_sha==head, 'push no autorizado')
    elif event=='pull_request':
        pr=payload['pull_request']
        require(pr['head']['repo']['full_name']==REPO and pr['head']['ref']==BRANCH
                and pr['head']['sha']==head and pr['base']['repo']['full_name']==REPO
                and pr['base']['ref']=='main' and pr['base']['sha']==MAIN, 'PR no autorizado')
    else:
        raise ValueError('evento no autorizado')

def validate_authorization(data):
    require(hashlib.sha256(data).hexdigest()=='d44d5e3e14606d3f0884b99a79bc0d51cdcf01edf5966421c45c54b0b45a9d22', 'ratificación alterada')

def validate_workflows(pr_workflow, push_workflow):
    require(hashlib.sha256(pr_workflow).hexdigest() ==
            '81b81cd189a3b140468989ea0e6f97b8dd004c6961416e1c88f3ee4e81dbd2f9'
            and hashlib.sha256(push_workflow).hexdigest() ==
            '6f4563ad6cf35d16643a1486f3f7b512219855ff33cdfd6514ecfa2d1ff520cd',
            'enrutamiento aprobado alterado')

def validate_population(s, mode):
    expected={'entrada':'69 lotes, 355 registros, 0 pendientes','salida':'70 lotes, 356 registros, 0 pendientes'}[mode]
    require('PASS: C01 — '+expected+'; DO 115/115 (85 explícitos, 30 contextuales)' in s.splitlines(), 'población C01 incorrecta')

def load_old():
    path=Path(__file__).resolve().parent.parent/'ain-s01-2-f03'/'gate.py'
    spec=importlib.util.spec_from_file_location('historic_f03',path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main(mode):
    old=load_old()
    root=Path(__file__).resolve().parents[2]
    git,inventory,scan=old.git,old.inventory,old.scan
    head=git(root,'rev-parse','HEAD').decode().strip()
    main_sha=git(root,'rev-parse','refs/remotes/origin/main').decode().strip()
    event=os.environ.get('GITHUB_EVENT_NAME')
    payload=json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text(encoding='utf-8')) if event=='pull_request' else {}
    validate_event(event,os.environ.get('GITHUB_REF'),os.environ.get('GITHUB_REPOSITORY'),head,main_sha,os.environ.get('GITHUB_SHA'),payload)
    git(root,'merge-base','--is-ancestor',MAIN,BASE)
    git(root,'merge-base','--is-ancestor',BASE,'HEAD')
    before,current=inventory(root,BASE),inventory(root,'HEAD')
    validate_diff(before,current)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=scan(root,'HEAD',current,tmp)
        validate_authorization(data[RESPONSE])
        validate_workflows(data[".github/workflows/ain-ci.yml"],data[".github/workflows/ain-s01-3.yml"])
        for p in ('codigo/ain/domain.py','INICIO_SIGUIENTE_CHAT.md'):
            previous=git(root,'show',BASE+':'+p)
            if p.endswith('.py'):
                validate_domain_history(previous,data[p])
            else:
                require(data[p].endswith(previous), 'histórico reescrito: '+p)
        expected={'version':'AIN-S01-GIT-V3-EXEC-S01.3.4','base_commit':BASE,'main_commit':MAIN,
                  'adiciones':sorted(ADDED),'modificaciones':sorted(MODIFIED),
                  'sha256_overlay':{p:old.sha(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})}}
        require(json.loads(data[DIR+'profile.json'])==expected,'perfil o huellas incorrectos')
        record=json.loads(data[DIR+'REGISTRO_REVISION.json'])
        require(record['base_commit']==BASE and set(record['cambios'])==ADDED|MODIFIED,'registro incompleto')
        for p,item in record['cambios'].items():
            require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'registro sin justificación')
        for axis in ('revision_estandares','revision_especificacion'):
            require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and not record[axis]['hallazgos_materiales_abiertos'],'revisión abierta')
        import io
        from contextlib import redirect_stdout
        capture=io.StringIO()
        with redirect_stdout(capture):
            if mode=='entrada':
                old.c01(scan(root,BASE,before,tmp),tmp,'69 lotes, 355 registros, 0 pendientes')
            else:
                old.c01(data,tmp,'70 lotes, 356 registros, 0 pendientes')
        print(capture.getvalue(),end='',flush=True)
        validate_population(capture.getvalue(),mode)
    print('PASS: PQA S01.3.4 '+mode+'; persistencia, históricos y fases posteriores protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in ('entrada','salida'):
        raise SystemExit('modo inválido')
    main(sys.argv[1])
