"""PQA S02.2 V2 CIERRE F02 PLAN: replay 563 historical controls."""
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

BASE = '53b6b8b2ce6aedf8660b5d456f6c26627cd1f85c'
TREE = '48b086a3cc3139952a6b0fc80fc210ab22e5591b'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v2-cierre-f02-plan/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-CIERRE-F01-CIERRE-AUT': ('539b6856d1b70b30c3c6cf96de3a0d637123f924e8ba283c1833a756a7f25172', 'AIN-S02.2-V2-CIERRE-F01-CIERRE', 3), 'AIN-S02-2-V2-CIERRE-R2-AUT': ('5bf427aae6882ff05030e24c72062af2c957f318dfe20245bac3d20ef2d0747f', 'AIN-S02.2-V2-CIERRE-R2', 1), 'AIN-S02-2-V2-CIERRE-F02-PLAN-AUT': ('f7b2babd99c7cc8c98cc97f48e4519b8f25bfcb00a69b564d93abf526859457b', 'AIN-S02.2-V2-CIERRE-F02-PLAN/RAT', 1)}
LOT = 'AIN-S02-2-V2-CIERRE-F02-PLAN-R1'
SOURCE_HASH = '0d7553a5de41697672b70cf892703fca8b49a08830a41e3c12786fc51b5baa2a'
IDS = ['F02-DP01', 'F02-DP02', 'F02-DP03', 'F02-DP04']
DOC = 'especificacion/ux/AIN-S02_2_V2_CIERRE_F02_PLAN.md'
BRANCH = 'ain-s02/s02-2-v2-cierre-f02-plan'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v2-cierre-f02-plan/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-cierre-f02-plan/gate.py', '.github/ain-s02-2-v2-cierre-f02-plan/profile.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-F01-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-F02-PLAN-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-R2-AUT.json', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F01-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-PLAN-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-PLAN-R1.md', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-R2-AUT.md', 'continuidad/planes/AIN-S02-2-V2-CIERRE-F01-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V2-CIERRE-F02-PLAN-AUT.json', 'continuidad/planes/AIN-S02-2-V2-CIERRE-F02-PLAN-R1.json', 'continuidad/planes/AIN-S02-2-V2-CIERRE-R2-AUT.json', 'especificacion/ux/AIN-S02_2_V2_CIERRE_F02_PLAN.md'])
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
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta F02 PLAN")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        require(f"continuidad/cierres/{LOT}.json" not in data, "ratificación prematura")
        if mode == "salida":
            for lot, (digest, ident, end) in LOTS.items():
                source = f"continuidad/fuentes/{lot}.md"
                require(sha(data[source]) == digest, "literal sellado")
                ref = dict(ruta=source, sha256=digest, desde=1, hasta=end)
                p = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[f"continuidad/cierres/{lot}.json"])
                require(p["ids_esperados"] == [ident] and [d["id"] for d in p["decisiones"]] == [ident], "población AUT")
                require(c["lote"] == p["lote"] == lot and c["respuesta"] == ref, "lote/respuesta")
                require(c["texto_respuesta"] == data[source].decode("utf-8").rstrip("\n"), "literal")
                require(c["resultados"] == [dict(id=ident, estado="aprobacion_explicita", evidencia=ref)], "disposición")
            source = f"continuidad/fuentes/{LOT}.md"
            require(sha(data[source]) == SOURCE_HASH, "fuente preguntas")
            p = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(p["lote"] == LOT and p["ids_esperados"] == IDS and [d["id"] for d in p["decisiones"]] == IDS, "población DP")
            for i, item in enumerate(p["decisiones"], 2):
                require(item["referencia"] == DOC and item["pregunta"] == dict(ruta=source,sha256=SOURCE_HASH,desde=i,hasta=i), "anclaje DP")
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")), "historia")
            expected = dict(base_commit=BASE, base_tree=TREE, added=sorted(ADDED), modified=sorted(MODIFIED),
                            hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE]) == expected, "perfil")
            rec = json.loads(data[RECORD])
            require(rec["base_commit"] == BASE and rec["base_tree"] == TREE and set(rec["cambios"]) == ADDED|MODIFIED, "registro")
            for p,item in rec["cambios"].items():
                require(item["accion"] == ("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(), "registro ruta")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"] == "PASS" and rec[axis]["hallazgos_materiales_abiertos"] == [] and rec[axis]["evidencia"].strip(), "revisión documental abierta")
        old.c01(data,tmp,{"entrada":"122 lotes, 484 registros, 0 pendientes","salida":"126 lotes, 491 registros, 4 pendientes"}[mode])
    print("PASS: PQA S02.2 V2 CIERRE F02 PLAN "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-cierre-f01",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-cierre-f01/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 563 históricos; C01 126/491/4; F02-DP01–DP04 pendientes; H02 abierto; B01–B05 preservadas; no implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
