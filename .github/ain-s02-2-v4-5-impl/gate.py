"""PQA S02.2 V4.5 IMPL: replay 657 historical controls."""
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

BASE = 'f046196d10ce9b3526291d245de001a108169aa1'
TREE = '237ddea6f4750f157165c65310bdfd1a201e48b9'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5-impl/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
DOC = 'especificacion/ux/AIN-S02_2_V4_5_IMPL.md'
BRANCH = 'ain-s02/s02-2-v4-5-impl'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md', 'codigo/ain/catalog_v3.py', 'codigo/ain/dictionary_v11.py', 'codigo/ain/dictionary_v21.py', 'codigo/ain/dictionary_v31.py'])
ADDED = set(['.github/ain-s02-2-v4-5-impl/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-5-impl/TDD.txt', '.github/ain-s02-2-v4-5-impl/gate.py', '.github/ain-s02-2-v4-5-impl/profile.json', 'codigo/ain/dictionary_reconciliation.py', 'codigo/tests/test_dictionary_v45.py', 'continuidad/fuentes/AIN-S02-2-V4-5-IMPL-AUT.md', 'continuidad/planes/AIN-S02-2-V4-5-IMPL-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-IMPL-AUT.json', 'especificacion/ux/AIN-S02_2_V4_5_IMPL.md'])
LOTS = {'AIN-S02-2-V4-5-IMPL-AUT': ('AIN-S02.2-V4.5-IMPL', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-IMPL-AUT.md', 'desde': 1, 'hasta': 1, 'sha256': '0ac840bd945235893bb517a1769ffcdb05029c47ce11e9b9e69e5900db0d2df1'})}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol F04 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.5 IMPL")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        for lot, (ident, ref) in LOTS.items():
            plan_path = f'continuidad/planes/{lot}.json'
            close_path = f'continuidad/cierres/{lot}.json'
            if mode == "entrada":
                require(not any(p in data for p in (ref["ruta"], plan_path, close_path)), "C01 prematuro")
                continue
            require(sha(data[ref["ruta"]]) == ref["sha256"], "mandato")
            answer = data[ref["ruta"]].decode().rstrip("\n")
            plan = json.loads(data[plan_path])
            closed = json.loads(data[close_path])
            require(plan["lote"] == closed["lote"] == lot and plan["ids_esperados"] == [ident], "lote")
            require(plan["decisiones"] == [dict(id=ident, forma="ratificacion", referencia="especificacion/ux/AIN-S02_2_V4_5_RAT_CIERRE.md",
                    ancla=ident, pregunta=ref)] and ident in answer, "ancla")
            require(closed["respuesta"] == ref and closed["texto_respuesta"] == answer, "literal")
            require(closed["resultados"] == [dict(id=ident, estado="aprobacion_explicita", evidencia=ref)], "disposición")
        if mode == "salida":
            doc = data[DOC].decode()
            require(all(t in doc for t in (ident,"T09","T10","T11","B01","B02","B03","B04","B05")), "alcance")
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
        old.c01(data,tmp,{"entrada":"179 lotes, 588 registros, 0 pendientes","salida":"180 lotes, 589 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.5 IMPL "+mode,flush=True)

def main():
    verify("entrada")
    print("V4.5 synthetic-only evidence",sys.version,sys.platform,
          git(ROOT,"rev-parse","HEAD").decode().strip(),
          "profile SHA256:",sha((ROOT/PROFILE).read_bytes()),flush=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/wf-infra-01/f04-windows-timeout",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/wf-infra-01-f04/gate.py"],
                       cwd=historical, env=env, check=True)
    for pattern, count in (("test*.py", 258), ("test_dictionary_v45.py", 19)):
        subprocess.run([sys.executable, "-B", "-W", "always::ResourceWarning", "-c",
            "import unittest,sys; "
            f"s=unittest.defaultTestLoader.discover('tests', pattern={pattern!r}); "
            "r=unittest.TextTestRunner(verbosity=2).run(s); "
            f"sys.exit(0 if r.wasSuccessful() and r.testsRun=={count} and not r.skipped and not r.expectedFailures else 1)"],
            cwd=ROOT/"codigo", check=True)
    verify("salida")
    print("PASS: 657 históricos + 19 V4.5 = 676, C01 180/589/0, T09–T10 y ensayo sintético T11, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
