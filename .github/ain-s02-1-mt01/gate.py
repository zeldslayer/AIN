"""Documentary MT01 successor: immutable historic replay; evidence remains private."""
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

BASE = "e564a9225958f43fecd319afec4766c0fc3242cb"
TREE = "f2b6c5e5efa09c64c5b55ad4a0cae0997065668d"
MAIN = previous.MAIN
D = ".github/ain-s02-1-mt01/"
P = "especificacion/ux/AIN-S02_1_MT01"
L = "AIN-S02-1-MT01"
AUTH = f"continuidad/fuentes/{L}_RESPUESTA.md"
PROP = f"continuidad/fuentes/{L}_PROPUESTA.md"
PLAN = f"continuidad/planes/{L}.json"
CLOSE = f"continuidad/cierres/{L}.json"
PROFILE = D+"profile.json"
RECORD = D+"REGISTRO_REVISION.json"
ADDED = {AUTH, PROP, PLAN, CLOSE, P+".md", P+"_MATRIZ.tsv", P+"_OPCIONES.tsv", P+"_EVIDENCIA.json", PROFILE, RECORD, D+"gate.py"}
MODIFIED = {".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"}
old = previous.old
require, git = old.require, old.git

def sha(b):
    return hashlib.sha256(b).hexdigest()

def rows(b):
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig")),delimiter="\t"))

def reconcile(data):
    source = rows(data["especificacion/ux/DICCIONARIO_INVENTARIO.tsv"])
    original = data["fuentes_ux/PropertiesC.txt"].decode("utf-8-sig").splitlines()
    matrix = rows(data[P+"_MATRIZ.tsv"])
    require(len(original)==213 and len(source)==len(matrix)==188,"población")
    require([(x["linea_fuente"],x["nombre_literal_si_colon"]) for x in source]==[(x["linea_fuente"],x["literal"]) for x in matrix],"literal/orden matriz")
    require(all(original[int(x["linea_fuente"])-1]==x["linea_original"] for x in source),"literal fuente")
    require(collections.Counter((x["clase"],x["estado"]) for x in matrix)=={
        ("propiedad","CAMPO_CANDIDATO_OBSERVADO"):103,
        ("propiedad","SIN_CORRESPONDENCIA_UNIVOCA"):5,
        ("descripcion_flag","MIEMBRO_LITERAL_TIPO_OBSERVADO"):80},"disposiciones")
    require(all(x["campo_candidato"] and x["tipo_declarante_candidato"] for x in matrix if x["estado"]=="CAMPO_CANDIDATO_OBSERVADO"),"campo candidato")
    opts = rows(data[P+"_OPCIONES.tsv"])
    expected=[]
    for x in source:
        if "Tiene estas opciones:" in x["linea_original"]:
            literals=x["linea_original"].split("Tiene estas opciones:",1)[1].strip().rstrip(".").split(",")
            expected.extend((x["linea_fuente"],str(j),t.strip()) for j,t in enumerate(literals,1))
    require([(x["linea_fuente"],x["ordinal"],x["literal"]) for x in opts]==expected,"ocurrencias omitidas o alteradas")
    require(len(opts)==543 and collections.Counter(x["estado"] for x in opts)=={"LITERAL_NATIVO_EN_TIPO":463,"SIN_COINCIDENCIA_LITERAL_EN_TIPO":72,"DUPLICADO_DOCUMENTAL_NO_DESAMBIGUADO":8},"disposición opciones")
    waiting=[(x["linea_fuente"],x["ordinal"]) for x in opts if x["estado"]=="DUPLICADO_DOCUMENTAL_NO_DESAMBIGUADO" and x["literal"]=="WaitingPath"]
    require(waiting==[(i,j) for i in ("97","99","101","103") for j in ("9","10")],"WaitingPath")
    ev=json.loads(data[P+"_EVIDENCIA.json"])
    require(ev["sha256"]=="1e3904c67567183ff3b00d926342653b84a8ea4b45f5dbceddf149747970c942" and ev["crc"]=="PASS","huella donante")
    require(len(ev["members"])==20 and len({x["path"] for x in ev["members"]})==20,"manifiesto privado")
    require(set(ev["metadata_status"])=={"CS1Version","Context","DLC","ModsAndCustomAssets","ModToolsVersion"} and set(ev["metadata_status"].values())=={"PENDIENTE_CONFIRMACION_PROPIETARIO"},"metadatos")
    require(set(ev["reserves"])=={f"B{i:02}" for i in range(1,6)} and all("ABIER" in v for v in ev["reserves"].values()),"reservas")
    ids=[f"E{i:02}" for i in range(1,8)]
    plan, close=json.loads(data[PLAN]),json.loads(data[CLOSE])
    require(plan["ids_esperados"]==ids and "retrospectivo" in plan["origen"] and [(x["id"],x["estado"]) for x in close["resultados"]]==[(x,"aprobacion_explicita") for x in ids],"C01 aprobación alcance")
    require(close["texto_respuesta"]==data[AUTH].decode().rstrip("\n"),"literal C01")

def verify(mode):
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol base")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre")
    if os.getenv("GITHUB_ACTIONS")=="true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA"))==("push","zeldslayer/AIN","refs/heads/ain-s02/s02-1-mt01",head),"ruta MT01")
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
        old.c01(data,tmp,{"entrada":"93 lotes, 416 registros, 0 pendientes","salida":"94 lotes, 423 registros, 0 pendientes"}[mode])
    print("PASS: PQA S02.1-MT01 "+mode,flush=True)

def main():
    verify("entrada")
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN",
             GITHUB_REF="refs/heads/ain-s02/s02-1-rat",GITHUB_SHA=BASE)
    with checkpoint(ROOT,BASE,MAIN,env) as historical:
        subprocess.run([sys.executable,"-B",".github/ain-s02-1-rat/gate.py"],cwd=historical,env=env,check=True)
    verify("salida")
    print("PASS: 518 históricos; C01 94/423/0; reservas abiertas; sin implementación",flush=True)

if __name__=="__main__":
    main()
