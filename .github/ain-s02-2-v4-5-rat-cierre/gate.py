"""PQA S02.2 V4.5 RAT CIERRE: replay 656 historical controls."""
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

BASE = '634ca132e9b8120c0af1f11ce4eaa5ec7e63ede6'
TREE = '000308fe34c2d094bf260d7e2d00989b01e109b7'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5-rat-cierre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-5-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_5_RAT_CIERRE.md'
BRANCH = 'ain-s02/s02-2-v4-5-rat-cierre'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-5-rat-cierre/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-5-rat-cierre/gate.py', '.github/ain-s02-2-v4-5-rat-cierre/profile.json', 'continuidad/cierres/AIN-S02-2-V4-5-R1.json', 'continuidad/fuentes/AIN-S02-2-V4-5-R1-RESPUESTA.md', 'especificacion/ux/AIN-S02_2_V4_5_RAT_CIERRE.md'])
IDS = ['K01', 'K02', 'K03', 'K04', 'K05', 'K06', 'K07']
QUESTIONS = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-R1.md', 'sha256': '3777c88a87f440ebd83b4b0c3375987195d51a757a7fbe7c648b92c3eb3b3479', 'desde': 1, 'hasta': 8}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.5 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.5 RAT CIERRE")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        answer_path = 'continuidad/fuentes/AIN-S02-2-V4-5-R1-RESPUESTA.md'
        close_path = 'continuidad/cierres/AIN-S02-2-V4-5-R1.json'
        plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
        require(plan["ids_esperados"] == IDS and sha(data[f"continuidad/fuentes/{LOT}.md"]) == QUESTIONS["sha256"], "plan R1")
        if mode == "entrada":
            require(close_path not in data and answer_path not in data, "cierre prematuro")
        else:
            ref = {"ruta":"continuidad/fuentes/AIN-S02-2-V4-5-R1-RESPUESTA.md","sha256":"0452df0b774c480c36dfa0818abb0a818a9390610df67137008f9ff32bf691bb","desde":1,"hasta":10}
            require(sha(data[answer_path]) == ref["sha256"], "respuesta literal")
            answer = data[answer_path].decode().rstrip("\n")
            require(answer == 'Mis decisiones para AIN-S02.2-V4.5-RAT:\nK01: Sí\nK02: Sí\nK03: Sí\nK04: Sí\nK05: Sí\nK06: Sí\nK07: Sí\nObservaciones: Verifca que todo lo axeptado tiene respaldo en github\nRegistra mis decisiones mediante C01 y PQA-01 bilateral. Preserva los 656 controles, B01–B05 y la reserva de rendimiento. No inicies implementación, cotejo real, migración, S02.3 ni AIN-04 ni fusiones el PR #9.', "alcance")
            closed = json.loads(data[close_path])
            require(closed["lote"] == LOT and closed["respuesta"] == ref and closed["texto_respuesta"] == answer, "literal C01")
            require(closed["resultados"] == [dict(id=x, estado="aprobacion_explicita", evidencia=dict(ref, desde=i, hasta=i)) for i,x in enumerate(IDS, 2)], "ratificaciones")
            doc = data[DOC].decode()
            original = data['especificacion/ux/AIN-S02_2_V4_5.md']
            require(sha(original) == '5b40d462f89b5193458e1954edcc43cfe73a49395bc62eef0fea50740f819850', "contrato íntegro exacto")
            require(plan["decisiones"] == [dict(id=x, referencia='especificacion/ux/AIN-S02_2_V4_5.md', forma="pregunta_individual",
                    pregunta=dict(QUESTIONS, desde=i, hasta=i), ancla=x) for i,x in enumerate(IDS, 2)], "plan R1")
            require(re.findall(r"^## (K[0-9]{2}) —", original.decode(), re.M) == IDS, "cláusulas")
            require(re.findall(r"^\| (K[0-9]{2}) \| Sí \|", doc, re.M) == IDS, "ratificación normativa")
            require(all(t in doc for t in ("T09","T10","T11","B01–B05","rendimiento","autorización específica","cotejo real","PR #9", BASE, '5b40d462f89b5193458e1954edcc43cfe73a49395bc62eef0fea50740f819850')), "límites y respaldo")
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
        old.c01(data,tmp,{"entrada":"178 lotes, 581 registros, 7 pendientes","salida":"178 lotes, 581 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.5 RAT CIERRE "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-5",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-5/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 656 históricos, C01 178/581/0, K01–K07 ratificadas, T09–T11 sin implementar, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
