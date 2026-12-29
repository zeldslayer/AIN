"""PQA V2 PLAN RAT: close six VP decisions, preserve 544 controls."""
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

BASE = "943025760c7c7936e0c42359b390e7dad53b220d"
TREE = "d2bad987c6b648667461ad5b215019a1d21e32ef"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v2-plan-rat/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-2-V2-PLAN-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-2-V2-PLAN-R1_RESPUESTA.md"
CLOSE = "continuidad/cierres/AIN-S02-2-V2-PLAN-R1.json"
DOC = "especificacion/ux/AIN-S02_2_V2_PLAN_RAT_CIERRE.md"
INFRA_DOC = "especificacion/ux/WF-INFRA-01-F02-PLAN.md"
INFRA_PLAN = "continuidad/planes/WF-INFRA-01-F02-PLAN-AUT.json"
INFRA_CLOSE = "continuidad/cierres/WF-INFRA-01-F02-PLAN-AUT.json"
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {SOURCE, CLOSE, DOC, PROFILE, RECORD, D+"gate.py", INFRA_DOC, INFRA_PLAN, INFRA_CLOSE}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol RAT")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-plan-rat",head), "ruta V2 PLAN RAT")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        p = json.loads(data[PLAN])
        ids = [f"VP{i:02}" for i in range(1,7)]
        require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población frontier")
        if mode == "entrada":
            require(all(x not in data for x in (CLOSE,SOURCE,INFRA_PLAN,INFRA_CLOSE,INFRA_DOC)), "cierre anterior inesperado")
        else:
            require(sha(data[SOURCE]) == AUTH_HASH, "literal sellado")
            ref = dict(ruta=SOURCE,sha256=AUTH_HASH,desde=1,hasta=3)
            c = json.loads(data[CLOSE])
            require(c["lote"] == p["lote"] and c["respuesta"] == ref, "lote/respuesta")
            require(c["texto_respuesta"] == data[SOURCE].decode("utf-8").strip(), "ratificación literal")
            lines = data[SOURCE].decode("utf-8").splitlines()
            evidence = dict(ruta=SOURCE,sha256=AUTH_HASH,desde=1,hasta=1)
            require(len(lines) == 3 and lines[1] == "" and lines[0].startswith("Ratifico VP01–VP06 y acepto la reserva técnica Node.js.") and "Planifica WF-INFRA-01-F02 sin ejecutarla." in lines[0] and "26.15.1" in lines[2], "ratificación colectiva literal y límites")
            require(c["resultados"] == [dict(id=i,estado="aprobacion_explicita",evidencia=evidence) for i in ids], "disposición ratificada")
            ip, ic = json.loads(data[INFRA_PLAN]), json.loads(data[INFRA_CLOSE])
            require(ip["ids_esperados"] == ["WF-INFRA-01-F02"] and [d["id"] for d in ip["decisiones"]] == ip["ids_esperados"], "población INFRA")
            require(ip["decisiones"][0]["pregunta"] == evidence and ip["decisiones"][0]["referencia"] == INFRA_DOC, "anclaje INFRA")
            require(ic["lote"] == ip["lote"] and ic["respuesta"] == ref and ic["texto_respuesta"] == c["texto_respuesta"], "literal INFRA")
            require(ic["resultados"] == [dict(id="WF-INFRA-01-F02",estado="aprobacion_explicita",evidencia=evidence)], "autorización solo PLAN")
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
        old.c01(data,tmp,{"entrada":"109 lotes, 459 registros, 6 pendientes","salida":"110 lotes, 460 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2 PLAN RAT "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-v2-plan",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-v2-plan/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 544 históricos completos; C01 110/460/0; VP01-VP06 ratificadas; B01–B05 preservadas; sin implementación ni fusión",flush=True)

AUTH_HASH = "71977108790ed00315c706be9ef3c4ce8e95645cd32b18671a9d1bc196c4aae0"

if __name__ == "__main__":
    main()
