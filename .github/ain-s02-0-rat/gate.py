"""Documentary RAT successor: immutable wait base, exact approval, full C01 and replay."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[2]
BASE="d40b7d8a34d3b85be27ca9e1fb40267f8971be12"
TREE="2e6faf186c2efe241d3dc1ba77973fc1983e29cd"
AUDIT="d219f3bbfeb5580e4eebe5662f63c1147048bdd0"
MAIN="0f024e3dd8a489d589397276338ea9222d0119c5"
D=".github/ain-s02-0-rat/"
DOC="especificacion/ux/AIN-S02_0_RAT_CIERRE.md"
AUTH="continuidad/fuentes/AIN-S02-0-RAT_RESPUESTA.md"
CLOSE="continuidad/cierres/AIN-S02-0-RAT.json"
PLAN="continuidad/planes/AIN-S02-0-RAT.json"
PROFILE=D+"profile.json"
RECORD=D+"REGISTRO_REVISION.json"
AUTH_TEXT="Ratifico CA01–CA08 y S02.1–S02.5. Preserva B01–B05. Ejecuta AIN-S02.0-RAT-CIERRE mediante C01 y PQA-01. No inicies implementación, AIN-S04 ni AIN-04 ni fusiones el PR #9."
IDS=[f"S02-CA{i:02}" for i in range(1,9)]+[f"S02.{i}" for i in range(1,6)]
MODIFIED={".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"}
ADDED={DOC,AUTH,CLOSE,PROFILE,RECORD,D+"gate.py",D+"test_gate.py"}
spec=importlib.util.spec_from_file_location("historic",ROOT/".github/ain-s01-2-f03/gate.py")
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
require,git=old.require,old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def validate_diff(before,after):
    require(set(after)==set(before)|ADDED and not ADDED & set(before),"inventario RAT")
    require({p for p in before if before[p]!=after[p]}==MODIFIED,"ruta protegida alterada")
    require(all(after[p][:2]==("100644","blob") for p in ADDED|MODIFIED),"modo RAT")

def verify_ratification(data):
    require(data[AUTH]==(AUTH_TEXT+"\n").encode(),"literal RAT")
    plan=json.loads(data[PLAN])
    require(plan["lote"]=="AIN-S02-0-RAT" and plan["ids_esperados"]==IDS and
            [d["id"] for d in plan["decisiones"]]==IDS,"población plan RAT")
    ref={"ruta":AUTH,"sha256":sha(data[AUTH]),"desde":1,"hasta":1}
    c=json.loads(data[CLOSE])
    require(c["lote"]=="AIN-S02-0-RAT" and c["texto_respuesta"]==AUTH_TEXT and c["respuesta"]==ref,
            "respuesta RAT")
    require(c["resultados"]==[{"id":i,"estado":"aprobacion_explicita","evidencia":ref} for i in IDS],
            "ratificaciones incompletas o alteradas")

def route(env,head):
    require(tuple(env.get(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA"))==
            ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-0-rat",head),"ruta RAT")

def verify(mode):
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol espera")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre incorrecto")
    require(git(ROOT,"rev-list","--parents","-n","1",BASE).decode().split()==[BASE,AUDIT],"padre espera")
    if os.getenv("GITHUB_ACTIONS")=="true": route(os.environ,head)
    before,after=old.inventory(ROOT,BASE),old.inventory(ROOT,head)
    validate_diff(before,after)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=old.scan(ROOT,BASE,before,tmp) if mode=="entrada" else old.scan(ROOT,head,after,tmp)
        if mode=="salida":
            verify_ratification(data)
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")),"historia")
            require(json.loads(data[PROFILE])==dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})}),"perfil RAT")
            rec=json.loads(data[RECORD])
            require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro incompleto")
            for p,item in rec["cambios"].items():
                require(item["accion"]==("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(),"acción")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[] and rec[axis]["evidencia"].strip(),"revisión abierta")
        old.c01(data,tmp,{"entrada":"90 lotes, 402 registros, 13 pendientes","salida":"90 lotes, 402 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.0-RAT "+mode,flush=True)

def replay():
    # Reproduce previous immutable SHA in a disposable local clone only.
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="rat-",dir=ROOT.parent) as tmp:
        view=Path(tmp)/"v"
        def run(args,cwd=ROOT):
            subprocess.run(args,cwd=cwd,env=env,check=True)
        run(["git","clone","--shared","--no-checkout",str(ROOT),str(view)])
        run(["git","config","core.longpaths","true"],view)
        run(["git","config","core.autocrlf","false"],view)
        run(["git","update-ref","refs/remotes/origin/main",MAIN],view)
        run(["git","checkout","--detach",AUDIT],view)
        env.update(GITHUB_EVENT_NAME="pull_request",GITHUB_REPOSITORY="zeldslayer/AIN",
                   GITHUB_HEAD_REF="ain-s02/s02-0-auditoria",GITHUB_BASE_REF="main",
                   S02_PR_BASE=MAIN,S02_PR_HEAD=AUDIT,GITHUB_SHA=AUDIT,GITHUB_REF="refs/pull/9/head")
        run([sys.executable,"-B",".github/ain-s02-0/gate.py"],view)

def main():
    verify("entrada")
    replay()
    subprocess.run([sys.executable,"-B","-c","import unittest,sys; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('.github/ain-s02-0-rat',pattern='test_gate.py')); sys.exit(0 if r.wasSuccessful() and r.testsRun==6 and not r.skipped else 1)"],cwd=ROOT,check=True)
    verify("salida")
    print("PASS: S02.0-RAT documental; 507 heredados + 6 sucesores; C01 90/402/0; sin implementación",flush=True)

if __name__=="__main__": main()
