"""S02.0 documentary successor; replay S01.7 on its original isolated PR view."""
import csv
import io
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BASE = "0f024e3dd8a489d589397276338ea9222d0119c5"
TREE = "379538f160e473f506a9730237abd519f97e1113"
HIST = "c5344d2e63a6bfb4c056135fc0c2576e8d6fd2cf"
OLD_MAIN = "8384da7553d05330968fdac4b0363359edbb6fca"
D = ".github/ain-s02-0/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
DOC = "especificacion/ux/AIN-S02_0_AUDITORIA.md"
AUTH = "continuidad/fuentes/AIN-S02-0_RESPUESTA.md"
CLOSE = "continuidad/cierres/AIN-S02-0.json"
AUTH_TEXT = "Apruebo AIN-S02.0. Ejecuta la auditoría de requisitos, dependencias y criterios de aceptación desde main, aplica las skills pertinentes de Matt Pocock, C01 y PQA-01. No inicies implementación, AIN-S04 ni AIN-04."
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {D+p for p in ("gate.py","profile.json","REGISTRO_REVISION.json","test_gate.py")} | {
    DOC, AUTH, "continuidad/fuentes/AIN-S02-0_PROPUESTA.md", "continuidad/planes/AIN-S02-0.json", "continuidad/cierres/AIN-S02-0.json"}
spec = importlib.util.spec_from_file_location("historic", ROOT/".github/ain-s01-2-f03/gate.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def validate_diff(before, after):
    require(set(after) == set(before)|ADDED and not ADDED & set(before), "inventario no exacto")
    require({p for p in before if before[p]!=after[p]} == MODIFIED, "ruta protegida alterada")
    require(all(after[p][:2]==("100644","blob") for p in ADDED|MODIFIED), "modo inesperado")

def route(env, head):
    require(tuple(env.get(x) for x in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_HEAD_REF","GITHUB_BASE_REF","S02_PR_BASE","S02_PR_HEAD")) ==
            ("pull_request","zeldslayer/AIN","ain-s02/s02-0-auditoria","main",BASE,head), "ruta PR no autorizada")

def verify_inventory(source, inventory):
    lines=source.decode("utf-8-sig").splitlines()
    rows=list(csv.DictReader(io.StringIO(inventory.decode("utf-8-sig")),delimiter="\t"))
    ids=[int(r["linea_fuente"]) for r in rows]
    expected=[i for i,line in enumerate(lines,1) if line and not line.startswith("#")]
    require(len(lines)==213 and len(rows)==188 and ids==expected,"población PropertiesC")
    require(all(lines[i-1]==r["linea_original"] for i,r in zip(ids,rows)),"literal PropertiesC")

def verify_authorization(data):
    require(data[AUTH].decode()==AUTH_TEXT+"\n", "autorización alterada")
    c=json.loads(data[CLOSE])
    require(c["texto_respuesta"]==AUTH_TEXT and c["respuesta"]["ruta"]==AUTH and
            [(r["id"],r["estado"]) for r in c["resultados"]]==[("AIN-S02.0","aprobacion_explicita")],"cierre C01 no autorizado")

def verify(mode):
    head = git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE, "árbol base")
    require(git(ROOT,"rev-parse",HIST+"^{tree}").decode().strip()==TREE, "árbol histórico")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==BASE, "main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS")=="true": route(os.environ,head)
    before, after = old.inventory(ROOT,BASE), old.inventory(ROOT,head)
    validate_diff(before,after)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=old.scan(ROOT,BASE,before,tmp) if mode=="entrada" else old.scan(ROOT,head,after,tmp)
        verify_inventory(data["fuentes_ux/PropertiesC.txt"],data["especificacion/ux/DICCIONARIO_INVENTARIO.tsv"])
        if mode=="salida":
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")), "historia alterada")
            verify_authorization(data)
            expected=dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE])==expected,"perfil/huellas")
            rec=json.loads(data[RECORD])
            require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro incompleto")
            for p,item in rec["cambios"].items():
                require(item["accion"]==("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(),"acción")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[] and rec[axis]["evidencia"].strip(),"revisión abierta")
            report=data[DOC].decode()
            require(all(report.count(f"| S02-CA{i:02} |")==1 for i in range(1,9)),"CA no exactos")
        old.c01(data,tmp,{"entrada":"88 lotes, 388 registros, 0 pendientes","salida":"89 lotes, 389 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.0 "+mode,flush=True)

def replay():
    # Only a disposable local clone receives historical refs. No remote writes.
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="s02-",dir=ROOT.parent) as tmp:
        view=Path(tmp)/"v"
        def run(args,cwd=ROOT):
            subprocess.run(args,cwd=cwd,env=env,check=True)
        run(["git","clone","--shared","--no-checkout",str(ROOT),str(view)])
        run(["git","config","core.longpaths","true"],view)
        run(["git","config","core.autocrlf","false"],view)
        run(["git","update-ref","refs/remotes/origin/main",OLD_MAIN],view)
        run(["git","checkout","--detach",HIST],view)
        env.update(GITHUB_EVENT_NAME="pull_request",GITHUB_REPOSITORY="zeldslayer/AIN",
                   GITHUB_HEAD_REF="ain-s01/s01-7-cierre",GITHUB_BASE_REF="main",
                   S01_PR_BASE=OLD_MAIN,S01_PR_HEAD=HIST,GITHUB_SHA=HIST,
                   GITHUB_REF="refs/pull/8/head")
        run([sys.executable,"-B",".github/ain-s01-7/run_ci.py"],view)

def main():
    verify("entrada")
    replay()
    subprocess.run([sys.executable,"-B","-c","import unittest,sys; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('.github/ain-s02-0',pattern='test_gate.py')); sys.exit(0 if r.wasSuccessful() and r.testsRun==6 and not r.skipped else 1)"],cwd=ROOT,check=True)
    verify("salida")
    print("PASS: S02.0 documental; regresión S01.7 (501) y controles sucesores; sin implementación",flush=True)

if __name__=="__main__": main()
