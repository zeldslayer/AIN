"""PQA S02.2 V4.4 DOC: replay 639 historical controls."""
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

BASE = 'cd6aa5136ab1820c90f308660e8a460264dd24e1'
TREE = 'f960a747a44168a134ba74d648bd40f54257d4d0'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-4/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-4-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_4.md'
BRANCH = 'ain-s02/s02-2-v4-4'
MODIFIED = set([".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"])
ADDED = set(["continuidad/fuentes/AIN-S02-2-V4-3-IMPL-CIERRE-CONF.md",".github/ain-s02-2-v4-4/REGISTRO_REVISION.json",".github/ain-s02-2-v4-4/gate.py",".github/ain-s02-2-v4-4/profile.json","continuidad/cierres/AIN-S02-2-V4-3-IMPL-CIERRE-AUT.json","continuidad/cierres/AIN-S02-2-V4-4-AUT.json","continuidad/fuentes/AIN-S02-2-V4-3-IMPL-CIERRE-AUT.md","continuidad/fuentes/AIN-S02-2-V4-4-AUT.md","continuidad/fuentes/AIN-S02-2-V4-4-R1.md","continuidad/planes/AIN-S02-2-V4-3-IMPL-CIERRE-AUT.json","continuidad/planes/AIN-S02-2-V4-4-AUT.json","continuidad/planes/AIN-S02-2-V4-4-R1.json","especificacion/ux/AIN-S02_2_V4_4.md"])
AUTH = {"AIN-S02-2-V4-3-IMPL-CIERRE-AUT":["AIN-S02.2-V4.3-IMPL-CIERRE","aprobacion_contextual",{"ruta":"continuidad/fuentes/AIN-S02-2-V4-3-IMPL-CIERRE-AUT.md","sha256":"0cca697470ef8a98da1e13f217997b5d65df60e6ec9e3f850070c4ef088e629a","desde":1,"hasta":2}],"AIN-S02-2-V4-4-AUT":["AIN-S02.2-V4.4","aprobacion_explicita",{"ruta":"continuidad/fuentes/AIN-S02-2-V4-4-AUT.md","sha256":"fd86524de927c89b47616347a3c6ba1f2f9771f68338de48537af59ab53cb57e","desde":1,"hasta":1}]}
IDS = ["A01","A02","A03","A04","A05","A06","A07"]
QUESTIONS = {"ruta":"continuidad/fuentes/AIN-S02-2-V4-4-R1.md","sha256":"88cc2a0d440acb0d95915334664f02e266e83ea218bb46c5a8f597208fa7c4ec","desde":1,"hasta":8}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.3 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.4 DOC")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        require(f"continuidad/cierres/{LOT}.json" not in data, "cierre prematuro")
        if mode == "salida":
            doc = data[DOC].decode()
            for lot, (ident, status, ref) in AUTH.items():
                plan = json.loads(data[f"continuidad/planes/{lot}.json"])
                closed = json.loads(data[f"continuidad/cierres/{lot}.json"])
                source = data[ref["ruta"]]
                require(sha(source) == ref["sha256"] and ident in source.decode() and ident in doc, "mandato")
                require(plan["lote"] == closed["lote"] == lot and plan["ids_esperados"] == [ident], "lote")
                require(plan["decisiones"] == [dict(id=ident, forma="ratificacion", referencia=DOC,
                        ancla=ident, pregunta=ref)], "ancla")
                require(closed["respuesta"] == ref and closed["texto_respuesta"] == source.decode().rstrip("\n"), "literal")
                if status == "aprobacion_contextual":
                    conf = closed["confirmacion_asistente"]
                    require(conf == {"ruta":"continuidad/fuentes/AIN-S02-2-V4-3-IMPL-CIERRE-CONF.md","sha256":"dd61b0a6ca520dc882d323fb55481ff7e6497f28a8a8987d3dba2b6ecb2fc54c","desde":3,"hasta":3} and sha(data[conf["ruta"]]) == conf["sha256"], "acta de confirmación")
                require(closed["resultados"] == [dict(id=ident, estado=status, evidencia=ref)], "disposición")
            q = data[QUESTIONS["ruta"]]
            require(sha(q) == QUESTIONS["sha256"] and q.decode() in doc, "preguntas")
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(plan["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(plan["decisiones"] == [dict(id=x, referencia=DOC, forma="pregunta_individual",
                    pregunta=dict(QUESTIONS, desde=i, hasta=i), ancla=x) for i,x in enumerate(IDS, 2)], "plan R1")
            require(all(doc.count("## "+x+" —") == 1 for x in IDS), "contrato")
            require(all(t in doc for t in ("T07","T08","B01","B02","B03","B04","B05","rendimiento")), "reservas")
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
        old.c01(data,tmp,{"entrada":"171 lotes, 562 registros, 0 pendientes","salida":"174 lotes, 571 registros, 7 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.4 DOC "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-3-impl",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-3-impl/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 639 históricos, C01 174/571/7, A01–A07 pendientes, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
