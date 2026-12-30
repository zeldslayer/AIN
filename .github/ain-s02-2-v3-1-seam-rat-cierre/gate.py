"""PQA S02.2 V3.1 SEAM RAT CIERRE: replay 568 historical controls."""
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

BASE = '878723165136f2234289cd63d52259c70c2602e3'
TREE = 'a22f0d296fb3bdb55eced3ac5ca3a10012ab66a4'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v3-1-seam-rat-cierre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V3-1-SEAM-R1'
SOURCE = 'continuidad/fuentes/AIN-S02-2-V3-1-SEAM-R1-RESPUESTA.md'
SOURCE_HASH = 'a79cb2ca6a2dcdbf7cd42c51e4488077bae429cc22d9683176be1563a7edeed4'
AUTH = 'Mis decisiones para AIN-S02.2-V3.1-SEAM-RAT:\nV3.1-SI01: Sí\nV3.1-SI02: Sí\nRegistra mis decisiones mediante C01 y PQA-01. Preserva los 568 controles y B01–B05. No fusiones el PR #9.'
IDS = ['V3.1-SI01', 'V3.1-SI02']
BRANCH = 'ain-s02/s02-2-v3-1-seam-rat-cierre'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v3-1-seam-rat-cierre/REGISTRO_REVISION.json', '.github/ain-s02-2-v3-1-seam-rat-cierre/gate.py', '.github/ain-s02-2-v3-1-seam-rat-cierre/profile.json', 'continuidad/cierres/AIN-S02-2-V3-1-SEAM-R1.json', 'continuidad/cierres/AIN-S02-2-V3-1-SEAM-RAT-AUT.json', 'continuidad/fuentes/AIN-S02-2-V3-1-SEAM-R1-RESPUESTA.md', 'continuidad/fuentes/AIN-S02-2-V3-1-SEAM-RAT-AUT.md', 'continuidad/planes/AIN-S02-2-V3-1-SEAM-RAT-AUT.json', 'especificacion/ux/AIN-S02_2_V3_1_SEAM_RAT_CIERRE.md'])
AUTLOT = 'AIN-S02-2-V3-1-SEAM-RAT-AUT'
AUTSOURCE = 'continuidad/fuentes/AIN-S02-2-V3-1-SEAM-RAT-AUT.md'
AUTAUTH = 'Siguiente etapa\nAIN-S02.2-V3.1-SEAM-RAT — Confirmación bilateral de los 568 controles y ratificación de SI01–SI02.'
AUTID = 'AIN-S02.2-V3.1-SEAM-RAT'
AUTSHA = 'ac1f15b11b3498869649840297a370c9ef050891b670d665a467e57f4bebc0f6'
QUESTION_HASH = '56088e3ce3169f6ac88a07deaabefe0f287fb4b1dbba84c58ba9863d83541b8f'
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol SEAM")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V3.1 SEAM RAT CIERRE")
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
            ref = dict(ruta=SOURCE, sha256=SOURCE_HASH, desde=1, hasta=4)
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            c = json.loads(data[close_path])
            require(plan["lote"] == c["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(c["respuesta"] == ref and c["texto_respuesta"] == AUTH, "respuesta C01")
            require(c["resultados"] == [dict(id=i, estado="aprobacion_explicita", evidencia=dict(ref, desde=n, hasta=n)) for n,i in enumerate(IDS,2)], "disposiciones")
            require(sha(data[f"continuidad/fuentes/{LOT}.md"]) == QUESTION_HASH, "preguntas selladas")
            require([d["id"] for d in plan["decisiones"]] == IDS, "orden exacto")
            require(AUTH.splitlines()[1:3] == [f"{i}: Sí" for i in IDS], "respuesta individual")
            require(data[AUTSOURCE] == (AUTAUTH+"\n").encode("utf-8") and sha(data[AUTSOURCE]) == AUTSHA, "literal AUT previo")
            aref = dict(ruta=AUTSOURCE,sha256=AUTSHA,desde=1,hasta=2)
            ap = json.loads(data[f"continuidad/planes/{AUTLOT}.json"])
            ac = json.loads(data[f"continuidad/cierres/{AUTLOT}.json"])
            require(ap["lote"] == ac["lote"] == AUTLOT and ap["ids_esperados"] == [AUTID], "AUT lote")
            require(ap["decisiones"] == [dict(id=AUTID, referencia="especificacion/ux/AIN-S02_2_V3_1_SEAM_RAT_CIERRE.md", forma="ratificacion", pregunta=aref, ancla=AUTID)], "AUT anclaje")
            require(ac["respuesta"] == aref and ac["texto_respuesta"] == AUTAUTH and ac["resultados"] == [dict(id=AUTID,estado="aprobacion_explicita",evidencia=aref)], "AUT disposición")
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
        old.c01(data,tmp,{"entrada":"135 lotes, 507 registros, 2 pendientes","salida":"136 lotes, 508 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V3.1 SEAM RAT CIERRE "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v3-1-seam",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v3-1-seam/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 568 históricos; C01 136/508/0; V3.1-SI01–SI02 ratificadas; V3-DP01–DP07 preservadas; V2/H01/H02 cerrados; B01–B05 preservadas; no implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
