"""PQA S02.2 V2.4: replay 560 controls and verify VT09–VT10."""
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

BASE = "27e8c9f807d5c4d2fc12c4a0e303351d95d10cb9"
TREE = "1401f15bffb8b234be899756c10f50ac6c5b3a36"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v2-4/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-3-CIERRE-AUT': '22eccf5a1b2796925c8d9fc0da5fc6b29e798fb3c9bca828fcc130e3b49ced96', 'AIN-S02-2-V2-4': '0f5d70db162fe1311bf5fc2a526d133c04870f086978a86b59d7bb6a5ca67991'}
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v2-4/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-4/TDD.txt', '.github/ain-s02-2-v2-4/gate.py', '.github/ain-s02-2-v2-4/profile.json', 'codigo/tests/test_dictionary_v24.py', 'continuidad/cierres/AIN-S02-2-V2-3-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-4.json', 'continuidad/fuentes/AIN-S02-2-V2-3-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-4.md', 'continuidad/planes/AIN-S02-2-V2-3-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V2-4.json', 'especificacion/ux/AIN-S02_2_V2_4.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V2.3")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-4",head), "ruta V2.4")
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
                ids = ["AIN-S02.2-V2.3-CIERRE" if lot == "AIN-S02-2-V2-3-CIERRE-AUT" else "AIN-S02.2-V2.4"]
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
        old.c01(data,tmp,{"entrada":"117 lotes, 479 registros, 0 pendientes","salida":"119 lotes, 481 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2.4 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-3",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-3/gate.py"],
                       cwd=historical, env=env, check=True)
    # Historical controls run at their sealed SHAs. Current product is then
    # checked independently, including every legacy test and the two new ones.
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==145 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames("
        "['test_dictionary_v24.DictionaryV24Tests.test_vt09_claim_batch_rollback_reopen_and_retry', 'test_dictionary_v24.DictionaryV24Tests.test_vt10_explicit_fixture_migration_and_interleaved_legacy_integrity'])); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==2 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 560 históricos + 2 V2.4 = 562; C01 119/481/0; B01–B05 preservadas; sin V2-CIERRE, V3, migración real ni fusión", flush=True)


if __name__ == "__main__":
    main()
