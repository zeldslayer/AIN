"""PQA S01.6: exact documentary overlay, pending manual is not acceptance."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile

BASE='c1a053e28460d76258399a7b2ad83ac80bc8ccc1'
TREE='48164b78ef9e4476d5e1ac91c6b016fef8fe4a7f'
MAIN='8384da7553d05330968fdac4b0363359edbb6fca'
BRANCH='ain-s01/s01-6'
DIR='.github/ain-s01-6/'
ADDED={DIR+p for p in ('gate.py','run_ci.py','test_gate.py','README.md','VALIDACION_WINDOWS.md','manual_windows.py','MATRIZ_CA.json','EVIDENCIA_CI_ENTRADA.json','REGISTRO_REVISION.json','profile.json','REGRESION_LOCAL.txt')} | {
    '.github/workflows/ain-s01-6.yml','especificacion/ux/AIN-S01_6_AUDITORIA.md',
    'continuidad/fuentes/AIN-S01-6_PROPUESTA.md','continuidad/fuentes/AIN-S01-6_RESPUESTA.md',
    'continuidad/planes/AIN-S01-6.json','continuidad/cierres/AIN-S01-6.json',
    'continuidad/fuentes/AIN-S01-6-MANUAL_PROPUESTA.md','continuidad/planes/AIN-S01-6-MANUAL.json'}
MODIFIED={'INICIO_SIGUIENTE_CHAT.md'}
PENDING=['T04-09']+[f'VM-S01.0{i}' for i in range(1,9)]
POP={'entrada':'83 lotes, 375 registros, 0 pendientes','salida':'85 lotes, 385 registros, 9 pendientes'}

def require(ok,message):
    if not ok: raise ValueError(message)

def digest(b): return hashlib.sha256(b).hexdigest()

def validate_diff(before,after):
    require(set(after)==set(before)|ADDED,'inventario no exacto')
    require({p for p in before if before[p]!=after[p]}==MODIFIED,'blob protegido alterado')
    require(all(after[p][:2]==('100644','blob') for p in ADDED|MODIFIED),'modo inesperado')

def validate_matrix(matrix):
    require(matrix['base_commit']==BASE and matrix['overall']=='PENDIENTE_MANUAL','base/estado global')
    require([r['id'] for r in matrix['rows']]==[f'CA{i:02}' for i in range(1,11)],'población CA')
    require(all(r['pruebas'] and r['limite'] and r['estado']==('PENDIENTE_MANUAL' if r['id']=='CA07' else 'PASS_AUTOMATIZADO') for r in matrix['rows']),'dictamen falso/incompleto')
    require(matrix['manual_pending']==PENDING,'manual no preservado')

def validate_evidence(evidence,matrix):
    require((evidence['run_id'],evidence['head_sha'],evidence['conclusion'])==(52387263226,BASE,'success'),'CI incorrecta')
    require({(j['id'],j['os'],j['conclusion']) for j in evidence['jobs']}=={(162042558544,'ubuntu-latest','success'),(162042558939,'windows-latest','success')} and len(evidence['jobs'])==2,'jobs distintos')
    for j in evidence['jobs']:
        for n in {n for r in matrix['rows'] for n in r['pruebas']}:
            e=j['entries'][n]
            require(n+' (' in e[0] and (e[-1].endswith('... ok') or e[-1].endswith('Z ok')),'prueba ausente o no PASS')
        for m in ('Ran 108 tests','PASS: 108 identidades históricas intactas','PASS: PQA S01.5-CIERRE-R2 entrada','PASS: PQA S01.5-CIERRE-R2 salida','PASS: S01.5-CIERRE-R2; 108 producto + 243 históricos + 14 controles R2 = 365','PASS: C01 — 83 lotes, 375 registros, 0 pendientes'):
            require(any(m in line for line in j['markers']),'falta marcador '+m)

def validate_manual(plan, data):
    require(plan['ids_esperados']==PENDING and [x['id'] for x in plan['decisiones']]==PENDING,'plan manual alterado')
    require('continuidad/cierres/AIN-S01-6-MANUAL.json' not in data,'respuesta manual fabricada')
    require(data['continuidad/fuentes/AIN-S01-6-MANUAL_PROPUESTA.md']==data[DIR+'VALIDACION_WINDOWS.md'],'plan y guía divergentes')

def expected_profile(data):
    return dict(version='AIN-S01-GIT-V3-S01.6-ESPERA',base_commit=BASE,base_tree=TREE,main_commit=MAIN,
        adiciones=sorted(ADDED),modificaciones=sorted(MODIFIED),
        sha256_overlay={p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{DIR+'profile.json'})})

def main(mode):
    root=Path(__file__).resolve().parents[2]
    spec=importlib.util.spec_from_file_location('historic_f03',root/'.github/ain-s01-2-f03/gate.py')
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    git,inventory,scan=old.git,old.inventory,old.scan
    head=git(root,'rev-parse','HEAD').decode().strip()
    require(os.getenv('GITHUB_EVENT_NAME')=='push' and os.getenv('GITHUB_REF')=='refs/heads/'+BRANCH and os.getenv('GITHUB_REPOSITORY')=='zeldslayer/AIN' and os.getenv('GITHUB_SHA')==head,'evento fuera de alcance')
    require(git(root,'rev-parse','refs/remotes/origin/main').decode().strip()==MAIN,'main cambió')
    require(git(root,'rev-list','--parents','-n','1','HEAD').decode().strip().split()==[head,BASE],'padre incorrecto')
    require(git(root,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'árbol base distinto')
    before,after=inventory(root,BASE),inventory(root,head)
    validate_diff(before,after)
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td); data=scan(root,head,after,tmp)
        matrix=json.loads(data[DIR+'MATRIZ_CA.json']);validate_matrix(matrix)
        validate_evidence(json.loads(data[DIR+'EVIDENCIA_CI_ENTRADA.json']),matrix)
        validate_manual(json.loads(data['continuidad/planes/AIN-S01-6-MANUAL.json']),data)
        require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(git(root,'show',BASE+':INICIO_SIGUIENTE_CHAT.md')),'historia alterada')
        require(json.loads(data[DIR+'profile.json'])==expected_profile(data),'perfil/huellas distintas')
        rec=json.loads(data[DIR+'REGISTRO_REVISION.json'])
        require(rec['base_commit']==BASE and set(rec['cambios'])==ADDED|MODIFIED,'registro incompleto')
        for axis in ('revision_estandares','revision_especificacion'):
            require(rec[axis]['estado']=='PASS' and rec[axis]['evidencia'] and rec[axis]['hallazgos_materiales_abiertos']==[],'revisión abierta')
        old.c01(scan(root,BASE,before,tmp) if mode=='entrada' else data,tmp,POP[mode])
    print('PASS: PQA S01.6 '+mode+'; checkpoint de espera, no aceptación manual',flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in POP: raise SystemExit('modo inválido')
    main(sys.argv[1])
