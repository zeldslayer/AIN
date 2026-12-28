"""Replay F01 exactly, verify documentary closure on current SHA."""
from pathlib import Path
import subprocess
import sys
from gate import BASE, main as verify
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.github/ain-s01-5-f01'))
from replay import exact_checkout
import json

DISCOVER = """
import json, sys, unittest
def walk(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from walk(item)
        else:
            yield item.id()
suite = unittest.defaultTestLoader.discover(sys.argv[1], pattern=sys.argv[2])
print(json.dumps(sorted(walk(suite))))
"""
RUN = """
import sys, unittest
suite = unittest.defaultTestLoader.discover(sys.argv[1], pattern=sys.argv[2])
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() and result.testsRun == int(sys.argv[3]) and not result.skipped else 1)
"""


def identities(cwd, path, pattern):
    output = subprocess.check_output([sys.executable, '-B', '-c', DISCOVER, path, pattern],
                                     cwd=cwd, text=True, encoding='utf-8')
    return json.loads(output.splitlines()[-1])


def run_suite(cwd, path, pattern, expected):
    subprocess.run([sys.executable, '-B', '-W', 'always::ResourceWarning', '-c', RUN,
                    path, pattern, str(expected)], cwd=cwd, check=True)


GATE={'test_diff','test_scope','test_event','test_population','test_authorization',
      'test_literal','test_disposition','test_matrix','test_reservation','test_matrix_evidence',
      'test_ci','test_ci_failed','test_ci_lost_test','test_profile'}

def main():
    verify('entrada')
    with exact_checkout(ROOT, BASE) as (view, env):
        env.update(GITHUB_SHA=BASE,GITHUB_REF='refs/heads/ain-s01/s01-5-3-f01',GITHUB_EVENT_NAME='push')
        subprocess.run([sys.executable,'-B','.github/ain-s01-5-3-f01/run_ci.py'],cwd=view,env=env,check=True)
        old=identities(view/'codigo','tests','test_*.py')
    new=identities(ROOT/'codigo','tests','test_*.py')
    if len(old)!=108 or len(set(old))!=108 or old!=new:
        raise SystemExit('identidades de producto distintas')
    print('PASS: 108 identidades históricas intactas',flush=True)
    folder=ROOT/'.github/ain-s01-5-cierre-r2'
    found=identities(folder,'.','test_gate.py')
    if len(found)!=len(GATE) or set(found)!={'test_gate.GateTests.'+n for n in GATE}:
        raise SystemExit('identidades gate distintas')
    run_suite(folder,'.','test_gate.py',len(GATE))
    verify('salida')
    print('PASS: S01.5-CIERRE-R2; 108 producto + 243 históricos + 14 controles R2 = 365',flush=True)

if __name__=='__main__': main()
