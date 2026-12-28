"""S01.4-CIERRE documentary closure gate; product protected."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BASE='7997459115033d7547cbd9fdb81fd22e22292bd4'
TREE='4aa7c7f6a15f1b3ce7bd033c8302fffa59de7fac'
DIR='.github/ain-s01-4-cierre/'
BRANCH='ain-s01/s01-4-cierre'
REPO='zeldslayer/AIN'
ADDED={DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','profile.json','REGISTRO_REVISION.json','ALCANCE.md','TDD.txt','REGRESION_LOCAL.txt','MATRIZ_T04.json','EVIDENCIA_CI_ENTRADA.json')} | {
    '.github/workflows/ain-s01-4-cierre.yml','especificacion/ux/AIN-S01_4_CIERRE.md',
    'continuidad/fuentes/AIN-S01-4-CIERRE_PROPUESTA.md','continuidad/fuentes/AIN-S01-4-CIERRE_RESPUESTA.md',
    'continuidad/planes/AIN-S01-4-CIERRE.json','continuidad/cierres/AIN-S01-4-CIERRE.json'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md'}
POP={'entrada':'75 lotes, 364 registros, 0 pendientes','salida':'76 lotes, 365 registros, 0 pendientes'}
RESPONSE='continuidad/fuentes/AIN-S01-4-CIERRE_RESPUESTA.md'
CLOSE='continuidad/cierres/AIN-S01-4-CIERRE.json'
PLAN='continuidad/planes/AIN-S01-4-CIERRE.json'
LITERAL="## **Siguiente ejecución**\n\n**AIN-S01.4-CIERRE — Auditoría integral de suficiencia de CA07, CA02 y CA05, conciliación de T04-01–T04-09 y formalización del cierre documental de S01.4, preservando la reserva de validación manual para S01.6, con PQA-01 y C01 acumulativos.**"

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
    require(plan['ids_esperados']==['AIN-S01.4-CIERRE'],'identidad autorización incorrecta')
    require(data[RESPONSE]==(LITERAL+'\n').encode('utf-8'),'respuesta literal alterada')
    close=json.loads(data[CLOSE])
    require(close['version']==1 and close['lote']=='AIN-S01-4-CIERRE' and close['texto_respuesta']==LITERAL,'cierre no corresponde')
    def ref(a,b):
        return {'ruta':RESPONSE,'sha256':digest(data[RESPONSE]),'desde':a,'hasta':b}
    require(close['respuesta']==ref(1,3),'referencia de respuesta incorrecta')
    require(close['resultados']==[{'id':'AIN-S01.4-CIERRE','estado':'aprobacion_explicita','evidencia':ref(3,3)}],'autorización incorrecta')
    rat=json.loads(data['continuidad/cierres/AIN-S01-4-PLAN.json'])
    require([x['id'] for x in rat['resultados']]==['S01.4-DP01','S01.4-DP02','S01.4-DP03','S01.4-DP04']
            and all(x['estado']=='aprobacion_explicita' for x in rat['resultados']), 'DP no ratificadas')

def digest(data): return hashlib.sha256(data).hexdigest()

def expected_profile(data):
    return dict(version='AIN-S01-GIT-V3-S01.4-CIERRE',base_commit=BASE,main_commit=MAIN,
                adiciones=sorted(ADDED),modificaciones=sorted(MODIFIED),
                sha256_overlay={p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})})

def validate_profile(profile,data):
    require(profile==expected_profile(data),'perfil/hash distinto')


EXPECTED_CASES={
'T04-01':(['CA07'],['test_all_five_contracts_and_four_divisions']),
'T04-02':(['CA07','CA05'],['test_road_to_quay_contract_and_editor_availability']),
'T04-03':(['CA05'],['test_auxiliary_rules_and_neutral']),
'T04-04':(['CA02'],['test_road_navigation_preserves_asset_revision_and_draft']),
'T04-05':(['CA02','CA05'],['test_nonroad_candidates_cannot_use_road_editor','test_distinct_assets_explicit_confirmation_and_history']),
'T04-06':(['CA02'],['test_distinct_assets_explicit_confirmation_and_history']),
'T04-07':(['CA05'],['test_road_ground_draft_through_all_contracts','test_ground_numeric_draft_confirm_reopen']),
'T04-08':(['CA07'],['test_new_open_and_explicit_division_context','test_distinct_assets_explicit_confirmation_and_history']),
'T04-09':(['CA07'],[])}
TEST_CLASSES={n: ('test_gui.GuiTests' if n=='test_ground_numeric_draft_confirm_reopen' else
                  'test_s01_4_ui.FamilyContextTests' if n in ('test_road_to_quay_contract_and_editor_availability','test_road_navigation_preserves_asset_revision_and_draft')
                  else 'test_s01_4_3_ui.FamilyIntegrationTests') for _,ns in EXPECTED_CASES.values() for n in ns}
CI_MARKERS=('PASS: C01 — 74 lotes, 363 registros, 0 pendientes; DO 115/115',
            'PASS: C01 — 75 lotes, 364 registros, 0 pendientes; DO 115/115',
            'PASS: PQA S01.4.3 entrada','PASS: PQA S01.4.3 salida',
            'PASS: 87 identidades de producto históricas + 6 pruebas','Ran 93 tests',
            'PASS: secuencia CI S01.4.3 integral')
CI_COUNTS=[8,10,7,7,7,7,7,9,93,13,9,9,12,15,9,11,11,11]

# Pinned independently reviewed canonical records (collected from exact source/CI before profile seal).
MATRIX_SHA256='5442cc4cd232e396b110ae6f654ed15097f52933dc9f1fe4d8e367366f3d02a0'
ENTRY_CI_SHA256='222f70dd7c85a1b3730c60d54e07d3449e33fb1f8a85029316d1bdc39b297f2f'

def canonical_sha256(value):
    return digest(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8'))

def validate_matrix(m):
    require(m['base_commit']==BASE and m['criterios']==['CA07','CA02','CA05'],'criterios/base incorrectos')
    rows=m['casos']
    require([r['id'] for r in rows]==list(EXPECTED_CASES),'casos no exactos')
    for r in rows:
        ident=r['id'];ca,tests=EXPECTED_CASES[ident]
        manual=ident=='T04-09'
        require(r['criterios']==ca and r['pruebas']==tests and r['obligacion'].strip() and r['autoridad'].strip(),'trazabilidad incompleta')
        require(r['resultado']==('RESERVADO' if manual else 'PASS') and r['destino']==('S01.6' if manual else 'S01.4'),'cierre prematuro o caso abierto')
    res=m['reserva']
    require((res['id'],res['destino'],res['estado'])==('T04-09','S01.6','PENDIENTE_MANUAL'),'reserva alterada')
    require(all(res[k].strip() for k in ('entorno','senal_local','criterio_fallo','evidencia_requerida')),'reserva sin condiciones')
    require(canonical_sha256(m)==MATRIX_SHA256,'contenido revisado de matriz/reserva alterado')

def validate_ci(e):
    require(e['base_commit']==BASE and e['run_id']==52349559441 and e['conclusion']=='success','CI entrada no exacta')
    jobs=e['jobs']
    require(len(jobs)==2 and {(j['id'],j['os'],j['conclusion']) for j in jobs}=={(161913400744,'ubuntu-latest','success'),(161913400383,'windows-latest','success')},'trabajos CI incorrectos')
    for j in jobs:
        require(j['conteos']==CI_COUNTS and set(j['marcadores'])==set(CI_MARKERS),'regresión CI no exacta')
        require(all(k in v for k,v in j['marcadores'].items()),'marcador CI ausente')
        require(set(j['pruebas'])==set(TEST_CLASSES),'pruebas CI incompletas')
        for n,p in j['pruebas'].items():
            require(f'{n} ({TEST_CLASSES[n]}.{n})' in p['inicio'] and p['resultado'].endswith(' ok'),'prueba CI no acreditada')
    require(canonical_sha256(e)==ENTRY_CI_SHA256,'extractos CI cotejados alterados')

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
        validate_matrix(json.loads(data[DIR+'MATRIZ_T04.json']))
        validate_ci(json.loads(data[DIR+'EVIDENCIA_CI_ENTRADA.json']))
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
    print('PASS: PQA S01.4-CIERRE '+mode+'; cierre documental, producto e históricos protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in POP: raise SystemExit('modo inválido')
    main(sys.argv[1])
