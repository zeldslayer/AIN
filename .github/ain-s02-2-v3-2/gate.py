"""PQA S02.2 V3.2: replay 575 historical controls."""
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

BASE = '7786a9ce48a4552e236a024f4ff4322345b0590d'
TREE = '22685877019b8753d7fa8cac113aed7a788891c3'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v3-2/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V3-1-IMPL-CIERRE-AUT': ('AIN-S02.2-V3.1-IMPL-CIERRE', '## **Siguiente etapa**\n\n**AIN-S02.2-V3.1-IMPL-CIERRE — Confirmación bilateral de los 575 controles, conciliación definitiva de C01 (138/510/0) y formalización del cierre de T01–T02.**', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-1-IMPL-CIERRE-AUT.md', 'sha256': '01de4de5547b5f09e1c050052177ab36538e64f456aeb3c40b498f814920e4a1', 'desde': 1, 'hasta': 3}), 'AIN-S02-2-V3-2-AUT': ('AIN-S02.2-V3.2', 'Autorizo AIN-S02.2-V3.2 conforme a T03–T05 y DP01–DP07. Aplica TDD, Code Review, C01, regresión integral y PQA-01 bilateral. Preserva los 575 controles y B01–B05. No inicies V3.3, S02.3 ni AIN-04 ni fusiones el PR #9.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-2-AUT.md', 'sha256': 'fba0d0114dea6bd1f27252b5f8c7988e1cc0191c584e9392929dd8d034e93a7c', 'desde': 1, 'hasta': 1})}
DOC = 'especificacion/ux/AIN-S02_2_V3_2.md'
BRANCH = 'ain-s02/s02-2-v3-2'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/dictionary_v11.py', 'codigo/ain/dictionary_v31.py'])
ADDED = set(['.github/ain-s02-2-v3-2/REGISTRO_REVISION.json', '.github/ain-s02-2-v3-2/TDD.txt', '.github/ain-s02-2-v3-2/gate.py', '.github/ain-s02-2-v3-2/profile.json', 'codigo/tests/test_dictionary_v32.py', 'continuidad/cierres/AIN-S02-2-V3-1-IMPL-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-2-AUT.json', 'continuidad/fuentes/AIN-S02-2-V3-1-IMPL-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-2-AUT.md', 'continuidad/planes/AIN-S02-2-V3-1-IMPL-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V3-2-AUT.json', 'especificacion/ux/AIN-S02_2_V3_2.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol RAT CIERRE")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V3.2")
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
        old.c01(data,tmp,{"entrada":"138 lotes, 510 registros, 0 pendientes","salida":"140 lotes, 512 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V3.2 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v3-1-impl",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v3-1-impl/gate.py"],
                       cwd=historical, env=env, check=True)
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==164 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromName("
        "'test_dictionary_v32.DictionaryV32Tests')); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==6 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 575 históricos + 6 V3.2 = 581; C01 140/512/0; T03–T05 candidatos; B01–B05 preservadas; sin V3.3, S02.3, AIN-04, migración real ni fusión",flush=True)

if __name__ == "__main__":
    main()
