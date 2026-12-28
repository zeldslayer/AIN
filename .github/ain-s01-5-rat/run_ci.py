"""Ratification CI: replay exact F01 and run successor controls."""
from pathlib import Path
import sys
import subprocess
from gate import BASE, main as verify
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.github/ain-s01-5-f01'))
from replay import exact_checkout

def main():
    verify('entrada')
    with exact_checkout(ROOT, BASE) as (view, env):
        env.update(GITHUB_SHA=BASE,GITHUB_REF='refs/heads/ain-s01/s01-5-f01',GITHUB_EVENT_NAME='push')
        print('REPLAY histórico F01: '+BASE,flush=True)
        subprocess.run([sys.executable,'-B','.github/ain-s01-5-f01/run_ci.py'],cwd=view,env=env,check=True)
    script=("import sys,unittest; "
            "expected={'test_disposition_changed','test_event','test_exact_diff','test_extra_or_missing','test_history_protected','test_literal_changed','test_mode','test_plan_changed','test_population','test_product_protected','test_profile','test_ratification','test_source_changed'}; "
            "suite=unittest.defaultTestLoader.discover('.',pattern='test_gate.py'); "
            "found=[t.id() for group in suite for case in group for t in case]; "
            "sys.exit(1) if len(found)!=13 or set(found)!={'test_gate.GateTests.'+n for n in expected} else None; "
            "result=unittest.TextTestRunner(verbosity=2).run(suite); "
            "sys.exit(0 if result.wasSuccessful() and result.testsRun==13 and not result.skipped else 1)")
    subprocess.run([sys.executable,'-B','-c',script],cwd=ROOT/'.github/ain-s01-5-rat',check=True)
    verify('salida')
    print('PASS: S01.5.1-RAT; 93 producto + 192 controles históricos + 13 RAT = 298',flush=True)

if __name__=='__main__': main()
