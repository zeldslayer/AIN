"""Replay S01.5.2 exactly, then verify the additive product and successor gate."""
from pathlib import Path
import json
import subprocess
import sys

from gate import BASE, main as verify

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.github/ain-s01-5-f01'))
from replay import exact_checkout

PRODUCT = {'test_declaration_rejects_equal_python_values_with_different_json_payload', 'test_variant_and_nsw_declarations_require_authoritative_revision', 'test_five_contracts_and_dimensions', 'test_classification_explicit_states_and_historical_absence', 'test_five_assets_historical_queries_preserve_real_publication_references', 'test_ai_observation_gate_preserves_conflicts_and_context', 'test_availability_manual_production_and_owner_destinations'}
GATE = {
    'test_exact_diff', 'test_protected_product', 'test_protected_history',
    'test_extra_or_missing', 'test_mode', 'test_event', 'test_population',
    'test_authorization', 'test_literal_changed', 'test_disposition_changed',
    'test_ratification_changed', 'test_profile', 'test_supersession',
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
        env.update(GITHUB_SHA=BASE, GITHUB_REF='refs/heads/ain-s01/s01-5-2', GITHUB_EVENT_NAME='push')
        print('REPLAY histórico S01.5.2: ' + BASE, flush=True)
        subprocess.run([sys.executable, '-B', '.github/ain-s01-5-2/run_ci.py'],
                       cwd=view, env=env, check=True)
        old = identities(view / 'codigo', 'tests', 'test_*.py')
    current = identities(ROOT / 'codigo', 'tests', 'test_*.py')
    added = {'test_s01_5_3.IntegratedQueryTests.' + name for name in PRODUCT}
    if len(old) != 100 or len(set(old)) != 100 or len(current) != 107 or set(current) != set(old) | added:
        raise SystemExit('Identidades de producto distintas')
    print('PASS: 100 identidades históricas + 7 S01.5.3', flush=True)
    run_suite(ROOT / 'codigo', 'tests', 'test_*.py', 107)
    gate_dir = ROOT / '.github/ain-s01-5-3'
    found = identities(gate_dir, '.', 'test_gate.py')
    if len(found) != len(GATE) or set(found) != {'test_gate.GateTests.' + name for name in GATE}:
        raise SystemExit('Identidades de controles sucesores distintas')
    run_suite(gate_dir, '.', 'test_gate.py', len(GATE))
    verify('salida')
    print('PASS: S01.5.3; 107 producto + 217 controles históricos + 13 sucesores = 337', flush=True)


if __name__ == '__main__':
    main()
