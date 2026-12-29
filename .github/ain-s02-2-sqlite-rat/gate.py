"""PQA S02.2 SQLite RAT: close six physical design decisions, preserve 519 historical controls."""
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

BASE = "71a08196ab98149cddc6a18c222348c5bbb715fb"
TREE = "113454261d2803545397bdd2140a18bba40e2939"
MAIN = previous.MAIN
D = ".github/ain-s02-2-sqlite-rat/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = "continuidad/planes/AIN-S02-2-SQLITE-PF-R1.json"
SOURCE = "continuidad/fuentes/AIN-S02-2-SQLITE-PF-R1_RESPUESTA.md"
CLOSE = "continuidad/cierres/AIN-S02-2-SQLITE-PF-R1.json"
DOC = "especificacion/ux/AIN-S02_2_SQLITE_RAT.md"
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {SOURCE, CLOSE, DOC, PROFILE, RECORD, D+"gate.py"}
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
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-sqlite-rat",head), "ruta S02.2 RAT")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        p = json.loads(data[PLAN])
        ids = [f"PF{i:02}" for i in range(1,7)]
        require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población frontier")
        if mode == "entrada":
            require(CLOSE not in data and SOURCE not in data, "cierre anterior inesperado")
        else:
            require(sha(data[SOURCE]) == AUTH_HASH, "literal sellado")
            ref = dict(ruta=SOURCE,sha256=AUTH_HASH,desde=1,hasta=1)
            c = json.loads(data[CLOSE])
            require(c["lote"] == p["lote"] and c["respuesta"] == ref, "lote/respuesta")
            require(c["texto_respuesta"] == data[SOURCE].decode("utf-8").strip(), "ratificación literal")
            require(c["resultados"] == [dict(id=i,estado="aprobacion_explicita",evidencia=ref) for i in ids], "disposición ratificada")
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
        old.c01(data,tmp,{"entrada":"100 lotes, 440 registros, 6 pendientes","salida":"100 lotes, 440 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 SQLite RAT "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-sqlite-design",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-sqlite-design/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 519 históricos completos; C01 100/440/0; PF01-PF06 ratificadas; B01–B05 preservadas; sin implementación ni fusión",flush=True)

AUTH_HASH = "d5c46008d455f7936bde845c96590e31c952ce728d1244ec34c26acea6cae785"

if __name__ == "__main__":
    main()
