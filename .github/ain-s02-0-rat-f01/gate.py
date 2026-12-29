"""Successor PQA: preserve historical checks and flatten the audit clone."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from replay import checkpoint, replay_audit

ROOT = Path(__file__).resolve().parents[2]
BASE = "3b28b808130d0dd5239f0b6138082c6e8c0b3903"
TREE = "0439be798a03b6890e380839c840525ee614b37d"
AUDIT = "d219f3bbfeb5580e4eebe5662f63c1147048bdd0"
MAIN = "0f024e3dd8a489d589397276338ea9222d0119c5"
D = ".github/ain-s02-0-rat-f01/"
DOC = "especificacion/ux/AIN-S02_0_RAT_F01.md"
AUTH = "continuidad/fuentes/AIN-S02-0-RAT-F01_RESPUESTA.md"
PROPOSAL = "continuidad/fuentes/AIN-S02-0-RAT-F01_PROPUESTA.md"
CLOSE = "continuidad/cierres/AIN-S02-0-RAT-F01.json"
PLAN = "continuidad/planes/AIN-S02-0-RAT-F01.json"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
AUTH_TEXT = "Apruebo AIN-S02.0-RAT-F01, F01.1–F01.7. Corrige la infraestructura de regresión Windows mediante Diagnosing Bugs, TDD, Code Review, C01 y PQA-01. Preserva las 13 ratificaciones, B01–B05 y los 513 controles previstos. No inicies implementación, AIN-S04 ni AIN-04 ni fusiones el PR #9."
IDS = [f"F01.{i}" for i in range(1, 8)]
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {DOC, AUTH, PROPOSAL, CLOSE, PLAN, PROFILE, RECORD, D+"gate.py", D+"replay.py", D+"test_replay.py", D+"test_gate.py", D+"TDD.txt"}
spec = importlib.util.spec_from_file_location("historic", ROOT/".github/ain-s01-2-f03/gate.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
require, git = old.require, old.git


def sha(b):
    return hashlib.sha256(b).hexdigest()


def validate_diff(before, after):
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario F01")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "ruta protegida alterada")
    require(all(after[p][:2] == ("100644", "blob") for p in ADDED | MODIFIED), "modo F01")


def verify_authorization(data):
    require(data[AUTH] == (AUTH_TEXT+"\n").encode(), "literal F01")
    p = json.loads(data[PLAN])
    require(p["lote"] == "AIN-S02-0-RAT-F01" and p["ids_esperados"] == IDS and
            [d["id"] for d in p["decisiones"]] == IDS, "población F01")
    ref = {"ruta": AUTH, "sha256": sha(data[AUTH]), "desde": 1, "hasta": 1}
    c = json.loads(data[CLOSE])
    require(c["lote"] == p["lote"] and c["texto_respuesta"] == AUTH_TEXT and c["respuesta"] == ref,
            "respuesta F01")
    require(c["resultados"] == [{"id": i, "estado": "aprobacion_explicita", "evidencia": ref} for i in IDS],
            "autorización F01 incompleta")


def route(env, head):
    require(tuple(env.get(k) for k in ("GITHUB_EVENT_NAME", "GITHUB_REPOSITORY", "GITHUB_REF", "GITHUB_SHA")) ==
            ("push", "zeldslayer/AIN", "refs/heads/ain-s02/s02-0-rat", head), "ruta F01")


def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol RAT")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        route(os.environ, head)
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    validate_diff(before, after)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE, before, tmp) if mode == "entrada" else old.scan(ROOT, head, after, tmp)
        if mode == "salida":
            verify_authorization(data)
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT, "show", BASE+":INICIO_SIGUIENTE_CHAT.md")), "historia")
            expected = dict(base_commit=BASE, base_tree=TREE, added=sorted(ADDED), modified=sorted(MODIFIED),
                            hashes={p: sha(data[p]) for p in sorted((ADDED | MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE]) == expected, "perfil F01")
            rec = json.loads(data[RECORD])
            require(rec["base_commit"] == BASE and rec["base_tree"] == TREE and set(rec["cambios"]) == ADDED | MODIFIED,
                    "registro incompleto")
            for p, item in rec["cambios"].items():
                require(item["accion"] == ("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(), "acción")
            for axis in ("revision_estandares", "revision_especificacion"):
                require(rec[axis]["estado"] == "PASS" and rec[axis]["hallazgos_materiales_abiertos"] == [] and rec[axis]["evidencia"].strip(), "revisión abierta")
        old.c01(data, tmp, {"entrada": "90 lotes, 402 registros, 0 pendientes",
                            "salida": "91 lotes, 409 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.0-RAT-F01 "+mode, flush=True)


def run_suite(cwd, path, count, env):
    cmd = ("import unittest,sys; r=unittest.TextTestRunner(verbosity=2).run("
           f"unittest.defaultTestLoader.discover({path!r},pattern='test_*.py')); "
           f"sys.exit(0 if r.wasSuccessful() and r.testsRun=={count} and not r.skipped else 1)")
    subprocess.run([sys.executable, "-B", "-c", cmd], cwd=cwd, env=env, check=True)


def replay():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    rat_env = dict(env, GITHUB_EVENT_NAME="push", GITHUB_REPOSITORY="zeldslayer/AIN",
                   GITHUB_REF="refs/heads/ain-s02/s02-0-rat", GITHUB_SHA=BASE)
    audit_env = dict(env, GITHUB_EVENT_NAME="pull_request", GITHUB_REPOSITORY="zeldslayer/AIN",
                     GITHUB_HEAD_REF="ain-s02/s02-0-auditoria", GITHUB_BASE_REF="main",
                     S02_PR_BASE=MAIN, S02_PR_HEAD=AUDIT, GITHUB_SHA=AUDIT, GITHUB_REF="refs/pull/9/head")
    # Original RAT verify(), all original RAT tests, and original audit main().
    # Only the orchestration of the audit clone is replaced; historic bytes
    # and SHA are untouched. Both checkouts are direct siblings of ROOT.
    with checkpoint(ROOT, BASE, MAIN, rat_env) as rat:
        def rat_verify(mode):
            cmd = "import sys; sys.path.insert(0,'.github/ain-s02-0-rat'); import gate; gate.verify("+repr(mode)+")"
            subprocess.run([sys.executable, "-B", "-c", cmd], cwd=rat, env=rat_env, check=True)
        rat_verify("entrada")
        replay_audit(ROOT, AUDIT, MAIN, audit_env, [sys.executable, "-B", ".github/ain-s02-0/gate.py"])
        run_suite(rat, ".github/ain-s02-0-rat", 6, rat_env)
        rat_verify("salida")
    print("PASS: 507 históricos + 6 RAT (513), replay plano", flush=True)


def main():
    verify("entrada")
    replay()
    run_suite(ROOT, D, 5, os.environ)
    verify("salida")
    print("PASS: S02.0-RAT-F01; 513 preservados + 5 nuevos = 518; C01 91/409/0; sin implementación", flush=True)


if __name__ == "__main__":
    main()
