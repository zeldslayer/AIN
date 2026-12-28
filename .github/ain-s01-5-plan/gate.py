"""S01.5.1 documentary planning gate; product protected."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BASE='faca3c637247439d1016910973b94c13003e91cf'
TREE='306a6055245f632da478c1482a758af1f459b348'
DIR='.github/ain-s01-5-plan/'
BRANCH='ain-s01/s01-5-plan-r2'
REPO='zeldslayer/AIN'
ADDED={DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','profile.json','REGISTRO_REVISION.json','ALCANCE.md','TDD.txt','REGRESION_LOCAL.txt','EVIDENCIA_CI_ENTRADA.json')} | {
    '.github/workflows/ain-s01-5-plan.yml','especificacion/ux/AIN-S01_5_PLAN.md',
    'continuidad/fuentes/AIN-S01-5-1_PROPUESTA.md','continuidad/fuentes/AIN-S01-5-1_RESPUESTA.md',
    'continuidad/planes/AIN-S01-5-1.json','continuidad/cierres/AIN-S01-5-1.json',
    'continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md','continuidad/planes/AIN-S01-5-PLAN.json'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md'}
POP={'entrada':'76 lotes, 365 registros, 0 pendientes','salida':'78 lotes, 370 registros, 4 pendientes'}
RESPONSE='continuidad/fuentes/AIN-S01-5-1_RESPUESTA.md'
CLOSE='continuidad/cierres/AIN-S01-5-1.json'
PLAN='continuidad/planes/AIN-S01-5-1.json'
LITERAL="## **Siguiente ejecución**\n\n**AIN-S01.5.1 — Auditoría de requisitos y planificación de la integración de los cinco servicios comunes, conforme a CA09 y CA06, preservando el aislamiento de los contratos familiares y definiendo la frontera pública TDD.**"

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

def validate_authorization(data):
    plan=json.loads(data[PLAN])
    require(plan['ids_esperados']==['AIN-S01.5.1'],'identidad autorización incorrecta')
    require(data[RESPONSE]==(LITERAL+'\n').encode('utf-8'),'respuesta literal alterada')
    close=json.loads(data[CLOSE])
    require(close['version']==1 and close['lote']=='AIN-S01-5-1' and close['texto_respuesta']==LITERAL,'cierre no corresponde')
    def ref(a,b):
        return {'ruta':RESPONSE,'sha256':digest(data[RESPONSE]),'desde':a,'hasta':b}
    require(close['respuesta']==ref(1,3),'referencia de respuesta incorrecta')
    require(close['resultados']==[{'id':'AIN-S01.5.1','estado':'aprobacion_explicita','evidencia':ref(3,3)}],'autorización incorrecta')
    rat=json.loads(data['continuidad/cierres/AIN-S01-4-PLAN.json'])
    require([x['id'] for x in rat['resultados']]==['S01.4-DP01','S01.4-DP02','S01.4-DP03','S01.4-DP04']
            and all(x['estado']=='aprobacion_explicita' for x in rat['resultados']), 'DP no ratificadas')

def digest(data): return hashlib.sha256(data).hexdigest()

def expected_profile(data):
    return dict(version='AIN-S01-GIT-V3-S01.5-PLAN-R2',base_commit=BASE,main_commit=MAIN,
                adiciones=sorted(ADDED),modificaciones=sorted(MODIFIED),
                sha256_overlay={p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})})

def validate_profile(profile,data):
    require(profile==expected_profile(data),'perfil/hash distinto')



DP_PLAN='continuidad/planes/AIN-S01-5-PLAN.json'
DP_SOURCE='continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md'
DP_CLOSE='continuidad/cierres/AIN-S01-5-PLAN.json'
DP_IDS=['S01.5-DP01','S01.5-DP02','S01.5-DP03','S01.5-DP04']
DP_SOURCE_SHA256='8b6bce21f7d19ca5e0b2830feaf6af7e0b0d189d13e8605f5e7196f8c3b3ff75'
DP_PLAN_SHA256='85b746d2b409ac2ada6c616995dc401347bca5f7059e9847f99c1d7e99b2eae8'
def validate_pending(data):
    require(DP_CLOSE not in data,'DP no ratificadas')
    plan=json.loads(data[DP_PLAN])
    require(plan['ids_esperados']==DP_IDS and [r['id'] for r in plan['decisiones']]==DP_IDS,'identidades DP incorrectas')
    require(digest(data[DP_SOURCE])==DP_SOURCE_SHA256 and digest(data[DP_PLAN])==DP_PLAN_SHA256,'preguntas o plan prospectivo alterados')
    reserve=json.loads(data['.github/ain-s01-4-cierre/MATRIZ_T04.json'])['reserva']
    require((reserve['id'],reserve['destino'],reserve['estado'])==('T04-09','S01.6','PENDIENTE_MANUAL'),'reserva previa alterada')

ENTRY_SHA256='ba28ad093abe84515fb96c737e46821c234e9cbba88af9fc84d2abba4bbf5290'
ENTRY_COUNTS=[8,10,7,7,7,7,7,9,93,13,9,9,12,15,9,11,11,11,16]
ENTRY_MARKERS=('PASS: C01 — 75 lotes, 364 registros, 0 pendientes; DO 115/115',
               'PASS: C01 — 76 lotes, 365 registros, 0 pendientes; DO 115/115',
               'PASS: PQA S01.4-CIERRE entrada','PASS: PQA S01.4-CIERRE salida',
               'PASS: 93 identidades de producto históricas intactas','Ran 93 tests','Ran 16 tests',
               'PASS: secuencia CI S01.4-CIERRE integral')
def validate_entry(e):
    require(e['base_commit']==BASE and e['run_id']==52351625717 and e['conclusion']=='success','CI entrada no exacta')
    jobs=e['jobs']
    require(len(jobs)==2 and {(j['id'],j['os'],j['conclusion']) for j in jobs}=={(161920475161,'ubuntu-latest','success'),(161920474631,'windows-latest','success')},'jobs no exactos')
    for j in jobs:
        require(j['conteos']==ENTRY_COUNTS and set(j['marcadores'])==set(ENTRY_MARKERS) and all(k in v for k,v in j['marcadores'].items()),'evidencia incompleta')
    require(digest(json.dumps(e,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==ENTRY_SHA256,'extractos CI alterados')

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
        validate_authorization(data)
        validate_pending(data)
        validate_entry(json.loads(data[DIR+'EVIDENCIA_CI_ENTRADA.json']))
        require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(git(root,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')),'historia alterada')
        validate_profile(json.loads(data[DIR+'profile.json']),data)
        record=json.loads(data[DIR+'REGISTRO_REVISION.json'])
        require(record['base_commit']==BASE and set(record['cambios'])==ADDED|MODIFIED,'registro incompleto')
        for p,item in record['cambios'].items():
            require(item['accion']==('modificado' if p in MODIFIED else 'nuevo') and item['justificacion'].strip(),'justificación ausente')
        for axis in ('revision_estandares','revision_especificacion'):
            require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip() and not record[axis]['hallazgos_materiales_abiertos'],'revisión abierta')
        import io
        from contextlib import redirect_stdout
        capture=io.StringIO()
        with redirect_stdout(capture):
            old.c01(scan(root,BASE,before,tmp) if mode=='entrada' else data,tmp,POP[mode])
        print(capture.getvalue(),end='',flush=True)
        validate_population(mode,capture.getvalue())
    print('PASS: PQA S01.5.1 '+mode+'; plan documental, producto e históricos protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in POP: raise SystemExit('modo inválido')
    main(sys.argv[1])
