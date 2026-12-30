"""PQA S02.2 V3.1 SEAM: replay 568 historical controls."""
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

BASE = 'b90d95d44c6b2a1372ed407d51611e8b6ef1ab1b'
TREE = 'ebf15e615927d1c28f3324136e1d9229d9bc5a5b'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v3-1-seam/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V3-PLAN-RAT-CIERRE-AUT': ('continuidad/fuentes/AIN-S02-2-V3-PLAN-RAT-CIERRE-AUT.md', 'AIN-S02.2-V3-PLAN-RAT-CIERRE', 'Siguiente etapa\nAIN-S02.2-V3-PLAN-RAT-CIERRE — Confirmación bilateral de los 568 controles, conciliación definitiva de C01 (132/503/0) y cierre formal de la planificación V3.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-PLAN-RAT-CIERRE-AUT.md', 'sha256': '2718469da0a2d47e95a12e8beebe25c0b009563c959ec7d202f10c5758beed92', 'desde': 1, 'hasta': 2}), 'AIN-S02-2-V3-1-AUT': ('continuidad/fuentes/AIN-S02-2-V3-1-AUT.md', 'AIN-S02.2-V3.1', 'Siguiente etapa\nAIN-S02.2-V3.1 — Implementación mediante TDD de la revisión semántica, corrección de metadatos y consulta, conforme a V3-T01–T02 y V3-DP01–DP07.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-1-AUT.md', 'sha256': '038e4c7286416bd05b1774a6536560db97bb984181c40e8a2346de988351aac7', 'desde': 1, 'hasta': 2})}
LOT = 'AIN-S02-2-V3-1-SEAM-R1'
SOURCE_HASH = '56088e3ce3169f6ac88a07deaabefe0f287fb4b1dbba84c58ba9863d83541b8f'
IDS = ['V3.1-SI01', 'V3.1-SI02']
DOC = 'especificacion/ux/AIN-S02_2_V3_1_SEAM.md'
BRANCH = 'ain-s02/s02-2-v3-1-seam'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v3-1-seam/REGISTRO_REVISION.json', '.github/ain-s02-2-v3-1-seam/gate.py', '.github/ain-s02-2-v3-1-seam/profile.json', 'continuidad/cierres/AIN-S02-2-V3-1-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-PLAN-RAT-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V3-1-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-1-SEAM-R1.md', 'continuidad/fuentes/AIN-S02-2-V3-PLAN-RAT-CIERRE-AUT.md', 'continuidad/planes/AIN-S02-2-V3-1-AUT.json', 'continuidad/planes/AIN-S02-2-V3-1-SEAM-R1.json', 'continuidad/planes/AIN-S02-2-V3-PLAN-RAT-CIERRE-AUT.json', 'especificacion/ux/AIN-S02_2_V3_1_SEAM.md'])
AUTHORITIES = {'especificacion/ux/AIN-S02_2_V3_PLAN_RAT_CIERRE.md': 'df05a8ee799a0b14b3a0c01bc4117b986ec067fc3aa15cf6fe657d7522b5f6da', 'especificacion/ux/AIN-S02_2_V3_PLAN.md': 'cec27807eb7fe3999b101e181100ae7496332c91099065c3a050be66d988f9d7', 'continuidad/cierres/AIN-S02-2-V3-PLAN-R1.json': '69d03887a3d075fb5d8ab31921ed49fa9c78208aff8df6af7dca99d2df584513', 'continuidad/fuentes/AIN-S02-2-V3-PLAN-R1-RESPUESTA.md': 'eeba2e3ce8e8a6e8470cd149161a97285ace36ad74fcd4cf3c66ab39d1d007d8'}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V3 PLAN RAT CIERRE")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V3.1 SEAM")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        require(f"continuidad/cierres/{LOT}.json" not in data, "ratificación prematura")
        require(all(sha(data[p]) == h for p,h in AUTHORITIES.items()), "autoridades alteradas")
        if mode == "salida":
            for lot, (source, ident, literal, ref) in LOTS.items():
                require(data[source] == (literal+"\n").encode("utf-8") and sha(data[source]) == ref["sha256"], "literal AUT")
                p = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[f"continuidad/cierres/{lot}.json"])
                require(p["ids_esperados"] == [ident] and p["decisiones"] == [dict(id=ident, referencia=DOC, forma="ratificacion", pregunta=ref, ancla=ident)], "población AUT")
                require(c["lote"] == p["lote"] == lot and c["respuesta"] == ref and c["texto_respuesta"] == literal, "lote/respuesta")
                require(c["resultados"] == [dict(id=ident, estado="aprobacion_explicita", evidencia=ref)], "disposición")
            source = f"continuidad/fuentes/{LOT}.md"
            require(sha(data[source]) == SOURCE_HASH, "fuente preguntas")
            p = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(p["lote"] == LOT and p["ids_esperados"] == IDS and [d["id"] for d in p["decisiones"]] == IDS, "población SI")
            for i, item in enumerate(p["decisiones"], 2):
                require(item["referencia"] == DOC and item["ancla"] == item["id"] and item["forma"] == "pregunta_individual" and item["pregunta"] == dict(ruta=source,sha256=SOURCE_HASH,desde=i,hasta=i), "anclaje SI")
            doc = data[DOC].decode("utf-8")
            require(all(doc.count(f"## {i} —")==1 for i in IDS), "decisiones seam")
            require(all(f"B0{i}" in doc for i in range(1,6)), "reservas")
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
        old.c01(data,tmp,{"entrada":"132 lotes, 503 registros, 0 pendientes","salida":"135 lotes, 507 registros, 2 pendientes"}[mode])
    print("PASS: PQA S02.2 V3.1 SEAM "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v3-plan-rat-cierre",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v3-plan-rat-cierre/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 568 históricos; C01 135/507/2; V3.1-SI01–SI02 pendientes; V2/H01/H02 cerrados; B01–B05 preservadas; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
