"""MT01 E07: owner metadata supplement, no original evidence mutated."""
import collections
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

BASE = "5e78c6b6f5e531ebd0bf1343c6daf325239af47d"
TREE = "704ed975662e16e27c52f946457787355a2d8073"
MAIN = previous.MAIN
D = ".github/ain-s02-1-mt01-e07/"
P = "especificacion/ux/AIN-S02_1_MT01_E07"
L = "AIN-S02-1-MT01-E07"
AUTH = f"continuidad/fuentes/{L}_RESPUESTA.md"
PROP = f"continuidad/fuentes/{L}_PROPUESTA.md"
PLAN = f"continuidad/planes/{L}.json"
CLOSE = f"continuidad/cierres/{L}.json"
PROFILE = D+"profile.json"
RECORD = D+"REGISTRO_REVISION.json"
ADDED = {AUTH, PROP, PLAN, CLOSE, P+".md", P+"_METADATOS.json", PROFILE, RECORD, D+"gate.py"}
MODIFIED = {".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def rows(b):
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig")),delimiter="\t"))

AUTH_HASH = '246480b5adcce47856d5f138bbcaed29efbb185cbf6641a576cc4a0f1df9ee76'

def reconcile(data):
    auth = data[AUTH].decode()
    require(sha(data[AUTH]) == AUTH_HASH, "respuesta literal")
    lines = auth.splitlines()
    ids = ["MT-M01","MT-M02","MT-M03","MT-M04","MT-M05"]
    keys = ["CS1Version","Context","DLC","ModsAndCustomAssets","ModToolsVersion"]
    expected_values = ["1.21.2-f5","Partida cargada","Todos","ModTools y Harmony","3.8.6"]
    require(lines[1:6] == [f"{i}: {v}" for i,v in zip(ids,expected_values)],"metadatos declarados")
    plan, close = json.loads(data[PLAN]), json.loads(data[CLOSE])
    require(plan["ids_esperados"]==ids and "retrospectivo" in plan["origen"] and
            [(r["id"],r["estado"]) for r in close["resultados"]]==[(i,"aprobacion_explicita") for i in ids],"C01")
    require(close["texto_respuesta"]==auth.rstrip("\n"),"literal C01")
    original_path="especificacion/ux/AIN-S02_1_MT01_EVIDENCIA.json"
    original=json.loads(data[original_path])
    meta=json.loads(data[P+"_METADATOS.json"])
    require(meta["base_commit"]==BASE and meta["base_tree"]==TREE and meta["evidence_sha256"]==original["sha256"] and meta["evidence_zip"]==original["zip"],"identidad evidencia")
    require(meta["historical_manifest"]==original_path and meta["historical_manifest_sha256"]==sha(data[original_path]),"manifiesto previo")
    require(set(meta["metadata"])==set(keys),"población exacta")
    for n,(k,i,v) in enumerate(zip(keys,ids,expected_values),2):
        ref=dict(ruta=AUTH,sha256=AUTH_HASH,desde=n,hasta=n)
        require(meta["metadata"][k]==dict(id=i,valor=v,estado="CONFIRMADO_POR_PROPIETARIO",evidencia=ref),"valor o fuente alterado")
        require(close["resultados"][n-2]["evidencia"]==ref,"localizador C01")
    require(meta["reserves"]==original["reserves"] and all("ABIER" in v for v in meta["reserves"].values()),"reservas")
    require("no declara separadamente" in meta["limites"][0],"no extrapolar assets")
    require(meta["pqa_base"]==dict(run_id=52426435486,ubuntu_job_id=162174999505,windows_job_id=162174999155,controls=518,c01=[94,423,0],conclusion="success"),"evidencia PQA entrada")

def verify(mode):
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol base")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre")
    if os.getenv("GITHUB_ACTIONS")=="true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA"))==("push","zeldslayer/AIN","refs/heads/ain-s02/s02-1-mt01-e07",head),"ruta MT01")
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
        old.c01(data,tmp,{"entrada":"94 lotes, 423 registros, 0 pendientes","salida":"95 lotes, 428 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.1-MT01-E07 "+mode,flush=True)

def main():
    verify("entrada")
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
             GITHUB_REF="refs/heads/ain-s02/s02-1-mt01",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-1-mt01/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 518 históricos; C01 95/428/0; reservas abiertas; sin implementación",flush=True)

if __name__=="__main__":
    main()
