"""S01.7 documentary gate: replay R3; no product or other owner changes."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BASE = "5286ffcb448f05fe376f76c9f61674e46601158b"
TREE = "6c70b4035383fddfd41966ae77ab9cf055cb85d9"
MAIN = "8384da7553d05330968fdac4b0363359edbb6fca"
BRANCH = "ain-s01/s01-7-cierre"
D = ".github/ain-s01-7/"
T = ".scratch/ain-vanilla-edition/revision_ux/"
G = T + "DEPENDENCIAS.json"
I = T + "INDICE.md"
K = T + "issues/AIN-S01.md"
P = "INICIO_SIGUIENTE_CHAT.md"
W = ".github/workflows/ain-ci.yml"
M = ".github/ain-s01-6-cierre/MATRIZ_ACEPTACION.json"
AUTH = "continuidad/fuentes/AIN-S01-7_RESPUESTA.md"
CLOSE = "continuidad/cierres/AIN-S01-7.json"
PROFILE = D + "profile.json"
RECORD = D + "REGISTRO_REVISION.json"
E = D + "EVIDENCIA_ENTRADA.json"
MODIFIED = {G,I,K,P,W}
ADDED = {D+p for p in ("gate.py","test_gate.py","run_ci.py","EVIDENCIA_ENTRADA.json","REGISTRO_REVISION.json","profile.json","PRUEBAS_LOCALES.txt")} | {
    "especificacion/ux/AIN-S01_CIERRE.md", AUTH, CLOSE,
    "continuidad/fuentes/AIN-S01-7_PROPUESTA.md", "continuidad/planes/AIN-S01-7.json",
}
AUTH_TEXT = "Apruebo AIN-S01.7. Ejecuta la formalización del cierre integral de AIN-S01 y prepara el PR definitivo, aplicando C01, PQA-01 y regresión integral. No integres en main ni inicies AIN-04."
AUTH_STATE = "owner-accepted-AIN-S01.7-no-new-execution"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def route(env, head):
    require((env.get("GITHUB_EVENT_NAME"),env.get("GITHUB_REPOSITORY"),env.get("GITHUB_HEAD_REF"),env.get("GITHUB_BASE_REF"),env.get("S01_PR_BASE"),env.get("S01_PR_HEAD")) ==
            ("pull_request","zeldslayer/AIN",BRANCH,"main",MAIN,head), "ruta PR no autorizada")

def validate_diff(before, after):
    require(set(after) == set(before)|ADDED and not ADDED & set(before), "inventario sucesor no exacto")
    require({p for p in before if before[p]!=after[p]} == MODIFIED, "blob protegido o ruta omitida")
    require(all(after[p][:2]==("100644","blob") for p in ADDED|MODIFIED), "modo inesperado")

def semantics(before, data):
    graph=json.loads(before[G])
    tickets=graph["tickets"]
    s=[t for t in tickets if t["id"]=="AIN-S01"]
    require(len(s)==1 and s[0]["status"]=="not-started" and s[0]["authorization"]=="not-authorized", "estado base S01")
    s[0].update(status="closed",authorization=AUTH_STATE)
    require(graph==json.loads(data[G]), "grafo distinto fuera de S01")
    require(len(tickets)==73 and sum(t["status"]=="closed" for t in tickets)==4 and sum(t["status"]=="not-started" for t in tickets)==60 and sum(t["status"]=="aggregate_non_executable" for t in tickets)==9 and sum(len(t["blocked_by"]) for t in tickets)==159, "población grafo")
    require(next(t for t in tickets if t["id"]=="AIN-04")["blocked_by"]==["AIN-03","AIN-S01","AIN-S04"], "dependencia AIN-04")
    require(data[P].endswith(before[P]), "historia continuidad")
    old_ticket=before[K].replace(b"Status: not-started  \nAuthorization: not-authorized", ("Status: closed  \nAuthorization: "+AUTH_STATE).encode())
    require(data[K].startswith(old_ticket) and data[I].count(b"| Familias, AI y variantes | AIN-03 | closed |")==1, "tracker no conciliado")
    require(digest(data[M])=="8f4917344b06bf87265ac3eb33ab944e1eeee575a6897bbfa40b1a5a964c33c4", "matriz R3 alterada")
    m=json.loads(data[M])
    require([r["id"] for r in m["rows"]]==[f"CA{i:02}" for i in range(1,11)] and all(r["aceptacion"] in ("ACEPTADO_EN_ALCANCE","ACEPTADO_CON_RESERVAS_DOCUMENTALES") for r in m["rows"]), "CA no conciliados")
    require([r["resultado"] for r in m["manual"]]==["PASS","PASS","PASS","NO_OBSERVABLE_UI","PASS","PASS","PASS","PASS","PASS"] and m["manual_pending"]==[] and len(m["reservas_documentales"])==4, "manual/reservas R3")
    require(data[AUTH].decode()==AUTH_TEXT+"\n", "autorización literal alterada")
    c=json.loads(data[CLOSE])
    require(c["texto_respuesta"]==AUTH_TEXT and [(r["id"],r["estado"]) for r in c["resultados"]]==[("AIN-S01.7","aprobacion_explicita")], "C01 autorización")
    e=json.loads(data[E])
    require((e["commit"],e["tree"],e["workflow_run"],e["conclusion"],e["historicos"],e["producto"],e["controles_s016"],e["c01"])==(BASE,TREE,52404829269,"success",371,110,10,[87,387,0]), "CI entrada no exacta")
    require([(j["os"],j["id"],j["conclusion"],j["pqa_entrada"],j["pqa_salida"]) for j in e["jobs"]]==[("ubuntu-latest",162102082092,"success","PASS","PASS"),("windows-latest",162102082710,"success","PASS","PASS")], "CI bilateral ausente")
    require(b"env.S01_FINAL == 'true'" in data[W] and b"env.S01_FINAL != 'true'" in data[W] and b"core.longpaths true" in data[W], "ruta CI sucesora")

def main(mode):
    spec=importlib.util.spec_from_file_location("historic",ROOT/".github/ain-s01-2-f03/gate.py")
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    git=old.git
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol R3")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre incorrecto")
    if os.getenv("GITHUB_ACTIONS")=="true": route(os.environ,head)
    before,after=old.inventory(ROOT,BASE),old.inventory(ROOT,head)
    validate_diff(before,after)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=old.scan(ROOT,head,after,tmp)
        prev={p:git(ROOT,"show",BASE+":"+p) for p in MODIFIED}
        semantics(prev,data)
        expected=dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),hashes={p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
        require(json.loads(data[PROFILE])==expected,"perfil/huellas")
        rec=json.loads(data[RECORD])
        require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro incompleto")
        for p,item in rec["cambios"].items():
            require(item["accion"]==("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(),"acción/justificación")
        for axis in ("revision_estandares","revision_especificacion"):
            require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[] and rec[axis]["evidencia"].strip(),"revisión abierta")
        old.c01(old.scan(ROOT,BASE,before,tmp) if mode=="entrada" else data,tmp,{"entrada":"87 lotes, 387 registros, 0 pendientes","salida":"88 lotes, 388 registros, 0 pendientes"}[mode])
    print("PASS: PQA S01.7 "+mode,flush=True)

if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in ("entrada","salida"): raise SystemExit("modo inválido")
    main(sys.argv[1])
