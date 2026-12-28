"""Successor gate S01.5.3-F01: isolated fixture lifecycle."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BASE='8169033308d5aa56aa3d0b147d24e730bb29915e'
TREE='d5fc030150d12a32420d5253228b56969d7c1600'
DIR='.github/ain-s01-5-3-f01/'
BRANCH='ain-s01/s01-5-3-f01'
REPO='zeldslayer/AIN'
ADDED={DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','profile.json','REGISTRO_REVISION.json','ALCANCE.md','TDD.txt','REGRESION_LOCAL.txt','EVIDENCIA_WINDOWS_ROJA.txt')} | {
    '.github/workflows/ain-s01-5-3-f01.yml','especificacion/ux/AIN-S01_5_3_F01.md',
    'continuidad/fuentes/AIN-S01-5-3-F01_PROPUESTA.md','continuidad/fuentes/AIN-S01-5-3-F01_RESPUESTA.md',
    'continuidad/planes/AIN-S01-5-3-F01.json','continuidad/cierres/AIN-S01-5-3-F01.json',
    'codigo/tests/test_s01_5_3_f01.py'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md','codigo/tests/test_s01_5_3.py'}
POP={'entrada':'81 lotes, 373 registros, 0 pendientes','salida':'82 lotes, 374 registros, 0 pendientes'}
RESPONSE='continuidad/fuentes/AIN-S01-5-3-F01_RESPUESTA.md'
CLOSE='continuidad/cierres/AIN-S01-5-3-F01.json'
PLAN='continuidad/planes/AIN-S01-5-3-F01.json'
LITERAL='Apruebo AIN-S01.5.3-F01, F01.1–F01.7. Ejecuta mediante Diagnosing Bugs, TDD, Code Review, C01, PQA-01 y regresión integral. Preserva las 107 pruebas y el código funcional. No integres en main ni inicies S01.6 o AIN-04.'
RAT='continuidad/cierres/AIN-S01-5-PLAN.json'
RAT_HASH='dfb2fa3f8d00270c17b0ad96ff7adaaa3fed196563a1b3122c32b78885669631'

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
    require(digest(data[RAT])==RAT_HASH,'ratificación previa alterada')
    require(digest(data['continuidad/fuentes/AIN-S01-5-3-F01_PROPUESTA.md'])=='6eb79bafee20a4e1e113b776b698a20c63d4eb7e4bafdb5c366eb8b12b8afae2','propuesta histórica alterada')
    require(digest(data['continuidad/cierres/AIN-S01-5-3.json'])=='ac62429ab226589ad669ed639efa64582e35e4edfa0786a78a727cf68384b93b','cierre histórico alterado')
    plan=json.loads(data[PLAN])
    require(plan['ids_esperados']==['AIN-S01.5.3-F01'],'identidad autorización incorrecta')
    require(data[RESPONSE]==(LITERAL+'\n').encode('utf-8'),'respuesta literal alterada')
    close=json.loads(data[CLOSE])
    require(close['version']==1 and close['lote']=='AIN-S01-5-3-F01' and close['texto_respuesta']==LITERAL,'cierre no corresponde')
    def ref(a,b):
        return {'ruta':RESPONSE,'sha256':digest(data[RESPONSE]),'desde':a,'hasta':b}
    require(close['respuesta']==ref(1,1),'referencia de respuesta incorrecta')
    require(close['resultados']==[{'id':'AIN-S01.5.3-F01','estado':'aprobacion_explicita','evidencia':ref(1,1)}],'autorización incorrecta')

def validate_supersession(previous, current):
    pairs = (
        (b"from dataclasses import replace", b"from contextlib import closing, contextmanager\nfrom dataclasses import replace"),
        (b"class IntegratedQueryTests", b"@contextmanager\ndef _fixture_transaction(path):\n    with closing(sqlite3.connect(path)) as db, db:\n        yield db\n\n\nclass IntegratedQueryTests"),
        (b"with sqlite3.connect(self.path) as db:", b"with _fixture_transaction(self.path) as db:"),
    )
    for before, after in pairs:
        require(previous.count(before)==1, 'fixture original no exacto')
        previous=previous.replace(before,after,1)
    require(current==previous, 'cambio fuera del ciclo de vida autorizado')

def digest(data): return hashlib.sha256(data).hexdigest()

def expected_profile(data):
    return dict(version='AIN-S01-GIT-V3-S01.5.3-F01',base_commit=BASE,main_commit=MAIN,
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
        validate_supersession(git(root,'show',BASE+':codigo/tests/test_s01_5_3.py'),data['codigo/tests/test_s01_5_3.py'])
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
    print('PASS: PQA S01.5.3-F01 '+mode+'; alcance exacto e históricos protegidos',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in POP: raise SystemExit('modo inválido')
    main(sys.argv[1])
