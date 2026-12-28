"""Replay RAT exactly, then verify the additive product and successor gate."""
from pathlib import Path
import json
import subprocess
import sys

from gate import BASE, main as verify

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.github/ain-s01-5-f01'))
from replay import exact_checkout

PRODUCT = {
    'test_contract_only_roads_and_quays',
    'test_neutral_context_and_invalid_contract',
    'test_revision_is_explicit_and_historical',
    'test_rejects_missing_and_fabricated_revision_selection',
    'test_ground_only_for_real_road_in_road_context',
    'test_alternation_and_no_write_preserve_classification_and_history',
    'test_props_and_decals_are_not_reclassified_in_neutral_context',
}
GATE = {
    'test_exact_diff', 'test_protected_product', 'test_protected_history',
    'test_extra_or_missing', 'test_mode', 'test_event', 'test_population',
    'test_authorization', 'test_literal_changed', 'test_disposition_changed',
    'test_ratification_changed', 'test_profile',
}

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


def main():
    verify('entrada')
    with exact_checkout(ROOT, BASE) as (view, env):
        env.update(GITHUB_SHA=BASE, GITHUB_REF='refs/heads/ain-s01/s01-5-rat', GITHUB_EVENT_NAME='push')
        print('REPLAY histórico RAT: ' + BASE, flush=True)
        subprocess.run([sys.executable, '-B', '.github/ain-s01-5-rat/run_ci.py'],
                       cwd=view, env=env, check=True)
        old = identities(view / 'codigo', 'tests', 'test_*.py')
    current = identities(ROOT / 'codigo', 'tests', 'test_*.py')
    added = {'test_s01_5_2.CommonQueryTests.' + name for name in PRODUCT}
    if len(old) != 93 or len(set(old)) != 93 or len(current) != 100 or set(current) != set(old) | added:
        raise SystemExit('Identidades de producto distintas')
    print('PASS: 93 identidades históricas + 7 S01.5.2', flush=True)
    run_suite(ROOT / 'codigo', 'tests', 'test_*.py', 100)
    gate_dir = ROOT / '.github/ain-s01-5-2'
    found = identities(gate_dir, '.', 'test_gate.py')
    if len(found) != len(GATE) or set(found) != {'test_gate.GateTests.' + name for name in GATE}:
        raise SystemExit('Identidades de controles sucesores distintas')
    run_suite(gate_dir, '.', 'test_gate.py', len(GATE))
    verify('salida')
    print('PASS: S01.5.2; 100 producto + 205 controles históricos + 12 sucesores = 317', flush=True)


if __name__ == '__main__':
    main()
