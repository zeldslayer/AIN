"""PQA S02.2 V4.1 SEAM: replay 603 historical controls."""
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

BASE = '6d6b01bc82b707c8df2dba4b6b6df6d59af21591'
TREE = 'ece4cec5ac2ccd7b72db006e1b3a6a74a5b115df'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-1-seam/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V4-PLAN-RAT-CIERRE-AUT': ('continuidad/fuentes/AIN-S02-2-V4-PLAN-RAT-CIERRE-AUT.md', 'AIN-S02.2-V4-PLAN-RAT-CIERRE', '## **Siguiente etapa**\n\n**AIN-S02.2-V4-PLAN-RAT-CIERRE — Confirmación bilateral de los 603 controles, conciliación definitiva de C01 (155/533/0) y cierre formal de la planificación V4.**', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-PLAN-RAT-CIERRE-AUT.md', 'sha256': 'fab5f2b777001d337e265c377e9101e46029ac2d1029a3566e424cc854c6b89e', 'desde': 1, 'hasta': 3}), 'AIN-S02-2-V4-1-AUT': ('continuidad/fuentes/AIN-S02-2-V4-1-AUT.md', 'AIN-S02.2-V4.1', 'Autorizo AIN-S02.2-V4.1 conforme a DP01 y T01–T02. Aplica TDD, Code Review, C01, regresión integral y PQA-01 bilateral. Preserva los 603 controles y B01–B05. No migres la base real, inicies V4.2, S02.3 ni AIN-04 ni fusiones el PR #9.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-1-AUT.md', 'sha256': '740e6960720d196e95b5ce886dcaac64930652da0a4c3c91bd877e4f09c660da', 'desde': 1, 'hasta': 1})}
LOT = 'AIN-S02-2-V4-1-SEAM-R1'
SOURCE_HASH = '179a5674905196cd302b1d070d04c8ced90464ec13d06f850f824f40bf1deb88'
IDS = ['V4.1-SI01', 'V4.1-SI02', 'V4.1-SI03']
DOC = 'especificacion/ux/AIN-S02_2_V4_1_SEAM.md'
BRANCH = 'ain-s02/s02-2-v4-1-seam'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v4-1-seam/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-1-seam/gate.py', '.github/ain-s02-2-v4-1-seam/profile.json', 'continuidad/cierres/AIN-S02-2-V4-1-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-PLAN-RAT-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-1-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-R1.md', 'continuidad/fuentes/AIN-S02-2-V4-PLAN-RAT-CIERRE-AUT.md', 'continuidad/planes/AIN-S02-2-V4-1-AUT.json', 'continuidad/planes/AIN-S02-2-V4-1-SEAM-R1.json', 'continuidad/planes/AIN-S02-2-V4-PLAN-RAT-CIERRE-AUT.json', 'especificacion/ux/AIN-S02_2_V4_1_SEAM.md'])
AUTHORITIES = {'especificacion/ux/AIN-S02_2_V4_PLAN_RAT_CIERRE.md': '18c651e4396e1e792309a7f5a156915601f998c96ae42f06d85d03639dadd310', 'especificacion/ux/AIN-S02_2_V4_PLAN.md': '30a4b7810ee93cddae71337c7ff53fa18605977fef0640738a5c66032a6f9210', 'continuidad/cierres/AIN-S02-2-V4-PLAN-R1.json': '9934fadea77396d1c7e9f0d2dfa3516e20675336590604e80001a01826f9b556', 'continuidad/fuentes/AIN-S02-2-V4-PLAN-R1-RESPUESTA.md': 'ed170369ea1726400e843120ea3a116bf452829d3f3ab89c886f83921e248722'}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4 PLAN RAT CIERRE")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.1 SEAM")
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
        old.c01(data,tmp,{"entrada":"155 lotes, 533 registros, 0 pendientes","salida":"158 lotes, 538 registros, 3 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.1 SEAM "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-plan-rat-cierre",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-plan-rat-cierre/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 603 históricos; C01 158/538/3; V4.1-SI01–SI03 pendientes; V3/H01/H02 cerrados; B01–B05 preservadas; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
