"""PQA PROCEDENCIA R2: replay 676 historical controls, no real reconciliation."""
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

BASE = 'ed8a599c838bd71dd9b79b38ecb6a6ab244d152e'
TREE = 'c40e06d73ea2e822534e15c5fd26c9a8bca014b8'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5-t11-b-procedencia-r2/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2'
DOC = 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA_R2.md'
ANSWER = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2-RESPUESTA.md', 'sha256': 'bb250014bac7e434c2d5b76e717988bddb17718271ca4f568ff67195403bc1a6', 'desde': 1, 'hasta': 3}
RESULT = {'id': 'PRV06', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2-RESPUESTA.md', 'sha256': 'bb250014bac7e434c2d5b76e717988bddb17718271ca4f568ff67195403bc1a6', 'desde': 1, 'hasta': 1}, 'alcance': 'Ratifica íntegramente null y métodos limitados del plan R2 presellado. Observación admite solicitar scripts completos para nueva extracción ModTools si necesaria; no autoriza extraer, leer, importar ni ejecutar T11-B.'}
EXPECTED_ANSWER = 'PRV06: Sí, ratifico.\nObservaciones: De todas maneras si tienes alguna duda, cuando se necesites me puedes enviar los scripts completos para una nueva extraccion con modtools\nRegistra mi decisión mediante C01 y PQA-01 bilateral. Preserva los 676 controles, B01–B05 y la reserva de rendimiento. No ejecutes cotejo real, importación ni migración, no inicies T12, S02.3, AIN-S04 ni AIN-04 ni fusiones el PR #9.'
BRANCH = 'ain-s02/s02-2-v4-5-t11-b-procedencia-r2'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {D+"gate.py", PROFILE, RECORD, DOC, ANSWER["ruta"], f"continuidad/cierres/{LOT}.json"}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta R2")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
        require(plan["ids_esperados"] == ["PRV06"], "plan R2")
        closure = f"continuidad/cierres/{LOT}.json"
        if mode == "entrada":
            require(closure not in data and not any(p in data for p in ADDED), "candidato prematuro")
        else:
            require(sha(data[ANSWER["ruta"]]) == ANSWER["sha256"] and data[ANSWER["ruta"]].decode().rstrip("\n") == EXPECTED_ANSWER, "respuesta literal")
            closed = json.loads(data[closure])
            require(closed["respuesta"] == ANSWER and closed["texto_respuesta"] == EXPECTED_ANSWER and closed["resultados"] == [RESULT], "PRV06 alcance")
            doc = data[DOC].decode()
            require(all(t in doc for t in ("PRV06", "null", "1.21.2-f5", "ModTools y Harmony", "1116520", "CB01–CB07 no_evaluado", "B01–B05", "reserva de rendimiento", "método exacto de extracción no documentado")), "alcance documental")
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")), "historia")
            expected = dict(base_commit=BASE, base_tree=TREE, added=sorted(ADDED), modified=sorted(MODIFIED),
                            hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE]) == expected, "perfil")
            rec = json.loads(data[RECORD])
            require(rec["base_commit"] == BASE and rec["base_tree"] == TREE and set(rec["cambios"]) == ADDED|MODIFIED, "registro")
            for p,item in rec["cambios"].items():
                require(item["accion"] == ("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(), "registro ruta")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"] == "PASS" and rec[axis]["hallazgos_materiales_abiertos"] == [] and rec[axis]["evidencia"].strip(), "revisión documental")
        old.c01(data,tmp,{"entrada":"187 lotes, 600 registros, 1 pendientes","salida":"187 lotes, 600 registros, 0 pendientes"}[mode])
    print("PASS: PQA T11-B PROCEDENCIA R2 "+mode,flush=True)

def main():
    verify("entrada")
    print("T11-B PROCEDENCIA R2 documentary only",sys.version,sys.platform,git(ROOT,"rev-parse","HEAD").decode().strip(), "profile SHA256:",sha((ROOT/PROFILE).read_bytes()),flush=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push", GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-v4-5-t11-b-procedencia-rat", GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-5-t11-b-procedencia-rat/gate.py"], cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 676 históricos, C01 187/600/0, PRV06 ratificada; T11-B no ejecutado; B01–B05 y rendimiento abiertos",flush=True)

if __name__ == "__main__":
    main()
