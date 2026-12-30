"""H01: portability of exact conversion through the public CatalogV3 seam."""
import os
import subprocess
import sys
import unittest
from pathlib import Path

from ain.catalog_v3 import CatalogV3
import test_dictionary_v34


def verify_additional_cases():
    # Fixtures reuse the public V3.4 seed, not the conversion algorithm.
    fixture = test_dictionary_v34.DictionaryV34Tests()
    fixture.setUp()
    try:
        for kind, value, numerator, denominator, expected in (
            ('decimal', '-0.' + '0'*4500 + '1', '1', '2', '-0.' + '0'*4501 + '5'),
            ('int', '-1', '1', '9'*4501, '-1/' + '9'*4501),
            ('decimal', '0.5', '1'+'0'*4500, '1', '5'+'0'*4499),
        ):
            with CatalogV3(fixture.path) as catalog:
                action = fixture.seed(catalog, kind, value, numerator, denominator)
                before = catalog.query_semantic_revision(3)
                catalog.publish_semantic_revision(3, [action], 'derive')
                claims = catalog.query_semantic_revision(4)['claims']
                fixture.assertEqual(claims[0], before['claims'][0])
                fixture.assertEqual(claims[1]['metric_text'], expected)
                fixture.assertEqual(claims[1]['factor_num'], numerator)
                fixture.assertEqual(claims[1]['factor_den'], denominator)
                fixture.assertEqual(claims[1]['value_text'], value)
            with CatalogV3(fixture.path) as catalog:
                fixture.assertEqual(catalog.query_semantic_revision(4)['claims'], claims)
            fixture.path.unlink()
    finally:
        fixture.doCleanups()


class DictionaryV34F01Tests(unittest.TestCase):
    def test_h01_exact_conversion_without_decimal_accelerator(self):
        script = """
import sys, unittest
sys.modules['_decimal'] = None
from decimal import Decimal
from _pydecimal import Decimal as PythonDecimal
assert Decimal is PythonDecimal
from test_dictionary_v34_f01 import verify_additional_cases
limit = sys.get_int_max_str_digits()
assert 0 < limit < 4401
suite = unittest.defaultTestLoader.loadTestsFromName(
    'test_dictionary_v34.DictionaryV34Tests.test_t09_long_lexemes_and_distinct_factors')
suite.addTest(unittest.FunctionTestCase(verify_additional_cases))
result = unittest.TextTestRunner(verbosity=2).run(suite)
assert sys.get_int_max_str_digits() == limit
raise SystemExit(0 if result.wasSuccessful() and result.testsRun == 2 else 1)
"""
        root = Path(__file__).resolve().parents[1]
        env = dict(os.environ, PYTHONPATH=str(root / 'tests'), PYTHONINTMAXSTRDIGITS='4300')
        completed = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                   env=env, capture_output=True, text=True, timeout=60)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
