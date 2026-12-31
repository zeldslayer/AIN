"""PQA T11-B PROCEDENCIA: replay exacto de 676 controles históricos."""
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

BASE = 'ebc5c521fe6eb1ea8f893d8afa0c8ae0102f3f2b'
TREE = '74ce07ddc1c782fe65c3025c10331e1604101474'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v4-5-t11-b-procedencia/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOT = 'AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1'
DOC = 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA.md'
BRANCH = 'ain-s02/s02-2-v4-5-t11-b-procedencia'
MODIFIED = set(['.github/workflows/ain-ci.yml', 'INICIO_SIGUIENTE_CHAT.md'])
ADDED = set(['.github/ain-s02-2-v4-5-t11-b-procedencia/gate.py', '.github/ain-s02-2-v4-5-t11-b-procedencia/profile.json', '.github/ain-s02-2-v4-5-t11-b-procedencia/REGISTRO_REVISION.json', 'especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA.md', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1.md', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1.json', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-PRE-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-T11-B-PRE-CIERRE-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PRE-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PRE-CIERRE-CONF.md', 'continuidad/planes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-AUT.json', 'continuidad/cierres/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-AUT.json', 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-AUT.md'])
AUTH = {'AIN-S02-2-V4-5-T11-B-PRE-CIERRE-AUT': ['AIN-S02.2-V4.5-T11-B-PRE-CIERRE', 'aprobacion_contextual', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PRE-CIERRE-AUT.md', 'sha256': '99108de9de11249e0d6785e31b55c8249fc6cb3882e20fc206a352b0e3d4bf30', 'desde': 1, 'hasta': 2}], 'AIN-S02-2-V4-5-T11-B-PROCEDENCIA-AUT': ['AIN-S02.2-V4.5-T11-B-PROCEDENCIA', 'aprobacion_explicita', {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-AUT.md', 'sha256': 'a9bc58ebc58ce85de0ed3caf74818b13a6d5bf949eb631b35068399e7c530ceb', 'desde': 1, 'hasta': 1}]}
IDS = ['PRV01', 'PRV02', 'PRV03', 'PRV04', 'PRV05']
QUESTIONS = {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PROCEDENCIA-R1.md', 'sha256': 'f901507f3ab0680a26ee25d7adcdae006a33149cfa63b14a50465f987455983b', 'desde': 1, 'hasta': 6}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol PRE certificado")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta PROCEDENCIA")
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
                    require(conf == {'ruta': 'continuidad/fuentes/AIN-S02-2-V4-5-T11-B-PRE-CIERRE-CONF.md', 'sha256': '879db0a5e332be681558402185726b1668507239e8cc25e3267f134cff5a15fd', 'desde': 3, 'hasta': 3} and sha(data[conf["ruta"]]) == conf["sha256"], "acta de confirmación")
                require(closed["resultados"] == [dict(id=ident, estado=status, evidencia=ref)], "disposición")
            q = data[QUESTIONS["ruta"]]
            require(sha(q) == QUESTIONS["sha256"] and q.decode() in doc, "preguntas")
            plan = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(plan["lote"] == LOT and plan["ids_esperados"] == IDS, "población")
            require(plan["decisiones"] == [dict(id=x, referencia=DOC, forma="pregunta_individual",
                    pregunta=dict(QUESTIONS, desde=i, hasta=i), ancla=x) for i,x in enumerate(IDS, 2)], "plan R1")
            require(all(t in doc for t in ("K05","K07","B01","B02","B03","B04","B05","CB01","CB07","no_evaluado","1116520","reserva de rendimiento","2026-09-30","tercera versión","mode=ro")), "alcance")
            require(before["fuentes_ux/PropertiesC.txt"][2] == "d877fbb87d8027bab58f9929990805f80f3d4bda" and before["fuentes_ux/addons.zip"][2] == "29c692af76534e49274df4bbf44bf5d0ff6c0ce9" and before["especificacion/ux/DICCIONARIO_INVENTARIO.tsv"][2] == "9f571d6b3296d1095fc27a8ff1a58ac2474124f8", "identidades históricas Git")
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

        old.c01(data,tmp,{"entrada":"182 lotes, 591 registros, 0 pendientes","salida":"185 lotes, 598 registros, 5 pendientes"}[mode])
    print("PASS: PQA S02.2 V4.5 T11-B PROCEDENCIA "+mode,flush=True)

def main():
    verify("entrada")
    print("T11-B PROCEDENCIA documentary only",sys.version,sys.platform,
          git(ROOT,"rev-parse","HEAD").decode().strip(), "profile SHA256:",sha((ROOT/PROFILE).read_bytes()),flush=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v4-5-t11-b-pre", GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v4-5-t11-b-pre/gate.py"], cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 676 históricos, C01 185/598/5, PRV01–PRV05 pendientes; T11-B no ejecutado; B01–B05 y rendimiento abiertos",flush=True)

if __name__ == "__main__":
    main()
