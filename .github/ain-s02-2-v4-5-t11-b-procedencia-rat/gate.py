"""PQA PROCEDENCIA RAT: replay 676 controles históricos."""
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

BASE = 'a47e21ad86b572f20bda0dfe08ae3e483f4f68a1'
TREE = '6e8f89d1f3b6c4fca49ef55080fccc587a534628'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5-t11-b-procedencia-rat/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA_RAT.md'
BRANCH = 'ain-s02/s02-2-v4-5-t11-b-procedencia-rat'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-5-t11-b-procedencia-rat/gate.py', '.github/ain-s02-2-v4-5-t11-b-procedencia-rat/profile.json', '.github/ain-s02-2-v4-5-t11-b-procedencia-rat/REGISTRO_REVISION.json', 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA_RAT.md', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'continuidad/cierres/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1.json', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-CONF.md', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2.md', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2.json'])
IDS = ['PRV01', 'PRV02', 'PRV03', 'PRV04', 'PRV05']
ANSWER = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'sha256': '3010a04abab35d5527ca34dc8f8be782e912a05414701036ed997b2e986e95cb', 'desde': 1, 'hasta': 8}
EXPECTED_ANSWER = 'Mis respuestas para AIN-S02.2-V4.5-T11-B-PROCEDENCIA-RAT:\nPRV01: Si lo confirmo\nPRV02: Si lo he extraido\nPRV03: 1.21.2-f5 todosblos dlc con modtools y harmony\nPRV04: Sí\nPRV05: Sí\nObservaciones: Ninguna\nRegistra las respuestas mediante C01 y PQA-01 bilateral. Preserva los 676 controles, B01–B05 y la reserva de rendimiento. No ejecutes cotejo real, importación ni migración, no inicies T12, S02.3, AIN-S04 ni AIN-04 ni fusiones el PR #9.'
RESULTS = [{'id': 'PRV01', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'sha256': '3010a04abab35d5527ca34dc8f8be782e912a05414701036ed997b2e986e95cb', 'desde': 2, 'hasta': 2}, 'alcance': 'Confirma tercera versión y documento aportado por propietario; no confirma método, herramienta/versión, fecha ni null.'}, {'id': 'PRV02', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'sha256': '3010a04abab35d5527ca34dc8f8be782e912a05414701036ed997b2e986e95cb', 'desde': 3, 'hasta': 3}, 'alcance': 'Confirma extracción por propietario; herramienta se confirma en PRV03, no edición, fecha ni versión de herramienta.'}, {'id': 'PRV03', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'sha256': '3010a04abab35d5527ca34dc8f8be782e912a05414701036ed997b2e986e95cb', 'desde': 4, 'hasta': 4}, 'alcance': 'Confirma CS1 1.21.2-f5, todos los DLC, ModTools y Harmony; no entorno de captura ni versiones de herramientas.'}, {'id': 'PRV04', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'sha256': '3010a04abab35d5527ca34dc8f8be782e912a05414701036ed997b2e986e95cb', 'desde': 5, 'hasta': 5}, 'alcance': 'Ratifica aislamiento según texto presellado, no ejecución.'}, {'id': 'PRV05', 'estado': 'aprobacion_explicita', 'evidencia': {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1-RESPUESTA.md', 'sha256': '3010a04abab35d5527ca34dc8f8be782e912a05414701036ed997b2e986e95cb', 'desde': 6, 'hasta': 6}, 'alcance': 'Ratifica alcance de eventual lectura diagnóstica según texto presellado, no ejecución.'}]
AUTH_LOT = 'AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-AUT'
AUTH = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-AUT.md', 'sha256': '8af14bc87c556d82ae37fbdf1d3c7f98846dd8bc648c0b23489cb2b7c379e896', 'desde': 1, 'hasta': 2}
CONF = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-RAT-CONF.md', 'sha256': '47bbb44006b8dc990cc7c5f3f4212d79d8a9a9fa325abdb3ea7f7df85684b0b5', 'desde': 3, 'hasta': 3}
QLOT = 'AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2'
QUESTION = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R2.md', 'sha256': 'd27ca2646e5f27a7ce22916a02bd5c000307a9ef9038d7678796c3bcb6af7ab6', 'desde': 2, 'hasta': 2}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol PROCEDENCIA certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta PROCEDENCIA RAT")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)

        require(json.loads(data[f"continuidad/planes/{LOT}.json"])["ids_esperados"] == IDS, "plan R1")
        require(f"continuidad/cierres/{QLOT}.json" not in data, "complemento no ratificado")
        if mode == "entrada":
            require(not any(p in data for p in ADDED), "candidato prematuro")
        else:
            require(sha(data[ANSWER["ruta"]]) == ANSWER["sha256"] and data[ANSWER["ruta"]].decode().rstrip("\n") == EXPECTED_ANSWER, "respuesta literal")
            closed = json.loads(data[f"continuidad/cierres/{LOT}.json"])
            require(closed["respuesta"] == ANSWER and closed["texto_respuesta"] == EXPECTED_ANSWER and closed["resultados"] == RESULTS, "disposiciones acotadas")
            mandate = json.loads(data[f"continuidad/cierres/{AUTH_LOT}.json"])
            require(mandate["respuesta"] == AUTH and mandate["confirmacion_asistente"] == CONF and sha(data[AUTH["ruta"]]) == AUTH["sha256"] and sha(data[CONF["ruta"]]) == CONF["sha256"] and mandate["resultados"][0]["estado"] == "aprobacion_contextual", "presentación retrospectiva")
            plan = json.loads(data[f"continuidad/planes/{QLOT}.json"])
            require(plan["ids_esperados"] == ["PRV06"] and plan["decisiones"] == [dict(id="PRV06",referencia=DOC,forma="pregunta_individual",pregunta=QUESTION,ancla="PRV06")] and sha(data[QUESTION["ruta"]]) == QUESTION["sha256"], "complemento prospectivo")
            doc = data[DOC].decode()
            require(all(t in doc for t in ("1.21.2-f5","ModTools y Harmony","PRV06","no_evaluado","B01–B05","reserva de rendimiento","sin presellado","1116520")), "alcance")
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

        old.c01(data,tmp,{"entrada":"185 lotes, 598 registros, 5 pendientes","salida":"187 lotes, 600 registros, 1 pendientes"}[mode])
    print("PASS: PQA T11-B PROCEDENCIA RAT "+mode,flush=True)

def main():
    verify("entrada")
    print("T11-B PROCEDENCIA RAT documentary only",sys.version,sys.platform,
          git(ROOT,"rev-parse","HEAD").decode().strip(), "profile SHA256:",sha((ROOT/PROFILE).read_bytes()),flush=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-5-t11-b-procedencia", GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-5-t11-b-procedencia/gate.py"], cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 676 históricos, C01 187/600/1, PRV01–PRV05 respuestas registradas, PRV06 pendiente; T11-B no ejecutado; B01–B05 y rendimiento abiertos",flush=True)

if __name__ == "__main__":
    main()
