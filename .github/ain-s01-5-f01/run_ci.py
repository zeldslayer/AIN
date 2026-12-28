"""F01: preserve sealed S01.5.1 and replay its full CI with exact-byte checkout."""
from pathlib import Path
import subprocess
import sys
from replay import exact_checkout
from gate import BASE, verify

ROOT = Path(__file__).resolve().parents[2]

def main():
    verify('entrada')
    script = ("import sys, unittest; "
              "suite=unittest.defaultTestLoader.loadTestsFromName("
              "'test_replay.ReplayTests.test_pending_with_crlf_config_preserves_sealed_blob_hashes'); "
              "result=unittest.TextTestRunner(verbosity=2).run(suite); "
              "sys.exit(0 if result.wasSuccessful() and result.testsRun==1 and not result.skipped else 1)")
    subprocess.run([sys.executable, '-B', '-c', script],
                   cwd=ROOT/'.github/ain-s01-5-f01', check=True)
    # The historic runner expects its original event/HEAD. Replay those inputs
    # only in this child process; verify() checks the real successor event.
    with exact_checkout(ROOT, BASE) as (view, env):
        env.update(GITHUB_SHA=BASE, GITHUB_REF='refs/heads/ain-s01/s01-5-plan',
                   GITHUB_EVENT_NAME='push')
        print('REPLAY histórico S01.5.1: '+BASE+'; core.autocrlf=false', flush=True)
        subprocess.run([sys.executable, '-B', '.github/ain-s01-5-plan/run_ci.py'],
                       cwd=view, env=env, check=True)
    verify('salida')
    print('PASS: F01; 93 producto + 191 controles históricos + 1 regresión F01 = 285', flush=True)

if __name__ == '__main__':
    main()
