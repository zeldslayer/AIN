"""Replay F01 sealed profile, then exercise the successor documentary gate."""
from pathlib import Path
import os
import subprocess
import sys
from gate import BASE, main as verify
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/".github/ain-s01-5-f01"))
from replay import exact_checkout

def main():
    verify("entrada")
    with exact_checkout(ROOT, BASE) as (view, env):
        env.update(GITHUB_SHA=BASE,GITHUB_REF="refs/heads/ain-s01/s01-6-f01",GITHUB_EVENT_NAME="push",GITHUB_REPOSITORY="zeldslayer/AIN")
        subprocess.run([sys.executable,"-B",".github/ain-s01-6-f01/run_ci.py"],cwd=view,env=env,check=True)
    subprocess.run([sys.executable,"-B","-c","import unittest,sys; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('.github/ain-s01-6-cierre',pattern='test_gate.py')); sys.exit(0 if r.wasSuccessful() and r.testsRun==10 and not r.skipped else 1)"],cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"),check=True)
    verify("salida")
    print("PASS: replay F01 371 controles históricos y 110 pruebas de producto, 10 controles sucesores, C01 87/387/0",flush=True)

if __name__ == "__main__":
    main()
