"""PQA S02.2 V3.5: replay certified 592 and validate atomicity/integration."""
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

BASE = '23faf49d7923ee5a1821ac0bfa265d4a050c7e85'
TREE = 'a895253663517b1607ce186a59bcf5ad4a40fb89'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v3-5/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V3-4-F01-CIERRE-AUT': ('AIN-S02.2-V3.4-F01-CIERRE', '## **Siguiente etapa**\n\n**AIN-S02.2-V3.4-F01-CIERRE — Confirmación bilateral de los 592 controles, conciliación definitiva de C01 (145/517/0) y formalización del cierre de H01 y T08–T10.**', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-4-F01-CIERRE-AUT.md', 'sha256': '270092fd01dd96079a20237e763a5839decd2beaddd6d05f7052d41ce081b973', 'desde': 1, 'hasta': 3}), 'AIN-S02-2-V3-5-AUT': ('AIN-S02.2-V3.5', 'Autorizo AIN-S02.2-V3.5 conforme a T11–T12 y DP01–DP07. Aplica TDD, Code Review, C01, regresión integral y PQA-01 bilateral. Preserva los 592 controles y B01–B05. No migres la base real, inicies S02.3 ni AIN-04 ni fusiones el PR #9.', {'ruta': 'continuidad/fuentes/AIN-S02-2-V3-5-AUT.md', 'sha256': '493e84ed0eac8ae6af095f71cea6a9439189c771bd97a929c1c5adcb682201fb', 'desde': 1, 'hasta': 1})}
DOC = 'especificacion/ux/AIN-S02_2_V3_5.md'
BRANCH = 'ain-s02/s02-2-v3-5'
MODIFIED = {'.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'}
ADDED = {'especificacion/ux/AIN-S02_2_V3_5.md', '.github/ain-s02-2-v3-5/gate.py', 'continuidad/fuentes/AIN-S02-2-V3-5-AUT.md', 'continuidad/planes/AIN-S02-2-V3-5-AUT.json', '.github/ain-s02-2-v3-5/TDD.txt', '.github/ain-s02-2-v3-5/REGISTRO_REVISION.json', 'codigo/tests/test_dictionary_v35.py', 'continuidad/planes/AIN-S02-2-V3-4-F01-CIERRE-AUT.json', '.github/ain-s02-2-v3-5/profile.json', 'continuidad/cierres/AIN-S02-2-V3-5-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-4-F01-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V3-4-F01-CIERRE-AUT.md'}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol F01 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V3.5")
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
        old.c01(data,tmp,{"entrada":"145 lotes, 517 registros, 0 pendientes","salida":"147 lotes, 519 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V3.5 "+mode,flush=True)


def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v3-4-f01", GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v3-4-f01/gate.py"],
                       cwd=historical, env=env, check=True)
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==180 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromName('test_dictionary_v35.DictionaryV35Tests')); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==5 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 592 históricos + 5 V3.5 = 597; C01 147/519/0; T11–T12 candidatos; B01–B05 preservadas; sin V4, S02.3, AIN-04, migración real ni fusión",flush=True)

if __name__ == "__main__":
    main()
