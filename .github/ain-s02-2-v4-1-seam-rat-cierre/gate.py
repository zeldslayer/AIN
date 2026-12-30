"""PQA S02.2 V4.1 SEAM RAT CIERRE: replay 603 historical controls."""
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

BASE = '4fc92d290fe84a3bd60ffa4fcaf1e3fd9ce0507f'
TREE = '643ba3199918cb9d27435c78419b1255b13aac5d'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-1-seam-rat-cierre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-1-SEAM-R1'
SOURCE = 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-R1-RESPUESTA.md'
SOURCE_HASH = '52d2d5b52af83ab7d3d0406689049613c41ecdab3e45fcae0d5f5bea6e820ca2'
AUTH = 'Mis decisiones para AIN-S02.2-V4.1-SEAM-RAT:\nV4.1-SI01: Sí\nV4.1-SI02: Sí\nV4.1-SI03: Sí\nObservaciones: Ninguna\nRegistra mis decisiones mediante C01 y PQA-01 bilateral. Preserva los 603 controles y B01–B05. No inicies implementación, V4.2, S02.3 ni AIN-04 ni fusiones el PR #9.'
IDS = ['V4.1-SI01', 'V4.1-SI02', 'V4.1-SI03']
BRANCH = 'ain-s02/s02-2-v4-1-seam-rat-cierre'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v4-1-seam-rat-cierre/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-1-seam-rat-cierre/gate.py', '.github/ain-s02-2-v4-1-seam-rat-cierre/profile.json', 'continuidad/cierres/AIN-S02-2-V4-1-SEAM-R1.json', 'continuidad/cierres/AIN-S02-2-V4-1-SEAM-RAT-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-R1-RESPUESTA.md', 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-RAT-AUT.md', 'continuidad/planes/AIN-S02-2-V4-1-SEAM-RAT-AUT.json', 'especificacion/ux/AIN-S02_2_V4_1_SEAM_RAT_CIERRE.md'])
AUTLOT = 'AIN-S02-2-V4-1-SEAM-RAT-AUT'
AUTSOURCE = 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-RAT-AUT.md'
AUTAUTH = 'Continúa AIN-S02.2-V4.1-SEAM-RAT. Verifica el PASS bilateral de los 603 controles y presenta SI01–SI03 para ratificación. Preserva B01–B05. No inicies implementación ni fusiones el PR #9.'
AUTID = 'AIN-S02.2-V4.1-SEAM-RAT'
AUTSHA = 'aa601943b2a865973118902c1266ae2b8bd64252775645f9669b1b37b30680fb'
QUESTION_HASH = '179a5674905196cd302b1d070d04c8ced90464ec13d06f850f824f40bf1deb88'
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
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.1 SEAM RAT CIERRE")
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
            ref = dict(ruta=SOURCE, sha256=SOURCE_HASH, desde=1, hasta=6)
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            c = json.loads(data[close_path])
            require(plan["lote"] == c["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(c["respuesta"] == ref and c["texto_respuesta"] == AUTH, "respuesta C01")
            require(c["resultados"] == [dict(id=i, estado="aprobacion_explicita", evidencia=dict(ref, desde=n, hasta=n)) for n,i in enumerate(IDS,2)], "disposiciones")
            require(sha(data[f"continuidad/fuentes/{LOT}.md"]) == QUESTION_HASH, "preguntas selladas")
            require(sha(data["especificacion/ux/AIN-S02_2_V4_1_SEAM.md"]) == "93b41d6daa76a74b0ffccbb5b1c95ba33dba6dd01c7da0dd1feaa84b883303f5", "contrato SEAM exacto")
            require([d["id"] for d in plan["decisiones"]] == IDS, "orden exacto")
            require(AUTH.splitlines()[1:4] == [f"{i}: Sí" for i in IDS], "respuesta individual")
            require(data[AUTSOURCE] == (AUTAUTH+"\n").encode("utf-8") and sha(data[AUTSOURCE]) == AUTSHA, "literal AUT previo")
            aref = dict(ruta=AUTSOURCE,sha256=AUTSHA,desde=1,hasta=1)
            ap = json.loads(data[f"continuidad/planes/{AUTLOT}.json"])
            ac = json.loads(data[f"continuidad/cierres/{AUTLOT}.json"])
            require(ap["lote"] == ac["lote"] == AUTLOT and ap["ids_esperados"] == [AUTID], "AUT lote")
            require(ap["decisiones"] == [dict(id=AUTID, referencia="especificacion/ux/AIN-S02_2_V4_1_SEAM_RAT_CIERRE.md", forma="ratificacion", pregunta=aref, ancla=AUTID)], "AUT anclaje")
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
        old.c01(data,tmp,{"entrada":"158 lotes, 538 registros, 3 pendientes","salida":"159 lotes, 539 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.1 SEAM RAT CIERRE "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-1-seam",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-1-seam/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 603 históricos; C01 159/539/0; V4.1-SI01–SI03 ratificadas; V4-DP01–DP07 preservadas; V3/H01/H02 cerrados; B01–B05 preservadas; no implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
