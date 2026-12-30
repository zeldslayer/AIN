"""PQA S02.2 V4.3 DOC: replay 625 historical controls."""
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

BASE = 'c6922488a4876d4b5fb1aa03a6fb4a8be4fdee65'
TREE = '62edbffdb20f7fa5ddc74d1be214177d638b55db'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-3/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-3-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_3.md'
BRANCH = 'ain-s02/s02-2-v4-3'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-3/REGISTRO_REVISION.json', '.github/ain-s02-2-v4-3/gate.py', '.github/ain-s02-2-v4-3/profile.json', 'continuidad/cierres/AIN-S02-2-V4-2-IMPL-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-3-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-2-IMPL-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-3-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-3-CONTEXTO.md', 'continuidad/fuentes/AIN-S02-2-V4-3-R1.md', 'continuidad/planes/AIN-S02-2-V4-2-IMPL-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V4-3-AUT.json', 'continuidad/planes/AIN-S02-2-V4-3-R1.json', 'especificacion/ux/AIN-S02_2_V4_3.md'])
AUTH = {'AIN-S02-2-V4-2-IMPL-CIERRE-AUT': ('AIN-S02.2-V4.2-IMPL-CIERRE', 'aprobacion_explicita', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-2-IMPL-CIERRE-AUT.md', 'sha256': '173be39d05db47dd0cf3595cb9b83dfabe26dee274d81bb4a3edcadfafe089ef', 'desde': 1, 'hasta': 1}), 'AIN-S02-2-V4-3-AUT': ('AIN-S02.2-V4.3', 'aprobacion_contextual', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-3-AUT.md', 'sha256': '98ec840bc51a884ef1732f01b022300fcd56667dd71df11dc9f4561441af3e2a', 'desde': 1, 'hasta': 3})}
CONFIRM = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-3-CONTEXTO.md', 'sha256': 'da81b5a0adf0007431921857f7349eb4c5fa8b564c08b59fa4ec40ab5084b712', 'desde': 1, 'hasta': 1}
IDS = ['E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'E07']
QUESTIONS = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-3-R1.md', 'sha256': '511b61d335f313b6edb9ccbc115714f229d65942f495772560f14a3dc180c2d9', 'desde': 1, 'hasta': 8}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V4.2 certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.3 DOC")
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
                require(closed["resultados"] == [dict(id=ident, estado=status, evidencia=ref)], "disposición")
                if status == "aprobacion_contextual":
                    require(closed["confirmacion_asistente"] == CONFIRM and
                            sha(data[CONFIRM["ruta"]]) == CONFIRM["sha256"], "contexto")
            q = data[QUESTIONS["ruta"]]
            require(sha(q) == QUESTIONS["sha256"] and q.decode() in doc, "preguntas")
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(plan["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(plan["decisiones"] == [dict(id=x, referencia=DOC, forma="pregunta_individual",
                    pregunta=dict(QUESTIONS, desde=i, hasta=i), ancla=x) for i,x in enumerate(IDS, 2)], "plan R1")
            require(all(doc.count("## "+x+" —") == 1 for x in IDS), "contrato")
            require(all(t in doc for t in ("T05","T06","B01","B02","B03","B04","B05","rendimiento")), "reservas")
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
        old.c01(data,tmp,{"entrada":"166 lotes, 551 registros, 0 pendientes","salida":"169 lotes, 560 registros, 7 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.3 DOC "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-2-impl-f01",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-2-impl/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 625 históricos, C01 169/560/7, E01–E07 pendientes, B01–B05 y rendimiento abiertos",flush=True)


if __name__ == "__main__":
    main()
