"""Document-only successor gate: reject all product changes."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BASE='d949011a5565d0e43003c0d18667862f00971711'
TREE='c72f0e005f6d83a548cb6ca14e7146ed738183c0'
DIR='.github/ain-s01-5-rat/'
BRANCH='ain-s01/s01-5-rat'
REPO='zeldslayer/AIN'
ADDED={DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','profile.json','REGISTRO_REVISION.json')} | {
    '.github/workflows/ain-s01-5-rat.yml','especificacion/ux/AIN-S01_5_RATIFICACION.md',
    'continuidad/fuentes/AIN-S01-5_PLAN_RESPUESTA.md','continuidad/cierres/AIN-S01-5-PLAN.json'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md'}
POP={'entrada':'79 lotes, 371 registros, 4 pendientes','salida':'79 lotes, 371 registros, 0 pendientes'}
RESPONSE='continuidad/fuentes/AIN-S01-5_PLAN_RESPUESTA.md'
CLOSE='continuidad/cierres/AIN-S01-5-PLAN.json'
PLAN='continuidad/planes/AIN-S01-5-PLAN.json'
LITERAL="Ratifico S01.5-DP01 Sí, DP02 A, DP03 A y DP04 Sí. Materializa las cuatro decisiones aprobadas, aplica C01, PQA-01 y regresión integral. No inicies S01.5.2 ni AIN-04 ni integres en main."
SOURCE='continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md'
PLAN_HASH='85b746d2b409ac2ada6c616995dc401347bca5f7059e9847f99c1d7e99b2eae8'
SOURCE_HASH='8b6bce21f7d19ca5e0b2830feaf6af7e0b0d189d13e8605f5e7196f8c3b3ff75'

def require(ok, message):
    if not ok: raise ValueError(message)

def validate_diff(base,current):
    require(set(current)==set(base)|ADDED,'inventario no exacto')
    require({p for p in base if base[p]!=current[p]}==MODIFIED,'ruta protegida alterada')
    require(all(current[p][:2]==('100644','blob') for p in ADDED|MODIFIED),'modo inesperado')

def validate_event(event,ref,repo,head,main,event_sha):
    require(event=='push' and ref=='refs/heads/'+BRANCH and repo==REPO and head==event_sha and bool(head) and main==MAIN,'ruta no autorizada')

def validate_population(mode, text):
    require('PASS: C01 — '+POP[mode]+'; DO 115/115 (85 explícitos, 30 contextuales)' in text.splitlines(),'población C01 distinta')

def validate_ratification(data):
    identifiers=['S01.5-DP01','S01.5-DP02','S01.5-DP03','S01.5-DP04']
    require(digest(data[PLAN])==PLAN_HASH and digest(data[SOURCE])==SOURCE_HASH,'plan o preguntas selladas alterados')
    plan=json.loads(data[PLAN])
    require(plan['ids_esperados']==identifiers,'identidades DP incorrectas')
    require(data[RESPONSE]==(LITERAL+'\n').encode('utf-8'),'respuesta literal alterada')
    close=json.loads(data[CLOSE])
    require(close['version']==1 and close['lote']=='AIN-S01-5-PLAN' and close['texto_respuesta']==LITERAL,'cierre no corresponde')
    def ref(a,b):
        return {'ruta':RESPONSE,'sha256':digest(data[RESPONSE]),'desde':a,'hasta':b}
    require(close['respuesta']==ref(1,1),'referencia de respuesta incorrecta')
    require(close['resultados']==[{'id':ident,'estado':'aprobacion_explicita','evidencia':ref(1,1)} for ident in identifiers],'ratificación incompleta o disposición incorrecta')

def digest(data): return hashlib.sha256(data).hexdigest()

def expected_profile(data):
    return dict(version='AIN-S01-GIT-V3-S01.5-RAT',base_commit=BASE,main_commit=MAIN,
                adiciones=sorted(ADDED),modificaciones=sorted(MODIFIED),
                sha256_overlay={p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})})

def validate_profile(profile,data):
    require(profile==expected_profile(data),'perfil/hash distinto')

def main(mode):
    root=Path(__file__).resolve().parents[2]
    spec=importlib.util.spec_from_file_location('historic_f03',root/'.github/ain-s01-2-f03/gate.py')
    old=importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
    git,inventory,scan=old.git,old.inventory,old.scan
    head=git(root,'rev-parse','HEAD').decode().strip()
    main_sha=git(root,'rev-parse','refs/remotes/origin/main').decode().strip()
    validate_event(os.getenv('GITHUB_EVENT_NAME'),os.getenv('GITHUB_REF'),os.getenv('GITHUB_REPOSITORY'),head,main_sha,os.getenv('GITHUB_SHA'))
    git(root,'merge-base','--is-ancestor',MAIN,BASE)
    require(git(root,'rev-list','--parents','-n','1','HEAD').decode().strip().split()==[head,BASE],'padre no exacto')
    require(git(root,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'árbol base distinto')
    before,current=inventory(root,BASE),inventory(root,'HEAD')
    validate_diff(before,current)
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td); data=scan(root,'HEAD',current,tmp)
        validate_ratification(data)
        require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(git(root,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')),'historia alterada')
        validate_profile(json.loads(data[DIR+'profile.json']),data)
        record=json.loads(data[DIR+'REGISTRO_REVISION.json'])
        require(record['base_commit']==BASE and set(record['cambios'])==ADDED|MODIFIED,'registro incompleto')
        for p,item in record['cambios'].items():
            require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'justificación ausente')
        for axis in ('revision_estandares','revision_especificacion'):
            require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and record[axis]['hallazgos_materiales_abiertos']==[],'revisión abierta')
        import io
        from contextlib import redirect_stdout
        capture=io.StringIO()
        with redirect_stdout(capture):
            old.c01(scan(root,BASE,before,tmp) if mode=='entrada' else data,tmp,POP[mode])
        print(capture.getvalue(),end='',flush=True)
        validate_population(mode,capture.getvalue())
    print('PASS: PQA S01.5-RAT '+mode+'; producto e históricos protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in POP: raise SystemExit('modo inválido')
    main(sys.argv[1])
