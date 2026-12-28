"""Successor gate S01.5-CIERRE-R2: documentary sufficiency."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BASE='9d8cfd4d3a9a53130ab62dd1061dd1289df45013'
TREE='0663629300174c88342253301ac7aefb3bcb988f'
DIR='.github/ain-s01-5-cierre-r2/'
BRANCH='ain-s01/s01-5-cierre-r2'
REPO='zeldslayer/AIN'
ADDED={DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','profile.json','REGISTRO_REVISION.json','ALCANCE.md','MATRIZ_T05.json','EVIDENCIA_CI_ENTRADA.json','REGRESION_LOCAL.txt')} | {
    '.github/workflows/ain-s01-5-cierre-r2.yml','especificacion/ux/AIN-S01_5_CIERRE_R2.md',
    'continuidad/fuentes/AIN-S01-5-CIERRE-R2_PROPUESTA.md','continuidad/fuentes/AIN-S01-5-CIERRE-R2_RESPUESTA.md',
    'continuidad/planes/AIN-S01-5-CIERRE-R2.json','continuidad/cierres/AIN-S01-5-CIERRE-R2.json'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md'}
POP={'entrada':'82 lotes, 374 registros, 0 pendientes','salida':'83 lotes, 375 registros, 0 pendientes'}
RESPONSE='continuidad/fuentes/AIN-S01-5-CIERRE-R2_RESPUESTA.md'
CLOSE='continuidad/cierres/AIN-S01-5-CIERRE-R2.json'
PLAN='continuidad/planes/AIN-S01-5-CIERRE-R2.json'
LITERAL='## **Siguiente etapa**\n\n**AIN-S01.5-CIERRE-R2**'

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

PROPOSAL='continuidad/fuentes/AIN-S01-5-CIERRE-R2_PROPUESTA.md'

def validate_authorization(data):
    require(digest(data[PROPOSAL])=='36d73ce0a7c9eda9628ae97022744b1369652838ea122778b5cbc507465a91a4','propuesta original alterada')
    require(digest(data[PLAN])=='08d9a1f16c9394365bdb24bbb197e471f692d3808de163bb599e7a109bed51bf','plan original alterado')
    plan=json.loads(data[PLAN])
    require(plan['ids_esperados']==['AIN-S01.5-CIERRE-R2'],'identidad autorización incorrecta')
    require(data[RESPONSE]==(LITERAL+'\n').encode('utf-8'),'respuesta literal alterada')
    close=json.loads(data[CLOSE])
    require(close['version']==1 and close['lote']=='AIN-S01-5-CIERRE-R2' and close['texto_respuesta']==LITERAL,'cierre no corresponde')
    def ref(a,b):
        return {'ruta':RESPONSE,'sha256':digest(data[RESPONSE]),'desde':a,'hasta':b}
    require(close['respuesta']==ref(1,3),'referencia de respuesta incorrecta')
    require(close['resultados']==[{'id':'AIN-S01.5-CIERRE-R2','estado':'aprobacion_explicita','evidencia':ref(3,3)}],'autorización incorrecta')

MATRIX_HASH='835e981979e559a8fb14999bb9b04db13018abe8e00fc67b52841a9e717bafdf'
CI_HASH='be66cacde8407f1db155cbfd7cd1515af6e9760f13005af60fc536baa08e3a3b'

def validate_matrix(matrix):
    require(matrix['base_commit']==BASE and matrix['criterios']==['CA06','CA09'], 'base/criterios')
    require([r['id'] for r in matrix['casos']]==['T05-%02d'%i for i in range(1,11)], 'población T05')
    require(all(r['resultado']=='PASS' and r['pruebas'] and r['servicios'] for r in matrix['casos']), 'caso incompleto')
    require(matrix['reserva']['id']=='T04-09' and matrix['reserva']['estado']=='PENDIENTE_MANUAL' and matrix['reserva']['destino']=='S01.6','reserva alterada')
    require(canonical(matrix)==MATRIX_HASH,'matriz revisada alterada')

def canonical(value):
    return digest(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8'))

def validate_ci(evidence,matrix):
    require(evidence['base_commit']==BASE and evidence['run_id']==52381768433 and evidence['conclusion']=='success','CI base incorrecta')
    jobs=evidence['jobs']
    require(len(jobs)==2 and {(j['id'],j['os'],j['conclusion']) for j in jobs}=={(162023858391,'windows-latest','success'),(162023859238,'ubuntu-latest','success')},'jobs distintos')
    tests={n for row in matrix['casos'] for n in row['pruebas']} | {'test_fixture_commits_rolls_back_and_closes'}
    markers=('PASS: PQA S01.5.3-F01 entrada','PASS: PQA S01.5.3-F01 salida','Ran 108 tests','PASS: 107 identidades históricas + 1 F01','PASS: S01.5.3-F01; 108 producto + 217 históricos + 13 S01.5.3 + 13 F01 = 351','PASS: C01 — 82 lotes, 374 registros, 0 pendientes')
    for j in jobs:
        require(tests<=set(j['entries']), 'prueba ausente')
        require(all(len(j['entries'][n])==1 and j['entries'][n][0].endswith('... ok') and n+' (' in j['entries'][n][0] for n in tests),'resultado no PASS')
        require(all(any(m in l for l in j['markers']) for m in markers),'marcador ausente')
    require(canonical(evidence)==CI_HASH,'extractos revisados alterados')

def digest(data): return hashlib.sha256(data).hexdigest()

def expected_profile(data):
    return dict(version='AIN-S01-GIT-V3-S01.5-CIERRE-R2',base_commit=BASE,main_commit=MAIN,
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
        validate_authorization(data)
        matrix=json.loads(data[DIR+'MATRIZ_T05.json'])
        validate_matrix(matrix)
        validate_ci(json.loads(data[DIR+'EVIDENCIA_CI_ENTRADA.json']),matrix)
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
    print('PASS: PQA S01.5-CIERRE-R2 '+mode+'; alcance exacto e históricos protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in POP: raise SystemExit('modo inválido')
    main(sys.argv[1])
