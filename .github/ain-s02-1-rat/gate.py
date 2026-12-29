"""PQA S02.1-RAT: close only the six pre-sealed decisions; replay all 518 controls."""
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
from replay import checkpoint

BASE = "c954c971f35e53b1bb768951459dda12196b1af1"
TREE = "44cbf677144ff37f8b0265a76216764288cf35c5"
MAIN = previous.MAIN
D = ".github/ain-s02-1-rat/"
PROFILE = D+"profile.json"
RECORD = D+"REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-1-DP-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-1-DP-R1_RESPUESTA.md"
CLOSE = "continuidad/cierres/AIN-S02-1-DP-R1.json"
DOC = "especificacion/ux/AIN-S02_1_RAT_CIERRE.md"
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {SOURCE,CLOSE,DOC,PROFILE,RECORD,D+"gate.py"}
IDS = [f"DP{i:02}" for i in range(1,7)]
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol diseño")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre")
    if os.getenv("GITHUB_ACTIONS")=="true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA"))==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-1-rat",head),"ruta RAT")
    before,after=old.inventory(ROOT,BASE),old.inventory(ROOT,head)
    require(set(after)==set(before)|ADDED and not ADDED&set(before),"inventario")
    require({p for p in before if before[p]!=after[p]}==MODIFIED,"archivo protegido")
    require(all(after[p][:2]==("100644","blob") for p in ADDED|MODIFIED),"modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=old.scan(ROOT,BASE if mode=="entrada" else head,before if mode=="entrada" else after,tmp)
        plan=json.loads(data[PLAN])
        require(plan["ids_esperados"]==IDS and [d["id"] for d in plan["decisiones"]]==IDS,"población DP")
        if mode=="entrada":
            require(CLOSE not in data,"cierre anterior inesperado")
        else:
            require(sha(data[SOURCE])==AUTH_HASH,"literal de ratificación")
            ref=dict(ruta=SOURCE,sha256=AUTH_HASH,desde=1,hasta=3)
            c=json.loads(data[CLOSE])
            require(c["lote"]==plan["lote"] and c["respuesta"]==ref and c["texto_respuesta"]==data[SOURCE].decode().rstrip("\n"),"cierre literal")
            require(c["resultados"]==[dict(id=i,estado="aprobacion_explicita",evidencia=dict(ref,hasta=1)) for i in IDS],"disposición DP")
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")),"historia")
            expected=dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),
                          hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE])==expected,"perfil")
            rec=json.loads(data[RECORD])
            require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro")
            for p,item in rec["cambios"].items():
                require(item["accion"]==("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(),"registro ruta")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[] and rec[axis]["evidencia"].strip(),"revisión abierta")
        old.c01(data,tmp,{"entrada":"93 lotes, 416 registros, 6 pendientes","salida":"93 lotes, 416 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.1-RAT "+mode,flush=True)

def main():
    verify("entrada")
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
             GITHUB_REF="refs/heads/ain-s02/s02-1-diseno",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-1/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 518 históricos; DP01-DP06 ratificados; C01 93/416/0; sin implementación ni fusión",flush=True)

AUTH_HASH = "a1c664072ee5a6ef0e220b3197c66cd7fa57f5c59fc98850a365a7c7e3c25693"
if __name__=="__main__":
    main()
