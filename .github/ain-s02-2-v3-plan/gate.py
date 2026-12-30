"""PQA S02.2 V3 PLAN: replay 568 historical controls."""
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

BASE = '3eb2a0cb17cad64dd47a8c65b06673a87c233a13'
TREE = '40ef3eeddbebedd16b5c6410010ba82db6585813'
MAIN = previous.MAIN
D = '.github/ain-s02-2-v3-plan/'
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
LOTS = {'AIN-S02-2-V2-CIERRE-F02-IMPL-CIERRE-AUT': ('479bcb17a49f3e5fc69d4c8e81b7d8b36a30abffa86dfb8e354cd07b638e3982', 'AIN-S02.2-V2-CIERRE-F02-IMPL-CIERRE', 1), 'AIN-S02-2-V2-CIERRE-R3-AUT': ('f55746dd6f7fc2245879beb23999e96858810285f7b75373b59798a567cefb99', 'AIN-S02.2-V2-CIERRE-R3', 1), 'AIN-S02-2-V3-PLAN-AUT': ('fc9d7c47847edfea4e012c0a55066e8952703b249f0d0dbd45a7eee9e6141137', 'AIN-S02.2-V3-PLAN', 1)}
LOT = 'AIN-S02-2-V3-PLAN-R1'
SOURCE_HASH = '125be134cefd50951f40ef3ff2120611a121207450f2082deb0f79773f1bc9da'
IDS = ['V3-DP01', 'V3-DP02', 'V3-DP03', 'V3-DP04', 'V3-DP05', 'V3-DP06', 'V3-DP07']
DOC = 'especificacion/ux/AIN-S02_2_V3_PLAN.md'
BRANCH = 'ain-s02/s02-2-v3-plan'
MODIFIED = {".github/workflows/ain-ci.yml", "INICIO_SIGUIENTE_CHAT.md"}
ADDED = set(['.github/ain-s02-2-v3-plan/REGISTRO_REVISION.json', '.github/ain-s02-2-v3-plan/gate.py', '.github/ain-s02-2-v3-plan/profile.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-F02-IMPL-CIERRE-AUT.json', 'continuidad/cierres/AIN-S02-2-V2-CIERRE-R3-AUT.json', 'continuidad/cierres/AIN-S02-2-V3-PLAN-AUT.json', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-IMPL-CIERRE-AUT.md', 'continuidad/fuentes/AIN-S02-2-V2-CIERRE-R3-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-PLAN-AUT.md', 'continuidad/fuentes/AIN-S02-2-V3-PLAN-R1.md', 'continuidad/planes/AIN-S02-2-V2-CIERRE-F02-IMPL-CIERRE-AUT.json', 'continuidad/planes/AIN-S02-2-V2-CIERRE-R3-AUT.json', 'continuidad/planes/AIN-S02-2-V3-PLAN-AUT.json', 'continuidad/planes/AIN-S02-2-V3-PLAN-R1.json', 'especificacion/ux/AIN-S02_2_V3_PLAN.md'])
AUTHORITIES = {'AGENTS.md': 'ae23753de6f162a899ecfb15e409c90aace88442174854103e2df7f2b173df2c', 'CONTROL_CALIDAD.md': '3155b5aab951cf9d1223828fa6ebd0aaf54168d7f4c555504a49f16aa46b1608', 'PROTOCOLO_CONTINUIDAD.md': '56cd30318200bf82d17a2a47ce2ecbaccccbe6a610d99a7e48a58c1b4dbbd89a', 'codigo/ain/catalog_v3.py': '795d4eaf82fa61d1513aea5affe9290dc84fefb720776558f61ce74ac5972c08', 'codigo/ain/dictionary_v11.py': '5a2e6fd51932923042c213b4694ad475d6c0a2baf63a839b9aac13044ef19c29', 'codigo/ain/dictionary_v21.py': '2a1528ec5fee276db45628f1db99173fa72953e201787e0095ce92da149a78da', 'codigo/ain/schema_v3.py': '9a4c0005ef719a122bc2b8e5a53ac670dbcbd677dc5bec09060d532d1274bd2b', 'continuidad/README.md': '6a23302961d146d78ff49706d8d2ecb80e4f95db672d4af898c4dc15156e2327', 'especificacion/ux/AIN-S02_0_AUDITORIA.md': '17b212109ca5c0db8172310da46a23b0fd0a4a42444b6e3c1a18ba4c0cffd333', 'especificacion/ux/AIN-S02_1_MT01.md': 'c81da087ca0ed4ac7d279dd76045879faac7fc2a2f4c6007d68243d844651da4', 'especificacion/ux/AIN-S02_1_MT01_E07.md': 'c01920171adcde10a72dd300a52074275280281f931010f7c16c62d29676429b', 'especificacion/ux/AIN-S02_1_RAT_CIERRE.md': '267db16effe3ee5ca36790ac7ae14748079554884ea95177cfcf18346bb615c0', 'especificacion/ux/AIN-S02_2_ENTRADA_CONTRATO.json': 'bcc02c13be281db6fbcd2eff6b2a4960e8a3da57b4156c08ab25f93328e732fe', 'especificacion/ux/AIN-S02_2_F1_F2_PLAN.md': '29c1624983eb6c2ca734517825f8b65df8ac9bc027557b96f80985e400eb4cef', 'especificacion/ux/AIN-S02_2_RAT_CIERRE.md': 'cc4b86d9976ffb267f068fcb8ac5eec7f4e0cb25288c514c22a79c0c6b575dc7', 'especificacion/ux/AIN-S02_2_SQLITE_DISENO.md': '755cafe98788333f310a51cf218320e45210f28ea6c0c55a2fa0b4c7d8444a65', 'especificacion/ux/AIN-S02_2_V2_CIERRE_F02_RAT_CIERRE.md': '32d64feccf98e45aa851798aa2146c41024c54cf51606a3f96244a5a604011e7', 'especificacion/ux/AIN-S02_2_V2_PLAN.md': '28ea321b4ccf18a8c68f097012795eccf27255a3e06fa4dab88a95f143e0585a', 'especificacion/ux/AIN-S02_2_V2_PLAN_RAT_CIERRE.md': '623c0ead1b43f23e18a8cd94d4b499d7b78e7eb430b9c0d3df07b68c71fd27fa'}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol V2 R3")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA")) ==
                ("push","zeldslayer/AIN","refs/heads/"+BRANCH,head), "ruta V3 PLAN")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "archivo protegido")
    require(all(after[p][:2] == ("100644","blob") for p in ADDED | MODIFIED), "modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        data = old.scan(ROOT, BASE if mode == "entrada" else head, before if mode == "entrada" else after, tmp)
        require(f"continuidad/cierres/{LOT}.json" not in data, "ratificación prematura")
        require(all(sha(data[p]) == h for p,h in AUTHORITIES.items()), "autoridades alteradas")
        if mode == "salida":
            for lot, (digest, ident, end) in LOTS.items():
                source = f"continuidad/fuentes/{lot}.md"
                require(sha(data[source]) == digest, "literal sellado")
                ref = dict(ruta=source, sha256=digest, desde=1, hasta=end)
                p = json.loads(data[f"continuidad/planes/{lot}.json"])
                c = json.loads(data[f"continuidad/cierres/{lot}.json"])
                require(p["ids_esperados"] == [ident] and [d["id"] for d in p["decisiones"]] == [ident], "población AUT")
                require(c["lote"] == p["lote"] == lot and c["respuesta"] == ref, "lote/respuesta")
                require(c["texto_respuesta"] == data[source].decode("utf-8").rstrip("\n"), "literal")
                require(c["resultados"] == [dict(id=ident, estado="aprobacion_explicita", evidencia=ref)], "disposición")
            source = f"continuidad/fuentes/{LOT}.md"
            require(sha(data[source]) == SOURCE_HASH, "fuente preguntas")
            p = json.loads(data[f"continuidad/planes/{LOT}.json"])
            require(p["lote"] == LOT and p["ids_esperados"] == IDS and [d["id"] for d in p["decisiones"]] == IDS, "población DP")
            for i, item in enumerate(p["decisiones"], 2):
                require(item["referencia"] == DOC and item["ancla"] == item["id"] and item["forma"] == "pregunta_individual" and item["pregunta"] == dict(ruta=source,sha256=SOURCE_HASH,desde=i,hasta=i), "anclaje DP")
            doc = data[DOC].decode("utf-8")
            require(all(doc.count(f"## {i} —")==1 for i in IDS), "decisiones V3")
            require(all(doc.count(f"| V3-T{i:02} |")==1 for i in range(1,13)), "matriz V3")
            require(all(f"B0{i}" in doc for i in range(1,6)), "reservas")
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
        old.c01(data,tmp,{"entrada":"127 lotes, 492 registros, 0 pendientes","salida":"131 lotes, 502 registros, 7 pendientes"}[mode])
    print("PASS: PQA S02.2 V3 PLAN "+mode,flush=True)

def main():
    verify("entrada")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GITHUB_EVENT_NAME="push",
               GITHUB_REPOSITORY="zeldslayer/AIN", GITHUB_REF="refs/heads/ain-s02/s02-2-v2-cierre-f02-impl",
               GITHUB_SHA=BASE)
    with checkpoint(ROOT, BASE, MAIN, env) as historical:
        subprocess.run([sys.executable, "-B", ".github/ain-s02-2-v2-cierre-f02-impl/gate.py"],
                       cwd=historical, env=env, check=True)
    verify("salida")
    print("PASS: 568 históricos; C01 131/502/7; V3-DP01–DP07 pendientes; V2/H01/H02 cerrados; B01–B05 preservadas; sin implementación ni fusión",flush=True)

if __name__ == "__main__":
    main()
