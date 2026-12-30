"""PQA S02.2 V4.3 RAT CIERRE: replay 625 historical controls."""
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

BASE = '12b56c0ed2b48d032d5f7f1bb83ff96e2f136806'
TREE = '53d554717df98f6ac71be8291315f9b4d4707c9c'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-3-rat-cierre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-3-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_3_RAT_CIERRE.md'
BRANCH = 'ain-s02/s02-2-v4-3-rat-cierre'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-3-rat-cierre/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-3-rat-cierre/gate.py', '.github/ain-s02-2-v4-3-rat-cierre/profile.json', 'continuidad/cierres/AIN-S02-2-V4-3-R1.json', 'continuidad/fuentes/AIN-S02-2-V4-3-R1-RESPUESTA.md', 'especificacion/ux/AIN-S02_2_V4_3_RAT_CIERRE.md'])
IDS = ['E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'E07']
QUESTIONS = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-3-R1.md', 'sha256': '511b61d335f313b6edb9ccbc115714f229d65942f495772560f14a3dc180c2d9', 'desde': 1, 'hasta': 8}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.3 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.3 RAT CIERRE")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        answer_path = 'continuidad/fuentes/AIN-S02-2-V4-3-R1-RESPUESTA.md'
        close_path = 'continuidad/cierres/AIN-S02-2-V4-3-R1.json'
        plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
        require(plan["ids_esperados"] == IDS and sha(data[f"continuidad/fuentes/{LOT}.md"]) == QUESTIONS["sha256"], "plan R1")
        if mode == "entrada":
            require(close_path not in data and answer_path not in data, "cierre prematuro")
        else:
            ref = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-3-R1-RESPUESTA.md', 'sha256': '307edb049bd5f73dd84c336c55475b901a2e66c5e85e15acf9b1355d1d43b54f', 'desde': 1, 'hasta': 1}
            require(sha(data[answer_path]) == ref["sha256"], "respuesta conjunta")
            answer = data[answer_path].decode().rstrip("\n")
            require(answer == "Ratifico E01–E07. COntinua", "alcance")
            closed = json.loads(data[close_path])
            require(closed["lote"] == LOT and closed["respuesta"] == ref and closed["texto_respuesta"] == answer, "literal C01")
            require(closed["resultados"] == [dict(id=x, estado="aprobacion_explicita", evidencia=ref) for x in IDS], "ratificaciones")
            doc = data[DOC].decode()
            require(re.findall(r"^## (E[0-9]{2}) —", doc, re.M) == IDS, "cláusulas")
            require(all(t in doc for t in ("T05","T06","B01","B02","B03","B04","B05","comparabilidad","rendimiento","autorización separada")), "límites")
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
        old.c01(data,tmp,{"entrada":"169 lotes, 560 registros, 7 pendientes","salida":"169 lotes, 560 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.3 RAT CIERRE "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-3",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-3/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 625 históricos, C01 169/560/0, E01–E07 ratificadas, T05–T06 sin implementar, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
