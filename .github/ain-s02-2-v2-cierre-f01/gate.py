"""PQA S02.2 V2 CIERRE F01: replay 562 controls and verify H01."""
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

BASE = "443c504154f81f6415f16bea87b1b3c2bc1036ab"
TREE = "6f0e00448efe3761f7dab566544e3992c8a298f3"
MAIN = previous.MAIN
D = ".github/ain-s02-2-v2-cierre-f01/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-4-CIERRE-AUT': ('386748f883be87cdaf1c2377673718f6f326d5dd46e945b728decf9f617f0098', 'AIN-S02.2-V2.4-CIERRE', 2), 'AIN-S02-2-V2-CIERRE-AUT': ('2936b20cd784447691907412add8044fe2d4844cdd794bac23ecdcfc706f8907', 'AIN-S02.2-V2-CIERRE', 1), 'AIN-S02-2-V2-CIERRE-F01': ('6fd16c907d46b35a9f164a012cb7119184f534b8ebb311afdc22efa668e858ee', 'AIN-S02.2-V2-CIERRE-F01', 2)}
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/dictionary_v21.py'])
ADDED = set(['.github/ain-s02-2-v2-cierre-f01/REGISTRO_REVISION.json', '.github/ain-s02-2-v2-cierre-f01/TDD.txt', '.github/ain-s02-2-v2-cierre-f01/gate.py', '.github/ain-s02-2-v2-cierre-f01/profile.json', 'codigo/tests/test_dictionary_v2_cierre_f01.py', 'continuidad/cierres/AIN-S02-2-V2-4-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-F01.json', 'continuidad/fuentes/AIN-S02-2-V2-4-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F01.md', 'continuidad/planes/AIN-S02-2-V2-4-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V2-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V2-CIERRE-F01.json', 'especificacion/ux/AIN-S02_2_V2_CIERRE_F01.md'])
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V2.4")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-v2-cierre-f01",head), "ruta V2 CIERRE F01")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "salida":
            for lot, (digest, ident, end) in LOTS.items():
                source = f"continuidad/fuentes/{lot}.md"
                require(sha(data[source]) == digest, "literal sellado")
                ref = dict(ruta=source, sha256=digest, desde=1, hasta=end)
                p = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[f"continuidad/cierres/{lot}.json"])
                ids = [ident]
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
        old.c01(data,tmp,{"entrada":"119 lotes, 481 registros, 0 pendientes","salida":"122 lotes, 484 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V2 CIERRE F01 "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-4",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-4/gate.py"],
                       cwd=historical, env=env, check=True)
    # Historical controls run at their sealed SHAs. Current product is then
    # checked independently, including every legacy test and the new H01 test.
    subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
        "import unittest,sys; s=unittest.defaultTestLoader.discover('tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(s); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==146 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    subprocess.run([sys.executable, "-B", "-c",
        "import unittest,sys; sys.path.insert(0,'tests'); "
        "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames("
        "['test_dictionary_v2_cierre_f01.DictionaryV2CierreF01Tests.test_h01_nonexistent_positive_revision_outside_sqlite_range'])); "
        "sys.exit(0 if r.wasSuccessful() and r.testsRun==1 and not r.skipped and not r.expectedFailures else 1)"],
        cwd=ROOT/"codigo", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), check=True)
    verify("salida")
    print("PASS: 562 históricos + 1 H01 = 563; C01 122/484/0; B01–B05 preservadas; sin V2-CIERRE definitivo, V3, migración real ni fusión", flush=True)


if __name__ == "__main__":
    main()
