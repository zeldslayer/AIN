"""PQA V2 PLAN: documentary candidate, 544 controls preserved."""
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

BASE = "6bf88bff72e7804cbb9e7514043c0d08bfc74985"
TREE = "f419bdaa70bfc87d415389bdc27aaef0d9d8f4b3"
MAIN = previous.MAIN
PROFILE = ".github/ain-s02-2-v2-plan/profile.json"
RECORD = ".github/ain-s02-2-v2-plan/REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-2-V2-PLAN-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-2-V2-PLAN-R1.md"
AUTH_PLAN = "continuidad/planes/AIN-S02-2-V2-PLAN-AUT.json"
AUTH_SOURCE = "continuidad/fuentes/AIN-S02-2-V2-PLAN-AUT.md"
AUTH_CLOSE = "continuidad/cierres/AIN-S02-2-V2-PLAN-AUT.json"
CLOSE = "continuidad/cierres/AIN-S02-2-V2-PLAN-R1.json"
DOC = "especificacion/ux/AIN-S02_2_V2_PLAN.md"
IDS = ["VP01","VP02","VP03","VP04","VP05","VP06"]
AUTH_ID = "AIN-S02.2-V2-PLAN"
AUTH_HASH = "9a753c40e7c13ba04623b0e84f2560f1b2c966223c2711d6e59b5f8ef39617f4"
SOURCE_HASH = "c37260234643f5bb8b51902841c4ee5f172e52b1facd1bece9ef8233c3e8d58c"
MODIFIED = set([".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"])
ADDED = set([".github/ain-s02-2-v2-plan/REGISTRO_REVISION.json",".github/ain-s02-2-v2-plan/gate.py",".github/ain-s02-2-v2-plan/profile.json","continuidad/cierres/AIN-S02-2-V2-PLAN-AUT.json","continuidad/fuentes/AIN-S02-2-V2-PLAN-AUT.md","continuidad/fuentes/AIN-S02-2-V2-PLAN-R1.md","continuidad/planes/AIN-S02-2-V2-PLAN-AUT.json","continuidad/planes/AIN-S02-2-V2-PLAN-R1.json","especificacion/ux/AIN-S02_2_V2_PLAN.md"])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V1.4")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-plan",head), "ruta V2 PLAN")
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
            require(plan["ids_esperados"] == IDS and [d["id"] for d in plan["decisiones"]] == IDS, "población VP")
            for i, item in enumerate(plan["decisiones"], 2):
                require(item["referencia"] == DOC and item["pregunta"] == dict(ruta=SOURCE,sha256=SOURCE_HASH,desde=i,hasta=i), "anclaje VP")
            a, c = json.loads(data[AUTH_PLAN]), json.loads(data[AUTH_CLOSE])
            ref = dict(ruta=AUTH_SOURCE,sha256=AUTH_HASH,desde=1,hasta=1)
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
        old.c01(data,tmp,{"entrada":"107 lotes, 452 registros, 0 pendientes","salida":"109 lotes, 459 registros, 6 pendientes"}[mode])
    print("PASS: PQA S02.2 V2 PLAN "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-v1-4",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-v1-4/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 544 históricos completos; C01 109/459/6; VP01-VP06 pendientes; producto, B01-B05 y restricciones preservados",flush=True)

if __name__ == "__main__":
    main()
