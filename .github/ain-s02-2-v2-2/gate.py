"""PQA S02.2 V2.2: replay 554 controls and verify VT03–VT05."""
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

BASE = "56a27868fa8f35de4a14b5d7cce66a614975fd8f"
TREE = "b1f51307021b7129d7c829fe70d0b6a7ce8cd484"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v2-2/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-2': '97d05c6915118bd0ab2e0dc6748b41a40a947d23f4788adbb2d5e5ea16e240f1'}
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/dictionary_v21.py'])
ADDED = set(['.github/ain-s02-2-v2-2/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-2/TDD.txt', '.github/ain-s02-2-v2-2/gate.py', '.github/ain-s02-2-v2-2/profile.json', 'codigo/tests/test_dictionary_v22.py', 'continuidad/cierres/AIN-S02-2-V2-2.json', 'continuidad/fuentes/AIN-S02-2-V2-2.md', 'continuidad/planes/AIN-S02-2-V2-2.json', 'especificacion/ux/AIN-S02_2_V2_2.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V2.1")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-2",head), "ruta V2.2")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "salida":
            for lot, digest in LOTS.items():
                source = f"continuidad/fuentes/{lot}.md"
                require(sha(data[source]) == digest, "literal sellado")
                ref = dict(ruta=source, sha256=digest, desde=1, hasta=2)
                p = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[f"continuidad/cierres/{lot}.json"])
                ids = ["AIN-S02.2-V2.2"]
                require(p["ids_esperados"] == ids and [d["id"] for d in p["decisiones"]] == ids, "población")
                require(c["lote"] == p["lote"] == lot and c["respuesta"] == ref, "lote/respuesta")
                require(c["texto_respuesta"] == data[source].decode("utf-8").rstrip("\n"), "literal")
                require(c["resultados"] == [dict(id=i, estado="aprobacion_explicita", evidencia=ref) for i in ids], "disposición")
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
        old.c01(data,tmp,{"entrada":"114 lotes, 476 registros, 0 pendientes","salida":"115 lotes, 477 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2.2 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-1",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-1/gate.py"],
                       cwd=historical, env=env, check=True)
    # Historical controls run at their sealed SHAs. Current product is then
    # checked independently, including every legacy test and the three new ones.
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==140 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames("
        "['test_dictionary_v22.DictionaryV22Tests.test_vt03_typed_lexemes_and_distinct_null_states_reopen', 'test_dictionary_v22.DictionaryV22Tests.test_vt04_independent_axes_and_explicit_support_without_conversion', 'test_dictionary_v22.DictionaryV22Tests.test_vt05_contradictions_rejected_without_partial_revision'])); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==3 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 554 históricos + 3 V2.2 = 557; C01 115/477/0; B01–B05 preservadas; sin V2.3, migración real ni fusión", flush=True)


if __name__ == "__main__":
    main()
