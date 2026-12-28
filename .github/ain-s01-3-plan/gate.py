"""PQA successor preparation: fail closed, no product change permitted."""
from pathlib import Path
import hashlib
import io
from contextlib import redirect_stdout
import importlib.util
import json
import os
import sys
import tempfile

BASE = '8384da7553d05330968fdac4b0363359edbb6fca'
PROSPECTIVE = '24afe0bd89d78f8d9d3f0ff64a8f6043ad1684ec'
F03 = '055b2aec10a8b6fd618d75a67553d19996883867'
BRANCH = 'ain-s01/s01-3-plan'
DIR = '.github/ain-s01-3-plan/'
RESPONSE = 'continuidad/fuentes/AIN-S01-3_PLAN_RESPUESTA.md'
PROPOSAL = 'continuidad/fuentes/AIN-S01-3_PLAN_PROPUESTA.md'
PLAN = 'continuidad/planes/AIN-S01-3-PLAN.json'
CLOSE = 'continuidad/cierres/AIN-S01-3-PLAN.json'
ADDED = {RESPONSE,PROPOSAL,PLAN,CLOSE,'.github/workflows/ain-s01-3-plan.yml'} | {
    DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','REGISTRO_REVISION.json','TDD.txt','profile.json')}
MODIFIED = {'INICIO_SIGUIENTE_CHAT.md'}

def require(ok,message):
    if not ok: raise ValueError(message)

def validate_diff(base,candidate):
    require(set(candidate)==set(base)|ADDED,'inventario no exacto')
    require({p for p in base if base[p]!=candidate[p]}==MODIFIED,'blob/mode protegido alterado o apuntador omitido')
    require(all(candidate[p][:2]==('100644','blob') for p in ADDED|MODIFIED),'modo inesperado')

def validate_event(event,ref,repo,event_sha,head,main):
    require(event=='push' and ref=='refs/heads/'+BRANCH and repo=='zeldslayer/AIN','ruta no autorizada')
    require(event_sha and event_sha==head,'HEAD no coincide con evento')
    require(main==BASE,'main divergente')

def validate_population(output,mode):
    expected={'entrada':'67 lotes, 351 registros, 0 pendientes','salida':'68 lotes, 354 registros, 0 pendientes'}[mode]
    require('PASS: C01 — '+expected+'; DO 115/115 (85 explícitos, 30 contextuales)' in output.splitlines(), 'población C01 incorrecta')

def validate_authorization(data):
    require(hashlib.sha256(data).hexdigest()=='bd4822dfae24f7a2eb3d473d1717f1a128d9108b458cc01fa4ec9941fef7bc74','ratificación alterada')

def load_old():
    path=Path(__file__).resolve().parent.parent/'ain-s01-2-f03'/'gate.py'
    spec=importlib.util.spec_from_file_location('historical_f03',path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def main(mode):
    old=load_old()
    root=Path(__file__).resolve().parents[2]
    git,inventory,scan=old.git,old.inventory,old.scan
    head=git(root,'rev-parse','HEAD').decode().strip()
    main_sha=git(root,'rev-parse','refs/remotes/origin/main').decode().strip()
    validate_event(os.environ.get('GITHUB_EVENT_NAME'),os.environ.get('GITHUB_REF'),os.environ.get('GITHUB_REPOSITORY'),os.environ.get('GITHUB_SHA'),head,main_sha)
    require(git(root,'rev-parse',BASE+'^{tree}')==git(root,'rev-parse',F03+'^{tree}'),'árbol de base no coincide con F03 auditado')
    git(root,'merge-base','--is-ancestor',BASE,'HEAD')
    before=inventory(root,BASE)
    current=inventory(root,'HEAD')
    validate_diff(before,current)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=scan(root,'HEAD',current,tmp)
        validate_authorization(data[RESPONSE])
        for path in (PLAN,PROPOSAL):
            require(data[path]==git(root,'show',PROSPECTIVE+':'+path),'presellado alterado')
        require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(git(root,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')),'historia alterada')
        profile=json.loads(data[DIR+'profile.json'])
        require(profile=={'version':'AIN-S01-GIT-V3-EXEC-S01.3-PREP','base_commit':BASE,
                          'adiciones':sorted(ADDED),'modificaciones':sorted(MODIFIED),
                          'sha256_overlay':{p:old.sha(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})}},'perfil o huellas distintas')
        record=json.loads(data[DIR+'REGISTRO_REVISION.json'])
        require(record['base_commit']==BASE and set(record['cambios'])==ADDED|MODIFIED,'registro incompleto')
        for p,item in record['cambios'].items():
            require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'registro sin justificación')
        for axis in ('revision_estandares','revision_especificacion'):
            require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and not record[axis]['hallazgos_materiales_abiertos'],'revisión abierta')
        capture=io.StringIO()
        with redirect_stdout(capture):
            if mode=='entrada':
                old.c01(scan(root,BASE,before,tmp),tmp,'67 lotes, 351 registros, 0 pendientes')
            else:
                old.c01(data,tmp,'68 lotes, 354 registros, 0 pendientes')
        print(capture.getvalue(),end='',flush=True)
        validate_population(capture.getvalue(),mode)
    print('PASS: PQA preparación S01.3 '+mode+'; producto intacto, implementación no autorizada',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in ('entrada','salida'): raise SystemExit('modo inválido')
    main(sys.argv[1])
