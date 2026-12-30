"""PQA S02.2 V2 CIERRE F02 RAT CIERRE: replay 563 historical controls."""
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

BASE = 'b855977ec3e18509cab8fc05557d9daff23be23a'
TREE = 'd89c55681963432000ca6853ade395e09e1383e6'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v2-cierre-f02-rat-cierre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V2-CIERRE-F02-PLAN-R1'
SOURCE = 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-PLAN-R1-RESPUESTA.md'
SOURCE_HASH = '3fd58a854acb4a13104b255661b60ce05570696809392178e1714fb68a535f03'
AUTH = 'Ratifico F02-DP01–DP04. Ejecuta AIN-S02.2-V2-CIERRE-F02-RAT-CIERRE mediante C01 y PQA-01 bilateral. Preserva los 563 controles y B01–B05. No inicies implementación, S02.3 ni AIN-04 ni fusiones el PR #9.'
IDS = ['F02-DP01', 'F02-DP02', 'F02-DP03', 'F02-DP04']
BRANCH = 'ain-s02/s02-2-v2-cierre-f02-rat-cierre'
MODIFIED = ['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md']
MODIFIED = set(MODIFIED)
ADDED = set(['.github/ain-s02-2-v2-cierre-f02-rat-cierre/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-cierre-f02-rat-cierre/gate.py', '.github/ain-s02-2-v2-cierre-f02-rat-cierre/profile.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-F02-PLAN-R1.json', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-PLAN-R1-RESPUESTA.md', 'especificacion/ux/AIN-S02_2_V2_CIERRE_F02_RAT_CIERRE.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol PLAN")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta F02 RAT CIERRE")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        close_path = f"continuidad/cierres/{LOT}.json"
        if mode == "entrada":
            require(close_path not in data and SOURCE not in data, "ratificación prematura")
        if mode == "salida":
            require(sha(data[SOURCE]) == SOURCE_HASH and data[SOURCE] == (AUTH+"\n").encode("utf-8"), "respuesta literal")
            ref = dict(ruta=SOURCE, sha256=SOURCE_HASH, desde=1, hasta=1)
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            c = json.loads(data[close_path])
            require(plan["lote"] == c["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(c["respuesta"] == ref and c["texto_respuesta"] == AUTH, "respuesta C01")
            require(c["resultados"] == [dict(id=i, estado="aprobacion_explicita", evidencia=ref) for i in IDS], "disposiciones")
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
        old.c01(data,tmp,{"entrada":"126 lotes, 491 registros, 4 pendientes","salida":"126 lotes, 491 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2 CIERRE F02 RAT CIERRE "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-cierre-f02-plan",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-cierre-f02-plan/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 563 históricos; C01 126/491/0; F02-DP01–DP04 ratificadas; H02 abierto; B01–B05 preservadas; no implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
