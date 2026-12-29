"""PQA S02.1: preserve 518 historical controls and seal pending design."""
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

BASE = "6c3220a8f8a429cd2bfb7c76a20b184e4c42b27f"
TREE = "0acd9bf8b8c59bf36ac47cb6957088a973484c6e"
MAIN = previous.MAIN
D = ".github/ain-s02-1/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-1-DP-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-1-DP-R1_PROPUESTA.md"
AUTH = "continuidad/fuentes/AIN-S02-1_AUTORIZACION.md"
APLAN = "continuidad/planes/AIN-S02-1-AUT.json"
ACLOSE = "continuidad/cierres/AIN-S02-1-AUT.json"
DOC = "especificacion/ux/AIN-S02_1_DISENO.md"
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {PLAN, SOURCE, AUTH, APLAN, ACLOSE, DOC, PROFILE, RECORD, D+"gate.py"}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol F01")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-1-diseno",head), "ruta S02.1")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "salida":
            p = json.loads(data[PLAN])
            ids = [f"DP{i:02}" for i in range(1,7)]
            require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población DP")
            require("continuidad/cierres/AIN-S02-1-DP-R1.json" not in data, "ratificación prematura")
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")), "historia")
            expected = dict(base_commit=BASE, base_tree=TREE, added=sorted(ADDED), modified=sorted(MODIFIED),
                            hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE]) == expected, "perfil")
            rec = json.loads(data[RECORD])
            require(rec["base_commit"] == BASE and rec["base_tree"] == TREE and set(rec["cambios"]) == ADDED|MODIFIED, "registro")
            for p,item in rec["cambios"].items():
                require(item["accion"] == ("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(), "registro ruta")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"] == "PASS" and rec[axis]["hallazgos_materiales_abiertos"] == [] and rec[axis]["evidencia"].strip(), "revisión abierta")
        old.c01(data,tmp,{"entrada":"91 lotes, 409 registros, 0 pendientes","salida":"93 lotes, 416 registros, 6 pendientes"}[mode])
    print("PASS: PQA S02.1 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-0-rat",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-0-rat-f01/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 518 históricos completos; 6 DP pendientes; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
