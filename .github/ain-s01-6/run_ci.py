"""Replay exact R2 plus new documentary gate; do not represent pending manual as pass."""
from pathlib import Path
import subprocess
import sys
from gate import BASE, main as verify

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.github/ain-s01-5-f01'))
from replay import exact_checkout

def main():
    verify('entrada')
    with exact_checkout(ROOT,BASE) as (view,env):
        env.update(GITHUB_SHA=BASE,GITHUB_REF='refs/heads/ain-s01/s01-5-cierre-r2',GITHUB_EVENT_NAME='push')
        subprocess.run([sys.executable,'-B','.github/ain-s01-5-cierre-r2/run_ci.py'],cwd=view,env=env,check=True)
    folder=ROOT/'.github/ain-s01-6'
    subprocess.run([sys.executable,'-B','-c',
        "import unittest, sys; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('.',pattern='test_gate.py')); sys.exit(0 if r.wasSuccessful() and r.testsRun==6 and not r.skipped else 1)"],cwd=folder,check=True)
    verify('salida')
    print('PASS: S01.6 espera; 365 controles previos + 6 gate = 371; 9 manuales pendientes',flush=True)
if __name__=='__main__': main()
