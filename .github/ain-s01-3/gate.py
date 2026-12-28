"""S01.3.3 execution gate; no persistence or later cut allowed."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN = '8384da7553d05330968fdac4b0363359edbb6fca'
BASE = 'a26598b025508234f9bd9067ccd5b67a5316a3d0'
BRANCH = 'ain-s01/s01-3'
REPO = 'zeldslayer/AIN'
DIR = '.github/ain-s01-3/'
RESPONSE = 'continuidad/fuentes/AIN-S01-3-3_RESPUESTA.md'
PROPOSAL = 'continuidad/fuentes/AIN-S01-3-3_PROPUESTA.md'
PLAN = 'continuidad/planes/AIN-S01-3-3.json'
CLOSE = 'continuidad/cierres/AIN-S01-3-3.json'
ADDED = {RESPONSE, PROPOSAL, PLAN, CLOSE, 'codigo/tests/test_s01_variant.py',
         '.github/workflows/ain-s01-3.yml'} | {DIR+p for p in (
             'gate.py','run_ci.py','test_gate.py','README.md','REGISTRO_REVISION.json','TDD.txt','profile.json')}
MODIFIED = {'codigo/ain/domain.py','INICIO_SIGUIENTE_CHAT.md','.github/workflows/ain-ci.yml'}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def validate_diff(base, candidate):
    require(set(candidate)==set(base)|ADDED, 'inventario no exacto')
    require({p for p in base if base[p]!=candidate[p]}==MODIFIED, 'ruta protegida alterada')
    require(all(candidate[p][:2]==('100644','blob') for p in ADDED|MODIFIED), 'modo inesperado')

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
    require(hashlib.sha256(data).hexdigest()=='b0c9b8dc8a2dd8bcf1e1f15f5642bcaa258f6297a1641ccf6e604f844ee5b474', 'ratificación alterada')

def validate_workflows(pr_workflow, push_workflow):
    require(hashlib.sha256(pr_workflow).hexdigest() ==
            '1fe0a989f51202eb5e062fca7bc27eab8ae0b02bacb9fd3504ed28144ab2e642'
            and hashlib.sha256(push_workflow).hexdigest() ==
            '3b56ebbc9e7767ea9977293346ebceac929920190e46a0280a0f3a91b51d8cb7',
            'enrutamiento aprobado alterado')

def validate_population(s, mode):
    expected={'entrada':'68 lotes, 354 registros, 0 pendientes','salida':'69 lotes, 355 registros, 0 pendientes'}[mode]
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
            require(data[p].startswith(previous) if p.endswith('.py') else data[p].endswith(previous), 'histórico reescrito: '+p)
        expected={'version':'AIN-S01-GIT-V3-EXEC-S01.3.3','base_commit':BASE,'main_commit':MAIN,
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
                old.c01(scan(root,BASE,before,tmp),tmp,'68 lotes, 354 registros, 0 pendientes')
            else:
                old.c01(data,tmp,'69 lotes, 355 registros, 0 pendientes')
        print(capture.getvalue(),end='',flush=True)
        validate_population(capture.getvalue(),mode)
    print('PASS: PQA S01.3.3 '+mode+'; persistencia, históricos y fases posteriores protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in ('entrada','salida'):
        raise SystemExit('modo inválido')
    main(sys.argv[1])
