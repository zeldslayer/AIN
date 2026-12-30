"""PQA S02.2 V4.1 IMPL: replay 603 historical controls."""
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

BASE = '391557963c006abb7c8aee802215e44d2073c756'
TREE = 'c6530652b3f1285f92f8b229a08dc174ded1dae4'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-1-impl/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V4-1-SEAM-RAT-CIERRE-AUT': ('AIN-S02.2-V4.1-SEAM-RAT-CIERRE', '**confirmar el PASS bilateral y formalizar el cierre de SI01–SI03 cuando finalicen ambos jobs.**', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-RAT-CIERRE-AUT.md', 'sha256': '1d1dae1e5488f66dc8b938574dab85064b235daac6995661c20a00af6f6d466e', 'desde': 1, 'hasta': 1}), 'AIN-S02-2-V4-1-IMPL-AUT': ('AIN-S02.2-V4.1-IMPL', 'Autorizo AIN-S02.2-V4.1-IMPL conforme a DP01, SI01–SI03 y T01–T02. Aplica TDD, Code Review, C01 y PQA-01 bilateral. Preserva los 603 controles y B01–B05. No migres la base real, inicies V4.2, S02.3 ni AIN-04 ni fusiones el PR #9.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-1-IMPL-AUT.md', 'sha256': 'e7a2eca03dd6adc912c9b7fb2fc73ef62b028b3fdfe07b9b507b828e7d5c7532', 'desde': 1, 'hasta': 1})}
DOC = 'especificacion/ux/AIN-S02_2_V4_1_IMPL.md'
BRANCH = 'ain-s02/s02-2-v4-1-impl'
MODIFIED = {'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/dictionary_v11.py', 'codigo/ain/dictionary_v31.py', '.github/workflows/ain-ci.yml'}
ADDED = {'codigo/ain/dictionary_propertiesc.py', '.github/ain-s02-2-v4-1-impl/TDD.txt', '.github/ain-s02-2-v4-1-impl/REGISTRO_REVISION.json', 'continuidad/fuentes/AIN-S02-2-V4-1-SEAM-RAT-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-1-IMPL-AUT.md', 'continuidad/cierres/AIN-S02-2-V4-1-IMPL-AUT.json', '.github/ain-s02-2-v4-1-impl/gate.py', 'continuidad/cierres/AIN-S02-2-V4-1-SEAM-RAT-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V4-1-SEAM-RAT-CIERRE-AUT.json', 'especificacion/ux/AIN-S02_2_V4_1_IMPL.md', 'codigo/tests/test_dictionary_v41.py', 'continuidad/planes/AIN-S02-2-V4-1-IMPL-AUT.json', '.github/ain-s02-2-v4-1-impl/profile.json'}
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
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.1 IMPL")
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
        old.c01(data,tmp,{"entrada":"159 lotes, 539 registros, 0 pendientes","salida":"161 lotes, 541 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.1 IMPL "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-1-seam-rat-cierre",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-1-seam-rat-cierre/gate.py"],
                       cwd=historical, env=env, check=True)
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==193 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromName("
        "'test_dictionary_v41.DictionaryV41Tests')); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==7 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 603 históricos + 7 V4.1 IMPL = 610; C01 161/541/0; T01–T02 candidatos; B01–B05 preservadas; sin V4.2, S02.3, AIN-04, migración real ni fusión",flush=True)

if __name__ == "__main__":
    main()
