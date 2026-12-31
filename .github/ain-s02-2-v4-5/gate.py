"""PQA S02.2 V4.5 DOC: replay 656 historical controls."""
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

BASE = '9a91074b188b0601b42d5a731daed3c53eb7b1e8'
TREE = '621c335e41f59310606d0194f13e5f19f17c6f74'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-5-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_5.md'
BRANCH = 'ain-s02/s02-2-v4-5'
MODIFIED = set([".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"])
ADDED = set(['.github/ain-s02-2-v4-5/gate.py', '.github/ain-s02-2-v4-5/profile.json', '.github/ain-s02-2-v4-5/REGISTRO_REVISION.json', 'especificacion/ux/AIN-S02_2_V4_5.md', 'continuidad/fuentes/AIN-S02-2-V4-5-R1.md', 'continuidad/planes/AIN-S02-2-V4-5-R1.json', 'continuidad/fuentes/AIN-S02-2-V4-4-IMPL-CIERRE-CONF.md', 'continuidad/fuentes/AIN-S02-2-V4-4-IMPL-CIERRE-AUT.md', 'continuidad/planes/AIN-S02-2-V4-4-IMPL-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-4-IMPL-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-5-AUT.md', 'continuidad/planes/AIN-S02-2-V4-5-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-AUT.json'])
AUTH = {'AIN-S02-2-V4-4-IMPL-CIERRE-AUT': ['AIN-S02.2-V4.4-IMPL-CIERRE', 'aprobacion_contextual', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-4-IMPL-CIERRE-AUT.md', 'sha256': '3809f7bd8fb07f872f612e3be340a2a2bbb60d48353ef6fedc25eddb7f0deae1', 'desde': 1, 'hasta': 2}], 'AIN-S02-2-V4-5-AUT': ['AIN-S02.2-V4.5', 'aprobacion_explicita', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-AUT.md', 'sha256': 'c3530c3dbf94acbdc1df4d75c38f7caff1f11ad1930b5289a5c7e9fb6494122e', 'desde': 1, 'hasta': 1}]}
IDS = ['K01', 'K02', 'K03', 'K04', 'K05', 'K06', 'K07']
QUESTIONS = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-R1.md', 'sha256': '3777c88a87f440ebd83b4b0c3375987195d51a757a7fbe7c648b92c3eb3b3479', 'desde': 1, 'hasta': 8}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.4 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.5 DOC")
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
                    require(conf == {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-4-IMPL-CIERRE-CONF.md', 'sha256': '474942d94a3cd7cf3bf9db76726dedfc743bae5bd14c0ba02ebfb9adbfd42ce2', 'desde': 3, 'hasta': 3} and sha(data[conf["ruta"]]) == conf["sha256"], "acta de confirmación")
                require(closed["resultados"] == [dict(id=ident, estado=status, evidencia=ref)], "disposición")
            q = data[QUESTIONS["ruta"]]
            require(sha(q) == QUESTIONS["sha256"] and q.decode() in doc, "preguntas")
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(plan["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(plan["decisiones"] == [dict(id=x, referencia=DOC, forma="pregunta_individual",
                    pregunta=dict(QUESTIONS, desde=i, hasta=i), ancla=x) for i,x in enumerate(IDS, 2)], "plan R1")
            require(all(doc.count("## "+x+" —") == 1 for x in IDS), "contrato")
            require(all(t in doc for t in ("T09","T10","T11","B01","B02","B03","B04","B05","rendimiento")), "reservas")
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
        old.c01(data,tmp,{"entrada":"175 lotes, 572 registros, 0 pendientes","salida":"178 lotes, 581 registros, 7 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.5 DOC "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-4-impl",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-4-impl/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 656 históricos, C01 178/581/7, K01–K07 pendientes, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
