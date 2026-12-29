"""S02.2 entry F01: only replay transport changes; all historical gates remain sealed."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from independent_replay import checkpoint

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/".github/ain-s02-0-rat-f01"))
import gate as previous
old=previous.old
require,git=old.require,old.git
BASE="7cb9cf9b562e910978afc44b1a4196f6010c6619"
TREE="a6334d38ccd90bbaa1200de29779a4a96a13348a"
E07="fdf8b7b51865669ace32193220b2b774e45a9e7c"
MAIN=previous.MAIN
D=".github/ain-s02-2-entrada-f01/"
DOC="especificacion/ux/AIN-S02_2_ENTRADA_F01.md"
PROFILE=D+"profile.json"
RECORD=D+"REGISTRO_REVISION.json"
ADDED={D+"gate.py",D+"independent_replay.py",D+"test_replay.py",D+"TDD.txt",DOC,PROFILE,RECORD}
MODIFIED={".github/workflows/ain-ci.yml","INICIO_SIGUIENTE_CHAT.md"}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(mode):
    head=git(ROOT,"rev-parse","HEAD").decode().strip()
    require(git(ROOT,"rev-parse",BASE+"^{tree}").decode().strip()==TREE,"árbol base")
    require(git(ROOT,"rev-parse","refs/remotes/origin/main").decode().strip()==MAIN,"main cambió")
    require(git(ROOT,"rev-list","--parents","-n","1",head).decode().split()==[head,BASE],"padre")
    if os.getenv("GITHUB_ACTIONS")=="true":
        require(tuple(os.getenv(k) for k in ("GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_REF","GITHUB_SHA"))==("push","zeldslayer/AIN","refs/heads/ain-s02/s02-2-entrada-f01",head),"ruta F01")
    before,after=old.inventory(ROOT,BASE),old.inventory(ROOT,head)
    require(set(after)==set(before)|ADDED and not ADDED&set(before),"inventario")
    require({p for p in before if before[p]!=after[p]}==MODIFIED,"ruta protegida")
    require(all(after[p][:2]==("100644","blob") for p in ADDED|MODIFIED),"modo")
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        data=old.scan(ROOT,BASE if mode=="entrada" else head,before if mode=="entrada" else after,tmp)
        if mode=="salida":
            require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")),"historia")
            expected=dict(base_commit=BASE,base_tree=TREE,added=sorted(ADDED),modified=sorted(MODIFIED),hashes={p:sha(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
            require(json.loads(data[PROFILE])==expected,"perfil")
            rec=json.loads(data[RECORD])
            require(rec["base_commit"]==BASE and rec["base_tree"]==TREE and set(rec["cambios"])==ADDED|MODIFIED,"registro")
            for p,item in rec["cambios"].items():
                require(item["accion"]==("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(),"registro ruta")
            for axis in ("revision_estandares","revision_especificacion"):
                require(rec[axis]["estado"]=="PASS" and rec[axis]["hallazgos_materiales_abiertos"]==[] and rec[axis]["evidencia"].strip(),"revisión")
        old.c01(data,tmp,"96 lotes, 429 registros, 0 pendientes")
    print("PASS: PQA S02.2 F01 "+mode,flush=True)

def replay():
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN")
    entry_env=dict(env,GITHUB_REF="refs/heads/ain-s02/s02-2-entrada",GITHUB_SHA=BASE)
    e07_env=dict(env,GITHUB_REF="refs/heads/ain-s02/s02-1-mt01-e07",GITHUB_SHA=E07)
    # Reproduce original gate's exact verify calls, separated from its failed transport.
    with checkpoint(ROOT,BASE,MAIN,entry_env) as entry:
        def entry_verify(mode):
            cmd="import runpy; runpy.run_path('.github/ain-s02-2-entrada/gate.py')['verify']("+repr(mode)+")"
            subprocess.run([sys.executable,"-B","-c",cmd],cwd=entry,env=entry_env,check=True)
        entry_verify("entrada")
        # Independent object store resets depth; all E07 and earlier tests run unmodified.
        with checkpoint(ROOT,E07,MAIN,e07_env) as e07:
            subprocess.run([sys.executable,"-B",".github/ain-s02-1-mt01-e07/gate.py"],cwd=e07,env=e07_env,check=True)
        entry_verify("salida")

def main():
    verify("entrada")
    cmd=("import unittest,sys; r=unittest.TextTestRunner(verbosity=2).run("
         "unittest.defaultTestLoader.discover("+repr(D)+",pattern='test_replay.py')); "
         "sys.exit(0 if r.wasSuccessful() and r.testsRun==1 and not r.skipped else 1)")
    subprocess.run([sys.executable,"-B","-c",cmd],cwd=ROOT,check=True)
    replay()
    verify("salida")
    print("PASS: 518 históricos + 1 F01 = 519; C01 96/429/0; reservas abiertas; sin implementación",flush=True)

if __name__=="__main__":
    main()
