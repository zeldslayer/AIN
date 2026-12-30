"""PQA S02.2 V3 CIERRE F01: replay certified 597 and validate H02."""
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

BASE = '6ddabc857cb6a6b269d1b96222577049fe2136f6'
TREE = 'c05ba45ec1048cbbf6b15559b38c84e47b9b1ae3'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v3-cierre-f01/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V3-5-CIERRE-AUT': ('AIN-S02.2-V3.5-CIERRE', 'Continúa AIN-S02.2-V3.5-CIERRE. Verifica el PASS bilateral de los 597 controles, concilia C01 (147/519/0) y formaliza el cierre de T11–T12. Preserva B01–B05. No inicies S02.3 ni AIN-04 ni fusiones el PR #9.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-5-CIERRE-AUT.md', 'sha256': '181f527aeb126168b93091e40beada47084ffda2deddd3ce5f3bf909e39826cf', 'desde': 1, 'hasta': 1}), 'AIN-S02-2-V3-CIERRE-AUT': ('AIN-S02.2-V3-CIERRE', 'Autorizo AIN-S02.2-V3-CIERRE. Ejecuta la auditoría integral de T01–T12 y DP01–DP07, verifica los 597 controles, concilia H01 y C01 y formaliza el cierre de V3 si procede. Preserva B01–B05. No inicies V4, S02.3 ni AIN-04 ni fusiones el PR #9.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-CIERRE-AUT.md', 'sha256': '093ee38b1cf719ff336f94dcc1ab22f1b57ac77d88100f6c75249cdbe77a08b7', 'desde': 1, 'hasta': 1}), 'AIN-S02-2-V3-CIERRE-F01-AUT': ('AIN-S02.2-V3-CIERRE-F01', '## **Siguiente etapa propuesta**\n\n**AIN-S02.2-V3-CIERRE-F01 — Corrección del hallazgo H02.**', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-CIERRE-F01-AUT.md', 'sha256': '0e80172239e4c40bb03c53b9a139de6b8114620420104468f225f5005e0ba3e5', 'desde': 1, 'hasta': 3})}
DOC = 'especificacion/ux/AIN-S02_2_V3_CIERRE_F01.md'
BRANCH = 'ain-s02/s02-2-v3-cierre-f01'
MODIFIED = {'.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/dictionary_v31.py'}
ADDED = {'.github/ain-s02-2-v3-cierre-f01/REGISTRO_REVISION.json', '.github/ain-s02-2-v3-cierre-f01/TDD.txt', '.github/ain-s02-2-v3-cierre-f01/gate.py', '.github/ain-s02-2-v3-cierre-f01/profile.json', 'codigo/tests/test_dictionary_v3_cierre_f01.py', 'continuidad/cierres/AIN-S02-2-V3-5-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-CIERRE-F01-AUT.json', 'continuidad/fuentes/AIN-S02-2-V3-5-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-5-CIERRE-CONFIRMACION.md', 'continuidad/fuentes/AIN-S02-2-V3-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-CIERRE-F01-AUT.md', 'continuidad/planes/AIN-S02-2-V3-5-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V3-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V3-CIERRE-F01-AUT.json', 'especificacion/ux/AIN-S02_2_V3_CIERRE_F01.md'}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V3.5 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V3 cierre F01")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        for lot, (ident, auth, ref) in LOTS.items():
            close_path = f"continuidad/cierres/{lot}.json"
            source = ref["ruta"]
            if mode == "entrada":
                require(close_path not in data and source not in data, "autorización prematura")
            else:
                require(data[source] == (auth+"\n").encode("utf-8") and sha(data[source]) == ref["sha256"], "literal AUT")
                plan = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[close_path])
                require(plan["lote"] == c["lote"] == lot and plan["ids_esperados"] == [ident], "población AUT")
                require(plan["decisiones"] == [dict(id=ident, referencia=DOC, forma="ratificacion", pregunta=ref, ancla=ident)], "anclaje AUT")
                require(c["respuesta"] == ref and c["texto_respuesta"] == auth, "respuesta C01")
                require(c["resultados"] == [dict(id=ident, estado="aprobacion_explicita", evidencia=ref)], "disposición")
        if mode == "salida":
            require(data['continuidad/fuentes/AIN-S02-2-V3-5-CIERRE-CONFIRMACION.md'] == "Confirma el PASS bilateral y continua\n".encode("utf-8"), "confirmación literal V3.5")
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
        old.c01(data,tmp,{"entrada":"147 lotes, 519 registros, 0 pendientes","salida":"150 lotes, 522 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V3 CIERRE F01 "+mode,flush=True)


def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v3-5", GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v3-5/gate.py"],
                       cwd=historical, env=env, check=True)
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==186 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromName('test_dictionary_v3_cierre_f01.DictionaryV3CloseF01Tests')); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==6 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 597 históricos + 6 H02 = 603; C01 150/522/0; H02 candidato; B01–B05 preservadas; sin V4, S02.3, AIN-04, migración real ni fusión",flush=True)

if __name__ == "__main__":
    main()
