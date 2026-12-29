"""PQA F03: exact historical replay plus narrowly scoped CI policy."""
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

BASE = "5c5e427c07b7d41b655c1d190aeb734004128e07"
TREE = "89c5911576bedcb472f8082881da936931bfe473"
MAIN = previous.MAIN
D = ".github/wf-infra-01-f03/"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
AUTH = "continuidad/fuentes/WF-INFRA-01-F03-EXEC_RESPUESTA.md"
PROPOSAL = "continuidad/fuentes/WF-INFRA-01-F03-EXEC_PROPUESTA.md"
PLAN = "continuidad/planes/WF-INFRA-01-F03-EXEC.json"
CLOSE = "continuidad/cierres/WF-INFRA-01-F03-EXEC.json"
DOC = "especificacion/ux/WF-INFRA-01-F03-EXEC.md"
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = {AUTH, PROPOSAL, PLAN, CLOSE, DOC, PROFILE, RECORD, D+"gate.py",
         D+"test_policy.py", D+"runtime.py", D+"TDD.txt"}
old = previous.old
require, git = old.require, old.git
IDS = [f"F03.{i}" for i in range(1, 8)]
AUTH_TEXT = "Autorizo WF-INFRA-01-F03, F03.1–F03.7. Actualiza Python a 3.15.3 y pip a 26.3.1. Aplica TDD, Code Review, C01, regresión integral y PQA-01 bilateral. Preserva los 548 controles, B01–B05, los workflows históricos y las protecciones de main. No inicies V2.1 ni AIN-04 ni fusiones el PR #9."


def sha(b):
    return hashlib.sha256(b).hexdigest()


def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol F03")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/wf-infra-01/f03-python315",head), "ruta F03")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario F03")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    print("Inventario workflows: " + ", ".join(sorted(p for p in before if p.startswith(".github/workflows/"))), flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        if mode == "salida":
            require(data[AUTH] == (AUTH_TEXT+"\n").encode(), "literal F03")
            ref = dict(ruta=AUTH,sha256=sha(data[AUTH]),desde=1,hasta=1)
            p, c = json.loads(data[PLAN]), json.loads(data[CLOSE])
            require(p["ids_esperados"] == IDS and [d["id"] for d in p["decisiones"]] == IDS, "población")
            require(c["lote"] == p["lote"] and c["respuesta"] == ref and c["texto_respuesta"] == AUTH_TEXT, "respuesta")
            require(c["resultados"] == [dict(id=i,estado="aprobacion_explicita",evidencia=ref) for i in IDS], "disposición")
            original = data[DOC].decode("utf-8")
            rows = [line for line in original.splitlines() if line.startswith("| F03.")]
            require(data[PROPOSAL].decode("utf-8").splitlines() == rows and len(rows) == 7, "plan literal")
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
        old.c01(data,tmp,{"entrada":"111 lotes, 467 registros, 0 pendientes","salida":"112 lotes, 474 registros, 0 pendientes"}[mode])
    print("PASS: PQA WF-INFRA-01-F03 "+mode,flush=True)


def main():
    verify("entrada")
    from runtime import report
    report()
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
               GITHUB_REF="refs/heads/wf-infra-01/f02-node24",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/wf-infra-01-f02/gate.py"],cwd=historical,env=env,check=True)
    previous.run_suite(ROOT,D,4,os.environ)
    verify("salida")
    print("PASS: 548 históricos + 4 F03 = 552; C01 112/474/0; B01–B05 preservadas; sin V2.1 ni fusión; verificar avisos en logs finales y reserva C01-PROSPECTIVO antes de cierre",flush=True)


if __name__ == "__main__":
    main()
