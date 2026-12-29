"""PQA S02.2 V1.3: preserve 537 controls, verify T06 through T08."""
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

BASE = "a62a1cdf5b914efb737dd295bca1b9ba42357718"
TREE = "b3f5f6424726f53ad44a6d3b66257a6b61208c41"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v1-3/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
PLAN = 'continuidad/planes/AIN-S02-2-V1-3.json'
SOURCE = 'continuidad/fuentes/AIN-S02-2-V1-3.md'
CLOSE = 'continuidad/cierres/AIN-S02-2-V1-3.json'
DOC = 'especificacion/ux/AIN-S02_2_V1_3.md'
MODIFIED = set([".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md","codigo/ain/dictionary_v11.py"])
ADDED = set([".github/ain-s02-2-v1-3/REGISTRO_REVISION.json",".github/ain-s02-2-v1-3/TDD.txt",".github/ain-s02-2-v1-3/gate.py",".github/ain-s02-2-v1-3/profile.json","codigo/tests/test_dictionary_v13.py","continuidad/cierres/AIN-S02-2-V1-3.json","continuidad/fuentes/AIN-S02-2-V1-3.md","continuidad/planes/AIN-S02-2-V1-3.json","especificacion/ux/AIN-S02_2_V1_3.md"])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V1.2")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v1-3",head), "ruta V1.3")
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
            ids = ["AIN-S02.2-V1.3"]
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
        old.c01(data,tmp,{"entrada":"105 lotes, 450 registros, 0 pendientes","salida":"106 lotes, 451 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V1.3 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/ain-s02/s02-2-v1-2",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-2-v1-2/gate.py"],cwd=historical,env=env,check=True)
        # Count from exact base; tests and fixtures are protected by inventory.
        count = subprocess.check_output([sys.executable,"-B","-c",
            "import unittest; print(unittest.defaultTestLoader.discover('tests').countTestCases())"],
            cwd=historical/"codigo",env=env,text=True).strip()
    require(int(count.splitlines()[-1]) == 128, "regresión producto base")
    expected = 131
    subprocess.run([sys.executable,"-B","-W","always::ResourceWarning","-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==int(sys.argv[1]) and not r.skipped and not r.expectedFailures else 1)",
        str(expected)],cwd=ROOT/"codigo",env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"),check=True)
    subprocess.run([sys.executable,"-B","-c",
        "import unittest,sys; sys.path.insert(0,'tests'); r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(['test_dictionary_v13.DictionaryV13Tests.test_t06_exact_entity_case_unicode_and_duplicate_options','test_dictionary_v13.DictionaryV13Tests.test_t07_flag_and_conflicts_preserve_prior_definition','test_dictionary_v13.DictionaryV13Tests.test_t08_explicit_missing_empty_and_exact_revision_snapshots'])); sys.exit(0 if r.wasSuccessful() and r.testsRun==3 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo",env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"),check=True)
    verify("salida")
    print("PASS: 537 históricos + 3 V1.3 = 540; C01 106/451/0; B01–B05 preservadas; sin V1.4, migración real ni fusión",flush=True)

AUTH_HASH = "21d90648e5fc1214c01506108058e5149034d0dac1c73f637053083ce48919b3"

if __name__ == "__main__":
    main()
