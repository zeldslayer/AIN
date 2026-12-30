"""PQA S02.2 V4 PLAN: replay 603 historical controls."""
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github/ain-s02-0-rat-f01"))
import gate as previous
sys.path.insert(0, str(ROOT / ".github/ain-s02-2-entrada-f01"))
from independent_replay import checkpoint

BASE = '859c33d021bf2928299c6ff376a17f4ae38a7542'
TREE = 'efbc4f61d4f245b9e861a6b155b9146d4e8963db'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-plan/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V3-CIERRE-F01-CIERRE-AUT': ('15fd5d327375853b67b8b4ca0cdc8f23133b68e2020eaa557cec9204405a31c6', 'AIN-S02.2-V3-CIERRE-F01-CIERRE', 1), 'AIN-S02-2-V3-CIERRE-R2-AUT': ('22f94b54f3e13d2a799ac202bf53906fb7468996ea1910fbefd8afee0a927447', 'AIN-S02.2-V3-CIERRE-R2', 1), 'AIN-S02-2-V4-PLAN-AUT': ('87c9ccfde197950de57d8c7f52ccadac7c215329ec8ae327c7f76726594a35a0', 'AIN-S02.2-V4-PLAN', 1)}
LOT = 'AIN-S02-2-V4-PLAN-R1'
SOURCE_HASH = '1c797e847345f4d41d8545e841df739f2bc86fbfa336e971ca20bbb6092dd20d'
IDS = ['V4-DP01', 'V4-DP02', 'V4-DP03', 'V4-DP04', 'V4-DP05', 'V4-DP06', 'V4-DP07']
DOC = 'especificacion/ux/AIN-S02_2_V4_PLAN.md'
BRANCH = 'ain-s02/s02-2-v4-plan'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v4-plan/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-plan/gate.py', '.github/ain-s02-2-v4-plan/profile.json', 'continuidad/cierres/AIN-S02-2-V3-CIERRE-F01-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-CIERRE-R2-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-PLAN-AUT.json', 'continuidad/fuentes/AIN-S02-2-V3-CIERRE-F01-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-CIERRE-R2-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-PLAN-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-PLAN-R1.md', 'continuidad/planes/AIN-S02-2-V3-CIERRE-F01-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V3-CIERRE-R2-AUT.json', 'continuidad/planes/AIN-S02-2-V4-PLAN-AUT.json', 'continuidad/planes/AIN-S02-2-V4-PLAN-R1.json', 'especificacion/ux/AIN-S02_2_V4_PLAN.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V3 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4 PLAN")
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
                require(item["referencia"] == DOC and item["ancla"] == item["id"] and item["forma"] == "pregunta_individual" and item["pregunta"] == dict(ruta=source,sha256=SOURCE_HASH,desde=i,hasta=i), "anclaje DP")
            doc = data[DOC].decode("utf-8")
            require(re.findall(r"^## (V4-DP\d+) —", doc, re.M) == IDS, "decisiones V4")
            require(re.findall(r"^\| (V4-T\d+) \|", doc, re.M) == [f"V4-T{i:02}" for i in range(1,13)], "matriz V4")
            require("B01 identidad/cotejo UI/duplicados; B02 unidades/factor real; B03 MT04; B04 efecto/AIN-12C; B05 consumidores futuros: todas abiertas, sin redefinir ni levantar." in doc, "reservas")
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
        old.c01(data,tmp,{"entrada":"150 lotes, 522 registros, 0 pendientes","salida":"154 lotes, 532 registros, 7 pendientes"}[mode])
    print("PASS: PQA S02.2 V4 PLAN "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v3-cierre-f01",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v3-cierre-f01/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 603 históricos; C01 154/532/7; V4-DP01–DP07 pendientes; V3/H01/H02 cerrados; B01–B05 preservadas; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
