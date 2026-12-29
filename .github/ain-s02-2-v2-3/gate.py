"""PQA S02.2 V2.3: replay 557 controls and verify VT06–VT08."""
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

BASE = "18e4db6b91c0f78888ba28529774729233e04104"
TREE = "d505b55742e159d7bbf164ee5086abe7bb20c377"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v2-3/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-2-CIERRE-AUT': 'f1fea4d5b76cbd5aefcad954721b33857129477af4ef288e06c0225330cddeee', 'AIN-S02-2-V2-3': 'ad7700283b624f1764515c72b3d0f3fd5c158892b3e8f3ad127070f18fd39142'}
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/dictionary_v21.py'])
ADDED = set(['.github/ain-s02-2-v2-3/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-3/TDD.txt', '.github/ain-s02-2-v2-3/gate.py', '.github/ain-s02-2-v2-3/profile.json', 'codigo/tests/test_dictionary_v23.py', 'continuidad/cierres/AIN-S02-2-V2-2-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-3.json', 'continuidad/fuentes/AIN-S02-2-V2-2-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-3.md', 'continuidad/planes/AIN-S02-2-V2-2-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V2-3.json', 'especificacion/ux/AIN-S02_2_V2_3.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V2.2")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-3",head), "ruta V2.3")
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
                ids = ["AIN-S02.2-V2.2-CIERRE" if lot == "AIN-S02-2-V2-2-CIERRE-AUT" else "AIN-S02.2-V2.3"]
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
        old.c01(data,tmp,{"entrada":"115 lotes, 477 registros, 0 pendientes","salida":"117 lotes, 479 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2.3 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-2",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-2/gate.py"],
                       cwd=historical, env=env, check=True)
    # Historical controls run at their sealed SHAs. Current product is then
    # checked independently, including every legacy test and the three new ones.
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==143 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames("
        "['test_dictionary_v23.DictionaryV23Tests.test_vt06_exact_locators_order_reason_and_original_bytes', 'test_dictionary_v23.DictionaryV23Tests.test_vt07_invalid_evidence_rejects_entire_lot', 'test_dictionary_v23.DictionaryV23Tests.test_vt08_multiple_claims_survive_interleaved_source_and_reopen'])); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==3 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 557 históricos + 3 V2.3 = 560; C01 117/479/0; B01–B05 preservadas; sin V2.4, migración real ni fusión", flush=True)


if __name__ == "__main__":
    main()
