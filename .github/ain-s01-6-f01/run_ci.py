"""Replay 371 historical controls then run the full 110-test candidate."""
from pathlib import Path
import os,sys,subprocess
from gate import BASE,main as verify
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/".github/ain-s01-5-f01"))
from replay import exact_checkout
def main():
    verify("entrada")
    with exact_checkout(ROOT,BASE) as (view,env):
        env.update(GITHUB_SHA=BASE,GITHUB_REF="refs/heads/ain-s01/s01-6",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN")
        subprocess.run([sys.executable,"-B",".github/ain-s01-6/run_ci.py"],cwd=view,env=env,check=True)
    env=dict(os.environ,QT_QPA_PLATFORM="offscreen",PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([sys.executable,"-B","-W","always::ResourceWarning","-c","import unittest,sys; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('tests')); sys.exit(0 if r.wasSuccessful() and r.testsRun==110 and not r.skipped else 1)"],cwd=ROOT/"codigo",env=env,check=True)
    verify("salida")
    print("PASS: 371 controles históricos reproducidos y 110 pruebas candidatas; manual pendiente",flush=True)
if __name__=="__main__": main()
