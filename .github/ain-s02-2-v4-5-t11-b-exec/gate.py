"""PQA PROCEDENCIA R2: replay 676 historical controls, no real reconciliation."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github/ain-s02-0-rat-f01"))
import gate as previous
sys.path.insert(0, str(ROOT / ".github/ain-s02-2-entrada-f01"))
from independent_replay import checkpoint

BASE='c630e1992f3cf2aebd7d93d0888117a63b7ee437'
TREE='53f2109eace3e364e257f702b62f59932b0e591f'
MAIN=previous.MAIN
D='.github/ain-s02-2-v4-5-t11-b-exec/'
PROFILE=D+"profile.json"
RECORD=D+"REGISTRO_REVISION.json"
BRANCH='ain-s02/s02-2-v4-5-t11-b-exec'
ADDED=set(['.github/ain-s02-2-v4-5-t11-b-exec/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-5-t11-b-exec/TDD.txt', '.github/ain-s02-2-v4-5-t11-b-exec/gate.py', '.github/ain-s02-2-v4-5-t11-b-exec/profile.json', 'continuidad/cierres/AIN-S02-2-V4-5-T11-B-EXEC.json', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-EXEC-PROPUESTA.md', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-EXEC-RESPUESTA.md', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-EXEC.json', 'especificacion/ux/AIN-S02_2_V4_5_T11_B_EXEC.md', 'herramientas_auditoria/t11b/AIN_T11B_AUDIT.py', 'herramientas_auditoria/t11b/AIN_T11B_EXEC.ps1', 'herramientas_auditoria/t11b/AIN_T11B_INSTRUCCIONES.md', 'herramientas_auditoria/t11b/AIN_T11B_PROVENANCE.json', 'herramientas_auditoria/t11b/test_audit.py'])
MODIFIED=set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ANSWER={'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-EXEC-RESPUESTA.md', 'sha256': '93e05ec428979630cbb6ec058e0a63e506a9df6492bb713a564500cef57c9f59', 'desde': 1, 'hasta': 1}
RESULT={'id': 'AIN-S02.2-V4.5-T11-B-EXEC', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-EXEC-RESPUESTA.md', 'sha256': '93e05ec428979630cbb6ec058e0a63e506a9df6492bb713a564500cef57c9f59', 'desde': 1, 'hasta': 1}, 'alcance': 'Preparar y validar herramientas auxiliares; cotejo real solo por propietario en Windows privado; importaciones temporales y lectura diagnóstica aprobadas; no ejecución real en CI.'}
EXPECTED_ANSWER='Autorizo AIN-S02.2-V4.5-T11-B-EXEC, EXEC.1–EXEC.7, conforme a K05–K07, PRV01–PRV06 y CB01–CB07. Prepara y valida los scripts de auditoría para ejecución aislada en mi PC Windows. Autorizo únicamente las importaciones en una base SQLite temporal nueva y la lectura diagnóstica de dicha base. Aplica C01 y PQA-01 bilateral. Preserva los 676 controles, B01–B05 y la reserva de rendimiento. No migres ni modifiques la base real, no publiques datos reales, no inicies T12, S02.3, AIN-S04 ni AIN-04 ni fusiones el PR #9.'
LOT='AIN-S02-2-V4-5-T11-B-EXEC'
DOC='especificacion/ux/AIN-S02_2_V4_5_T11_B_EXEC.md'
old=previous.old
require,git=old.require,old.git
def sha(b): return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta R2")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "entrada":
            require(not any(p in data for p in ADDED), "candidato prematuro")
        else:
            require(sha(data[ANSWER["ruta"]]) == ANSWER["sha256"] and data[ANSWER["ruta"]].decode().rstrip("\n") == EXPECTED_ANSWER,"respuesta literal")
            c=json.loads(data[f"continuidad/cierres/{LOT}.json"])
            require(c["respuesta"]==ANSWER and c["texto_respuesta"]==EXPECTED_ANSWER and c["resultados"]==[RESULT],"mandato")
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")),"historia")
            expected=dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE])==expected,"perfil")
            rec=json.loads(data[RECORD])
            require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[],"revision")
        old.c01(data,tmp,{"entrada":"187 lotes, 600 registros, 0 pendientes","salida":"188 lotes, 601 registros, 0 pendientes"}[mode])
    print("PASS: PQA T11-B EXEC "+mode,flush=True)

def main():
    verify("entrada")
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",GITHUB_REF="refs/heads/ain-s02/s02-2-v4-5-t11-b-procedencia-r2",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historic:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-v4-5-t11-b-procedencia-r2/gate.py"],cwd=historic,env=env,check=True)
    test_env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONPATH=str(ROOT/"codigo"))
    subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","herramientas_auditoria/t11b/","-v"],cwd=ROOT,env=test_env,check=True)
    verify("salida")
    print("PASS: 676 históricos + 5 auxiliares sintéticos; C01 188/601/0; T11-B real no ejecutado; B01–B05 y rendimiento abiertos",flush=True)
if __name__=="__main__": main()
