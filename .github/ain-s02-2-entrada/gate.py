"""S02.2 documentary entry; immutable predecessor replay."""
from collections import Counter
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github/ain-s02-0-rat-f01"))
import gate as previous
from replay import checkpoint

BASE = "fdf8b7b51865669ace32193220b2b774e45a9e7c"
TREE = "01a1b8d1c8f0d59b5e6a6a7e9214b1d1a5688247"
MAIN = previous.MAIN
D = ".github/ain-s02-2-entrada/"
P = "especificacion/ux/AIN-S02_2_ENTRADA"
L = "AIN-S02-2-ENTRADA"
AUTH = f"continuidad/fuentes/{L}_AUTORIZACION.md"
PLAN = f"continuidad/planes/{L}.json"
CLOSE = f"continuidad/cierres/{L}.json"
PROFILE = D+"profile.json"
RECORD = D+"REGISTRO_REVISION.json"
ADDED = {AUTH, PLAN, CLOSE, P+".md", P+"_CONTRATO.json", PROFILE, RECORD, D+"gate.py"}
MODIFIED = {".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def rows(b):
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig")),delimiter="\t"))

AUTH_HASH = 'bc8327216b4a7770f3d768af60a6345b22484b5d459aaf9398363efbf98d1aa0'
def reconcile(data):
    require(sha(data[AUTH]) == AUTH_HASH, "autorización literal")
    plan, close = json.loads(data[PLAN]), json.loads(data[CLOSE])
    require(plan["ids_esperados"]==["AIN-S02.2"] and "retrospectivo" in plan["origen"],"lote C01")
    ref=dict(ruta=AUTH,sha256=AUTH_HASH,desde=1,hasta=1)
    require(close["texto_respuesta"]==data[AUTH].decode().rstrip("\n") and close["resultados"]==[dict(id="AIN-S02.2",estado="aprobacion_explicita",evidencia=ref)],"cierre C01")
    c=json.loads(data[P+"_CONTRATO.json"])
    m=json.loads(data["especificacion/ux/AIN-S02_1_MT01_E07_METADATOS.json"])
    require(c["base_commit"]==BASE and c["base_tree"]==TREE,"base")
    require(c["ratifications"]==["DP01","DP02","DP03","DP04","DP05","DP06"] and c["criteria"]==["CA02","CA03","CA07"],"alcance")
    require(c["reserves"]==m["reserves"] and set(c["reserves"])=={"B01","B02","B03","B04","B05"},"reservas")
    inv=rows(data["especificacion/ux/DICCIONARIO_INVENTARIO.tsv"])
    matrix=rows(data["especificacion/ux/AIN-S02_1_MT01_MATRIZ.tsv"])
    options=rows(data["especificacion/ux/AIN-S02_1_MT01_OPCIONES.tsv"])
    require(len(inv)==len(matrix)==188 and len(options)==543,"población")
    require(Counter(r["clase"] for r in matrix)=={"propiedad":108,"descripcion_flag":80},"clases")
    require(Counter(r["estado"] for r in options)=={"LITERAL_NATIVO_EN_TIPO":463,"SIN_COINCIDENCIA_LITERAL_EN_TIPO":72,"DUPLICADO_DOCUMENTAL_NO_DESAMBIGUADO":8},"opciones")
    require(c["seams"]==["importacion y consulta por revision","persistencia y migracion explicita"],"fronteras propuestas")
    require(c["population"]==dict(source_lines=213,properties=108,flag_descriptions=80,nonentries=25,options=543,exact_candidate=463,nonmatch=72,waitingpath_unresolved=8),"población ratificada")
    require(c["proposal_only"] is True and c["product_changes"] is False and c["ddl_authorized"] is False and c["status"]=="ENTRADA_DOCUMENTAL_CONDICIONADA_PQA","límite")
    require(c["protected"]==["main","PR #9","AIN-S02.3","AIN-S04","AIN-04","SQLite 2","518 controles"],"protecciones")
    require(c["pqa_base"]==dict(run_id=52428269280,windows_job_id=162181087255,ubuntu_job_id=162181087779,controls=518,c01=[95,428,0],conclusion="success"),"PQA anterior")

def verify(mode):
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol base")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre")
    if os.getenv("GITHUB_ACTIONS")=="true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA"))==("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-entrada",head),"ruta S02.2 entrada")
    before,after=old.inventory(ROOT,BASE),old.inventory(ROOT,head)
    require(set(after)==set(before)|ADDED and not ADDED&set(before),"inventario")
    require({p for p in before if before[p]!=after[p]}==MODIFIED,"ruta protegida")
    require(all(after[p][:2]==("100644","blob") for p in ADDED|MODIFIED),"modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=old.scan(ROOT,BASE if mode=="entrada" else head,before if mode=="entrada" else after,tmp)
        if mode=="salida":
            reconcile(data)
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")),"historia")
            expected=dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE])==expected,"perfil")
            rec=json.loads(data[RECORD])
            require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro")
            for p,item in rec["cambios"].items():
                require(item["accion"]==("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(),"registro ruta")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[] and rec[axis]["evidencia"].strip(),"revisión")
        old.c01(data,tmp,{"entrada":"95 lotes, 428 registros, 0 pendientes","salida":"96 lotes, 429 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.2 entrada documental "+mode,flush=True)

def main():
    verify("entrada")
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
             GITHUB_REF="refs/heads/ain-s02/s02-1-mt01-e07",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-1-mt01-e07/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 518 históricos; C01 96/429/0; reservas abiertas; sin implementación",flush=True)

if __name__=="__main__":
    main()
