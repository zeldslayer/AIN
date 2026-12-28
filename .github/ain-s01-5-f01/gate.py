"""Successor PQA-01: exact overlay and C01, no product or historic gate changes."""
from pathlib import Path
import importlib.util
import hashlib
import json
import os
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BASE = '782dfc2e041c6441f124bbbb207dedf5fd1e81ce'
MAIN = '8384da7553d05330968fdac4b0363359edbb6fca'
BRANCH = 'ain-s01/s01-5-f01'
DIR = '.github/ain-s01-5-f01/'
PROFILE = DIR+'profile.json'
RECORD = DIR+'REGISTRO_REVISION.json'
ADDED = {DIR+p for p in ('gate.py','replay.py','run_ci.py','test_replay.py','README.md',
                         'TDD.txt','profile.json','REGISTRO_REVISION.json')} | {
    '.github/workflows/ain-s01-5-f01.yml',
    'continuidad/fuentes/AIN-S01-5-1-F01_PROPUESTA.md',
    'continuidad/fuentes/AIN-S01-5-1-F01_RESPUESTA.md',
    'continuidad/planes/AIN-S01-5-1-F01.json',
    'continuidad/cierres/AIN-S01-5-1-F01.json',
}
MODIFIED = {'INICIO_SIGUIENTE_CHAT.md'}
POP = {'entrada':'78 lotes, 370 registros, 4 pendientes',
       'salida':'79 lotes, 371 registros, 4 pendientes'}

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT/path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def digest(data):
    return hashlib.sha256(data).hexdigest()

def verify(mode):
    old = load_module('f03', '.github/ain-s01-2-f03/gate.py')
    prior = load_module('plan', '.github/ain-s01-5-plan/gate.py')
    git, inventory, scan, require = old.git, old.inventory, old.scan, old.require
    head = git(ROOT, 'rev-parse', 'HEAD').decode().strip()
    require(os.getenv('GITHUB_EVENT_NAME')=='push'
            and os.getenv('GITHUB_REPOSITORY')=='zeldslayer/AIN'
            and os.getenv('GITHUB_REF')=='refs/heads/'+BRANCH
            and os.getenv('GITHUB_SHA')==head, 'evento F01 no autorizado')
    require(git(ROOT,'rev-parse','refs/remotes/origin/main').decode().strip()==MAIN,
            'main cambió')
    require(git(ROOT,'rev-list','--parents','-n','1','HEAD').decode().split()==[head,BASE],
            'padre F01 no exacto')
    git(ROOT,'merge-base','--is-ancestor',MAIN,BASE)
    before, current = inventory(ROOT,BASE), inventory(ROOT,head)
    require(set(current)==set(before)|ADDED, 'inventario F01 distinto')
    require({p for p in before if before[p]!=current[p]}==MODIFIED, 'histórico o producto alterado')
    require(all(current[p][:2]==('100644','blob') for p in ADDED|MODIFIED), 'modo F01 distinto')
    with tempfile.TemporaryDirectory() as directory:
        tmp = Path(directory)
        data = scan(ROOT,head,current,tmp)
        previous = scan(ROOT,BASE,before,tmp)
        require(data['INICIO_SIGUIENTE_CHAT.md'].endswith(previous['INICIO_SIGUIENTE_CHAT.md']),
                'continuidad histórica alterada')
        expected = {'version':'AIN-S01-GIT-V3-S01.5-PLAN-F01','base_commit':BASE,
                    'main_commit':MAIN,'adiciones':sorted(ADDED),'modificaciones':sorted(MODIFIED),
                    'sha256_overlay':{p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})}}
        require(json.loads(data[PROFILE])==expected, 'perfil F01 distinto')
        record=json.loads(data[RECORD])
        require(record['base_commit']==BASE and set(record['cambios'])==ADDED|MODIFIED,
                'registro F01 incompleto')
        for p,item in record['cambios'].items():
            require(item['accion']==('modificado' if p in MODIFIED else 'nuevo')
                    and item['justificacion'].strip(), 'justificación F01 ausente')
        for axis in ('revision_estandares','revision_especificacion'):
            require(record[axis]['estado']=='PASS' and record[axis]['evidencia'].strip()
                    and not record[axis]['hallazgos_materiales_abiertos'], 'revisión F01 abierta')
        lot='AIN-S01-5-1-F01'
        prefix='continuidad/fuentes/'+lot
        require(digest(data[prefix+'_PROPUESTA.md'])=='0ca08ca3b06b0f2c7d5dcaa0180648e44345f3262f6e572fb6431aa08a208a5c'
                and digest(data[prefix+'_RESPUESTA.md'])=='94f97161c0ada128b573a47f31050491dd13f775dcdd16662c35dfb4798de1d8',
                'fuentes F01 distintas')
        plan=json.loads(data['continuidad/planes/'+lot+'.json'])
        close=json.loads(data['continuidad/cierres/'+lot+'.json'])
        require(plan['ids_esperados']==['AIN-S01.5.1-F01']
                and [(r['id'],r['estado']) for r in close['resultados']]==[('AIN-S01.5.1-F01','aprobacion_explicita')],
                'autorización F01 distinta')
        prior.validate_pending(data)
        prior.validate_authorization(data)
        prior.validate_entry(json.loads(data[prior.DIR+'EVIDENCIA_CI_ENTRADA.json']))
        import io
        from contextlib import redirect_stdout
        capture=io.StringIO()
        with redirect_stdout(capture):
            old.c01(previous if mode=='entrada' else data,tmp,POP[mode])
        print(capture.getvalue(),end='',flush=True)
        require('PASS: C01 — '+POP[mode]+'; DO 115/115 (85 explícitos, 30 contextuales)'
                in capture.getvalue().splitlines(), 'población F01 distinta')
    print('PASS: PQA S01.5.1-F01 '+mode+'; producto, DP y fuentes preservados',flush=True)
