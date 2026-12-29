"""PQA S02.2 V2.1: replay 552 controls and verify VT01–VT02."""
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

BASE = "9207d41852783ecaa057fd50fe351cf668ef6b26"
TREE = "b122f3e125d9feb9f367da90b362f860b1eff28b"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v2-1/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-1': '8f2de8b0e93d1de72d02e3a782420f75dcb3c81d693db5ba001fd46643323d16', 'WF-INFRA-01-F03-CIERRE-AUT': '66516c74ae0d36202b7a73acb4e6eee5040098e9b66c30c2f4b05971bb9f314b'}
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/catalog_v3.py', 'codigo/ain/dictionary_v11.py'])
ADDED = set(['.github/ain-s02-2-v2-1/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-1/TDD.txt', '.github/ain-s02-2-v2-1/gate.py', '.github/ain-s02-2-v2-1/profile.json', 'codigo/ain/dictionary_v21.py', 'codigo/tests/test_dictionary_v21.py', 'continuidad/cierres/AIN-S02-2-V2-1.json', 'continuidad/cierres/WF-INFRA-01-F03-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V2-1.md', 'continuidad/fuentes/WF-INFRA-01-F03-CIERRE-AUT.md', 'continuidad/planes/AIN-S02-2-V2-1.json', 'continuidad/planes/WF-INFRA-01-F03-CIERRE-AUT.json', 'especificacion/ux/AIN-S02_2_V2_1.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol F03")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-1",head), "ruta V2.1")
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
                ref = dict(ruta=source, sha256=digest, desde=1, hasta=1)
                p = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[f"continuidad/cierres/{lot}.json"])
                ids = ["AIN-S02.2-V2.1" if lot == "AIN-S02-2-V2-1" else "WF-INFRA-01-F03-CIERRE"]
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
        old.c01(data,tmp,{"entrada":"112 lotes, 474 registros, 0 pendientes","salida":"114 lotes, 476 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2.1 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/wf-infra-01/f03-python315",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/wf-infra-01-f03/gate.py"],
                       cwd=historical, env=env, check=True)
    # Historical controls run at their sealed SHAs. Current product is then
    # checked independently, including every legacy test and the two new ones.
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==137 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames("
        "['test_dictionary_v21.DictionaryV21Tests.test_vt01_register_and_reopen_snapshot',"
        "'test_dictionary_v21.DictionaryV21Tests.test_vt02_exact_context_axes_without_wildcards'])); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==2 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 552 históricos + 2 V2.1 = 554; C01 114/476/0; B01–B05 preservadas; sin V2.2, migración real ni fusión", flush=True)


if __name__ == "__main__":
    main()
