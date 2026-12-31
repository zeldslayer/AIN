"""PQA S02.2 V4.4 RAT CIERRE: replay 639 historical controls."""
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

BASE = '77317fb1d2b7d45fb63f0be721611783a448cfd0'
TREE = '9bb57f4e67fa05b5764723194c0a3dd6cf4c6680'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-4-rat-cierre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-4-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_4_RAT_CIERRE.md'
BRANCH = 'ain-s02/s02-2-v4-4-rat-cierre'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-4-rat-cierre/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-4-rat-cierre/gate.py', '.github/ain-s02-2-v4-4-rat-cierre/profile.json', 'continuidad/cierres/AIN-S02-2-V4-4-R1.json', 'continuidad/fuentes/AIN-S02-2-V4-4-R1-RESPUESTA.md', 'especificacion/ux/AIN-S02_2_V4_4_RAT_CIERRE.md'])
IDS = ['A01', 'A02', 'A03', 'A04', 'A05', 'A06', 'A07']
QUESTIONS = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-4-R1.md', 'sha256': '88cc2a0d440acb0d95915334664f02e266e83ea218bb46c5a8f597208fa7c4ec', 'desde': 1, 'hasta': 8}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.4 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.4 RAT CIERRE")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        answer_path = 'continuidad/fuentes/AIN-S02-2-V4-4-R1-RESPUESTA.md'
        close_path = 'continuidad/cierres/AIN-S02-2-V4-4-R1.json'
        plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
        require(plan["ids_esperados"] == IDS and sha(data[f"continuidad/fuentes/{LOT}.md"]) == QUESTIONS["sha256"], "plan R1")
        if mode == "entrada":
            require(close_path not in data and answer_path not in data, "cierre prematuro")
        else:
            ref = {"ruta":"continuidad/fuentes/AIN-S02-2-V4-4-R1-RESPUESTA.md","sha256":"02484a90462e8b745baf01219b25033462f7ccc3ac0ce60aaed3703b3f1efd40","desde":1,"hasta":8}
            require(sha(data[answer_path]) == ref["sha256"], "respuesta literal")
            answer = data[answer_path].decode().rstrip("\n")
            require(answer == "A01: Sí\nA02: Sí\nA03: Sí\nA04: Sí\nA05: Sí\nA06: Sí\nA07: Sí\nObservaciones: Ninguna", "alcance")
            closed = json.loads(data[close_path])
            require(closed["lote"] == LOT and closed["respuesta"] == ref and closed["texto_respuesta"] == answer, "literal C01")
            require(closed["resultados"] == [dict(id=x, estado="aprobacion_explicita", evidencia=dict(ref, desde=i, hasta=i)) for i,x in enumerate(IDS, 1)], "ratificaciones")
            doc = data[DOC].decode()
            require(re.findall(r"^## (A[0-9]{2}) —", doc, re.M) == IDS, "cláusulas")
            require(all(t in doc for t in ("T07","T08","B01","B02","B03","B04","B05","rendimiento","autorización separada","fixtures","sin observaciones")), "límites")
            original = data["especificacion/ux/AIN-S02_2_V4_4.md"].decode()
            sections = [s for s in re.split(r"\n(?=## )", original) if re.match(r"## A0[1-7] —", s)]
            require(len(sections) == 7 and all(s in doc for s in sections), "texto contractual íntegro")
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
        old.c01(data,tmp,{"entrada":"174 lotes, 571 registros, 7 pendientes","salida":"174 lotes, 571 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.4 RAT CIERRE "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-4",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-4/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 639 históricos, C01 174/571/0, A01–A07 ratificadas, T07–T08 sin implementar, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
