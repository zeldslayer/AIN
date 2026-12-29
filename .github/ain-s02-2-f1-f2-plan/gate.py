"""PQA F1/F2 PLAN: documentary candidate, 532 controls preserved."""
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

BASE = "2f567084592768edfe2bd8404b15142e36dd94b8"
TREE = "9f25639186ddddec1ad044551b221a58b3d1dc65"
MAIN = previous.MAIN
PROFILE = ".github/ain-s02-2-f1-f2-plan/profile.json"
RECORD = ".github/ain-s02-2-f1-f2-plan/REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-2-F1-F2-PLAN-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-R1.md"
AUTH_PLAN = "continuidad/planes/AIN-S02-2-F1-F2-PLAN-AUT.json"
AUTH_SOURCE = "continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-AUT.md"
AUTH_CLOSE = "continuidad/cierres/AIN-S02-2-F1-F2-PLAN-AUT.json"
CLOSE = "continuidad/cierres/AIN-S02-2-F1-F2-PLAN-R1.json"
DOC = "especificacion/ux/AIN-S02_2_F1_F2_PLAN.md"
IDS = ["FV01","FV02","FV03","FV04","FV05","FV06"]
AUTH_ID = "AIN-S02.2-F1/F2-PLAN"
AUTH_HASH = "cfb43d8a640e6db6afebc0dec502da4f2acd7e4c99db0c6364757f41bb040efa"
SOURCE_HASH = "900c931dcf905ee608407ba7805d18d13791915a043384821d5321d73fb7d373"
MODIFIED = set([".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"])
ADDED = set([".github/ain-s02-2-f1-f2-plan/REGISTRO_REVISION.json",".github/ain-s02-2-f1-f2-plan/gate.py",".github/ain-s02-2-f1-f2-plan/profile.json","continuidad/cierres/AIN-S02-2-F1-F2-PLAN-AUT.json","continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-AUT.md","continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-R1.md","continuidad/planes/AIN-S02-2-F1-F2-PLAN-AUT.json","continuidad/planes/AIN-S02-2-F1-F2-PLAN-R1.json","especificacion/ux/AIN-S02_2_F1_F2_PLAN.md"])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol DDL-01")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-f1-f2-plan",head), "ruta F1-F2 PLAN")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        require(CLOSE not in data, "ratificación no autorizada")
        if mode == "entrada":
            require(not ADDED & set(data), "artefacto prospectivo ya presente")
        else:
            require(sha(data[SOURCE]) == SOURCE_HASH and sha(data[AUTH_SOURCE]) == AUTH_HASH, "fuentes selladas")
            plan = json.loads(data[PLAN])
            require(plan["ids_esperados"] == IDS and [d["id"] for d in plan["decisiones"]] == IDS, "población FV")
            for i, item in enumerate(plan["decisiones"], 2):
                require(item["referencia"] == DOC and item["pregunta"] == dict(ruta=SOURCE,sha256=SOURCE_HASH,desde=i,hasta=i), "anclaje FV")
            a, c = json.loads(data[AUTH_PLAN]), json.loads(data[AUTH_CLOSE])
            ref = dict(ruta=AUTH_SOURCE,sha256=AUTH_HASH,desde=1,hasta=2)
            require(a["ids_esperados"] == [AUTH_ID] and c["lote"] == a["lote"] and c["respuesta"] == ref, "autorización")
            require(c["texto_respuesta"] == data[AUTH_SOURCE].decode("utf-8").strip() and c["resultados"] == [dict(id=AUTH_ID,estado="aprobacion_explicita",evidencia=ref)], "literal y disposición")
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
        old.c01(data,tmp,{"entrada":"101 lotes, 441 registros, 0 pendientes","salida":"103 lotes, 448 registros, 6 pendientes"}[mode])
    print("PASS: PQA S02.2 F1-F2 PLAN "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-ddl-01",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-ddl-01/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 532 históricos completos; C01 103/448/6; FV01-FV06 pendientes; producto, B01-B05 y restricciones preservados",flush=True)

if __name__ == "__main__":
    main()
