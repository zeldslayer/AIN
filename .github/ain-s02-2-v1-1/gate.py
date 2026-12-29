"""PQA S02.2 V1.1: preserve 532 controls, verify T01 and T02."""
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

BASE = "b1d3e389eed5294605bbd86e3a0c574ea6453a47"
TREE = "8c6a473df633a1d268b99f9301e20faa553c5f38"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v1-1/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = 'continuidad/planes/AIN-S02-2-V1-1.json'
SOURCE = 'continuidad/fuentes/AIN-S02-2-V1-1.md'
CLOSE = 'continuidad/cierres/AIN-S02-2-V1-1.json'
DOC = 'especificacion/ux/AIN-S02_2_V1_1.md'
MODIFIED = set([".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md","codigo/ain/catalog_v3.py"])
ADDED = set([".github/ain-s02-2-v1-1/REGISTRO_REVISION.json",".github/ain-s02-2-v1-1/TDD.txt",".github/ain-s02-2-v1-1/gate.py",".github/ain-s02-2-v1-1/profile.json","codigo/ain/dictionary_v11.py","codigo/tests/test_dictionary_v11.py","continuidad/cierres/AIN-S02-2-V1-1.json","continuidad/fuentes/AIN-S02-2-V1-1.md","continuidad/planes/AIN-S02-2-V1-1.json","especificacion/ux/AIN-S02_2_V1_1.md"])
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
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v1-1",head), "ruta V1.1")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "entrada":
            require(all(p not in data for p in (PLAN,CLOSE,SOURCE)), "autorización nueva ya presente")
        else:
            require(sha(data[SOURCE]) == AUTH_HASH, "literal sellado")
            ref = dict(ruta=SOURCE,sha256=AUTH_HASH,desde=1,hasta=1)
            p, c = json.loads(data[PLAN]), json.loads(data[CLOSE])
            ids = ["AIN-S02.2-V1.1"]
            require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población autorización")
            require(c["lote"] == p["lote"] and c["respuesta"] == ref, "lote/respuesta")
            require(c["texto_respuesta"] == data[SOURCE].decode("utf-8").strip(), "autorización literal")
            require(c["resultados"] == [dict(id=i,estado="aprobacion_explicita",evidencia=ref) for i in ids], "disposición")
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
        old.c01(data,tmp,{"entrada":"103 lotes, 448 registros, 0 pendientes","salida":"104 lotes, 449 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V1.1 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-f1-f2-plan-rat",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-f1-f2-plan-rat/gate.py"],cwd=historical,env=env,check=True)
        # Count from exact base; tests and fixtures are protected by inventory.
        count = subprocess.check_output([sys.executable,"-B","-c",
            "import unittest; print(unittest.defaultTestLoader.discover('tests').countTestCases())"],
            cwd=historical/"codigo",env=env,text=True).strip()
    require(int(count.splitlines()[-1]) == 123, "regresión producto base")
    expected = 125
    subprocess.run([sys.executable,"-B","-W","always::ResourceWarning","-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==int(sys.argv[1]) and not r.skipped and not r.expectedFailures else 1)",
        str(expected)],cwd=ROOT/"codigo",env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"),check=True)
    subprocess.run([sys.executable,"-B","-c",
        "import unittest,sys; sys.path.insert(0,'tests'); r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(['test_dictionary_v11.DictionaryV11Tests.test_t01_import_minimal_source_and_query_latest','test_dictionary_v11.DictionaryV11Tests.test_t02_reopen_exact_revision_and_preserve_asset_history'])); sys.exit(0 if r.wasSuccessful() and r.testsRun==2 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo",env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"),check=True)
    verify("salida")
    print("PASS: 532 históricos + 2 V1.1 = 534; C01 104/449/0; B01–B05 preservadas; sin V1.2, migración real ni fusión",flush=True)

AUTH_HASH = "61a1823e36e0c65a7218b29513d84924f46df9d65d6205fb750354cc42273394"

if __name__ == "__main__":
    main()
