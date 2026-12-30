"""PQA S02.2 V4.2 ZIP: replay 610 historical controls."""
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

BASE = 'cc542fbbe1450212485494a36614fdc35d7e43e9'
TREE = '1c96194b5767a1da6877335443fb3a1a2f82dff5'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-2/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V4-1-IMPL-CIERRE-AUT': ('2cab1c1c105533ad8b08ccd1f1cd33a4ff0515899634eb0ce0e4be0fb9d1b6fb', 'AIN-S02.2-V4.1-IMPL-CIERRE', 1), 'AIN-S02-2-V4-2-TRASPASO-AUT': ('67ddc798976d2fa5488c319865a5178c7a1ea8268a2177363779d1674268634f', 'archivos', 1), 'AIN-S02-2-V4-2-AUT': ('874b3f913f4767c943d6abaf0b10244c41c698e032da81a3ac728687e0396fbd', 'AIN-S02.2-V4.2', 16)}
LOT = 'AIN-S02-2-V4-2-R1'
SOURCE_HASH = 'd616aa195d525d9862e298e14352983aa77129676de1f65e15b0f7ee7d643f18'
IDS = ['Z01', 'Z02', 'Z03', 'Z04', 'Z05', 'Z06']
DOC = 'especificacion/ux/AIN-S02_2_V4_2.md'
BRANCH = 'ain-s02/s02-2-v4-2'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v4-2/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-2/gate.py', '.github/ain-s02-2-v4-2/profile.json', 'continuidad/cierres/AIN-S02-2-V4-1-IMPL-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-2-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-2-TRASPASO-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-1-IMPL-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-2-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-2-R1.md', 'continuidad/fuentes/AIN-S02-2-V4-2-TRASPASO-AUT.md', 'continuidad/planes/AIN-S02-2-V4-1-IMPL-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V4-2-AUT.json', 'continuidad/planes/AIN-S02-2-V4-2-R1.json', 'continuidad/planes/AIN-S02-2-V4-2-TRASPASO-AUT.json', 'especificacion/ux/AIN-S02_2_V4_2.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.1 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.2 ZIP")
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
                require(p["decisiones"] == [dict(id=ident, referencia=DOC, forma="ratificacion", pregunta=ref, ancla=ident)] and ident in data[source].decode() and ident in data[DOC].decode(), "ancla AUT")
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
            require(re.findall(r"^## (Z[0-9]{2}) —", doc, re.M) == IDS, "cláusulas ZIP")
            require(data[source].decode() in doc and all(t in doc for t in ("V4-T03", "V4-T04", "B01", "B02", "B03", "B04", "B05")), "contrato")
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
        old.c01(data,tmp,{"entrada":"161 lotes, 541 registros, 0 pendientes","salida":"165 lotes, 550 registros, 6 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.2 ZIP "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-1-impl-c01",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-1-impl/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 610 históricos, C01 165/550/6, Z01–Z06 pendientes, B01–B05 abiertas",flush=True)

if __name__ == "__main__":
    main()
