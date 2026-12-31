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

BASE = 'e7601c384bdc70a7130b94f210000855b908fcf8'
TREE = '0fb8afd613e1b380f2fadd4b7b8389f8a5f43aec'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5-t11-b-pre/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
DOC = 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PRE.md'
BRANCH = 'ain-s02/s02-2-v4-5-t11-b-pre'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-5-t11-b-pre/gate.py', '.github/ain-s02-2-v4-5-t11-b-pre/profile.json', '.github/ain-s02-2-v4-5-t11-b-pre/REGISTRO_REVISION.json', 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PRE.md', 'continuidad/planes/AIN-S02-2-V4-5-IMPL-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-IMPL-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-5-IMPL-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-5-IMPL-CIERRE-CONF.md', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-PRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-T11-B-PRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PRE-CONF.md'])
LOTS = ['AIN-S02-2-V4-5-IMPL-CIERRE-AUT', 'AIN-S02-2-V4-5-T11-B-PRE-AUT']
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
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V4.5 T11-B PRE")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        for lot in LOTS:
            source = f'continuidad/fuentes/{lot}.md'
            conf = f'continuidad/fuentes/{lot.replace("-AUT","-CONF")}.md'
            plan_path = f'continuidad/planes/{lot}.json'
            close_path = f'continuidad/cierres/{lot}.json'
            if mode == "entrada":
                require(not any(p in data for p in (source, conf, plan_path, close_path)), "C01 prematuro")
                continue
            plan, closed = json.loads(data[plan_path]), json.loads(data[close_path])
            ident = plan["ids_esperados"][0]
            ref = dict(ruta=source, sha256=sha(data[source]), desde=1, hasta=2)
            require(plan["lote"] == closed["lote"] == lot and len(plan["ids_esperados"]) == 1, "lote")
            require(plan["decisiones"] == [dict(id=ident, forma="ratificacion", referencia=DOC, ancla=ident, pregunta=ref)], "ancla")
            require(ident in data[DOC].decode() and ident in data[source].decode(), "mandato")
            require(closed["respuesta"] == ref and closed["texto_respuesta"] == data[source].decode().rstrip("\n"), "literal")
            require(closed["resultados"] == [dict(id=ident, estado="aprobacion_contextual", evidencia=ref)], "estado")
            require(closed["confirmacion_asistente"]["ruta"] == conf, "confirmación")
        if mode == "salida":
            doc = data[DOC].decode()
            require(all(t in doc for t in ("K05","K06","K07","T11-A","T11-B","CB01","CB07","B01","B02","B03","B04","B05","1115764","1116520","no_evaluado","reserva de rendimiento")), "alcance")
            require(before["fuentes_ux/PropertiesC.txt"][2] == "d877fbb87d8027bab58f9929990805f80f3d4bda" and before["especificacion/ux/DICCIONARIO_INVENTARIO.tsv"][2] == "9f571d6b3296d1095fc27a8ff1a58ac2474124f8", "identidad histórica Git")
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
        old.c01(data,tmp,{"entrada":"180 lotes, 589 registros, 0 pendientes","salida":"182 lotes, 591 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.5 T11-B PRE "+mode,flush=True)

def main():
    verify("entrada")
    print("T11-B PRE documentary only",sys.version,sys.platform,
          git(ROOT,"rev-parse","HEAD").decode().strip(),
          "profile SHA256:",sha((ROOT/PROFILE).read_bytes()),flush=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-5-impl", GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-5-impl/gate.py"], cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 676 históricos, C01 182/591/0, T11-B PRE documental; cotejo real no ejecutado; B01–B05 y rendimiento abiertos",flush=True)

if __name__ == "__main__":
    main()
