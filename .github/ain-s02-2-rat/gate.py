"""PQA S02.2 RAT: preserve 519 historical controls and seal pending frontiers."""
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

BASE = "f764032dda45364f941293c0ebc86fe392dcffff"
TREE = "31a4c2c3c23b462ec2e116dedfb556cefcc18d54"
MAIN = previous.MAIN
D = ".github/ain-s02-2-rat/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-2-RAT-PROPUESTA.json"
SOURCE = "continuidad/fuentes/AIN-S02-2-RAT-PROPUESTA.md"
AUTH = "continuidad/fuentes/AIN-S02-2-RAT-AUT.md"
APLAN = "continuidad/planes/AIN-S02-2-RAT-AUT.json"
ACLOSE = "continuidad/cierres/AIN-S02-2-RAT-AUT.json"
DOC = "especificacion/ux/AIN-S02_2_RAT.md"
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
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-rat",head), "ruta S02.2 RAT")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "salida":
            p = json.loads(data[PLAN])
            ids = ["F1","F2","DP06-MIG"]
            require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población frontier")
            require("continuidad/cierres/AIN-S02-2-RAT-PROPUESTA.json" not in data, "ratificación prematura")
            require(json.loads(data[ACLOSE])["texto_respuesta"] == data[AUTH].decode("utf-8").strip(), "autorización literal")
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
        old.c01(data,tmp,{"entrada":"96 lotes, 429 registros, 0 pendientes","salida":"98 lotes, 433 registros, 3 pendientes"}[mode])
    print("PASS: PQA S02.2 RAT "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-entrada-f01",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-entrada-f01/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 519 históricos completos; C01 98/433/3; F1/F2/DP06-MIG pendientes; B01–B05 preservadas; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
