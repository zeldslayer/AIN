"""PQA F01: exact baseline, protected blobs and C01."""
import hashlib,json,os,sys,tempfile,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
BASE="39b8eea641c27dec50ce56fce276e01fc891c41d"
TREE="eae52faa0a78e9822a04954fec6de39bf9297e1d"
MAIN="8384da7553d05330968fdac4b0363359edbb6fca"
DIR=".github/ain-s01-6-f01/"
BRANCH="ain-s01/s01-6-f01"
ADDED={'.github/ain-s01-6-f01/manual_windows.py', '.github/ain-s01-6-f01/TDD_RED.txt', '.github/ain-s01-6-f01/profile.json', 'codigo/tests/test_s01_6_f01.py', 'continuidad/planes/AIN-S01-6-F01.json', '.github/ain-s01-6-f01/run_ci.py', 'continuidad/fuentes/AIN-S01-6-F01_RESPUESTA.md', '.github/workflows/ain-s01-6-f01.yml', '.github/ain-s01-6-f01/VALIDACION_WINDOWS.md', '.github/ain-s01-6-f01/REGRESION_LOCAL.txt', 'continuidad/cierres/AIN-S01-6-F01.json', 'continuidad/fuentes/AIN-S01-6-F01_PROPUESTA.md', '.github/ain-s01-6-f01/gate.py', '.github/ain-s01-6-f01/EVIDENCIA_WINDOWS.json', '.github/ain-s01-6-f01/INFORME.md'}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def main(mode):
    spec=importlib.util.spec_from_file_location("historic",ROOT/".github/ain-s01-2-f03/gate.py")
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    git=old.git
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"base incorrecta")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre incorrecto")
    if os.getenv("GITHUB_ACTIONS")=="true":
        require((os.getenv("GITHUB_SHA"),os.getenv("GITHUB_REF"),os.getenv("GITHUB_REPOSITORY"))==(head,"refs/heads/"+BRANCH,"zeldslayer/AIN"),"evento incorrecto")
    before,after=old.inventory(ROOT,BASE),old.inventory(ROOT,head)
    with tempfile.TemporaryDirectory() as t:
        tmp=Path(t)
        data=old.scan(ROOT,head,after,tmp)
        profile=json.loads(data[DIR+"profile.json"])
        require(profile["base_commit"]==BASE,"perfil base")
        added=set(profile["added"]); modified=set(profile["modified"])
        require(added==ADDED and set(after)==set(before)|ADDED,"inventario alterado")
        require(all(after[p][:2]==("100644","blob") for p in added|modified),"modo inesperado")
        require({p for p in before if before[p]!=after[p]}==modified=={"codigo/ain/gui.py","INICIO_SIGUIENTE_CHAT.md"},"blob protegido alterado")
        require({p for p in added if p.startswith("codigo/")}=={"codigo/tests/test_s01_6_f01.py"},"prueba protegida")
        require(set(profile["hashes"])==(added|modified)-{DIR+"profile.json"},"perfil incompleto")
        require(all(hashlib.sha256(data[p]).hexdigest()==h for p,h in profile["hashes"].items()),"hash distinto")
        require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")),"historia modificada")
        old.c01(old.scan(ROOT,BASE,before,tmp) if mode=="entrada" else data,tmp,{"entrada":"85 lotes, 385 registros, 9 pendientes","salida":"86 lotes, 386 registros, 9 pendientes"}[mode])
    print("PASS: PQA S01.6-F01 "+mode+"; no aceptación manual",flush=True)
if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in ("entrada","salida"): raise SystemExit("modo inválido")
    main(sys.argv[1])
