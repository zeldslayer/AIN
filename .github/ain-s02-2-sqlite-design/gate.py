"""PQA S02.2 SQLite design: preserve 519 historical controls and seal pending physical design."""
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

BASE = "17daa84889cdb768a111e7e45af62473cf66da30"
TREE = "b475e5b140047d8c5580df115df27c530dd95c0d"
MAIN = previous.MAIN
D = ".github/ain-s02-2-sqlite-design/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-2-SQLITE-PF-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-2-SQLITE-PF-R1.md"
AUTH = "continuidad/fuentes/AIN-S02-2-SQLITE-AUT.md"
APLAN = "continuidad/planes/AIN-S02-2-SQLITE-AUT.json"
ACLOSE = "continuidad/cierres/AIN-S02-2-SQLITE-AUT.json"
DOC = "especificacion/ux/AIN-S02_2_SQLITE_DISENO.md"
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
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-sqlite-design",head), "ruta S02.2 RAT")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "salida":
            p = json.loads(data[PLAN])
            ids = [f"PF{i:02}" for i in range(1,7)]
            require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población frontier")
            require("continuidad/cierres/AIN-S02-2-SQLITE-PF-R1.json" not in data, "ratificación prematura")
            require(json.loads(data[ACLOSE])["texto_respuesta"] == data[AUTH].decode("utf-8").strip(), "autorización literal")
            table_rows = [line.split("|")[1].strip() for line in data[DOC].decode("utf-8").splitlines() if line.startswith("| dict_")]
            require(table_rows == ["dict_revision","dict_source","dict_member","dict_occurrence","dict_revision_source","dict_definition","dict_definition_revision","dict_occurrence_binding","dict_context","dict_claim","dict_claim_evidence","dict_donor_edge"], "población de tablas candidata")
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
        old.c01(data,tmp,{"entrada":"98 lotes, 433 registros, 0 pendientes","salida":"100 lotes, 440 registros, 6 pendientes"}[mode])
    print("PASS: PQA S02.2 SQLite design "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-rat-cierre",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-rat-cierre/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 519 históricos completos; C01 100/440/6; PF01-PF06 pendientes; B01–B05 preservadas; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
