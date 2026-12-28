import unittest
from gate import BASE, BRANCH, ADDED, MODIFIED, validate_diff, validate_event, validate_population, validate_authorization

class GateTests(unittest.TestCase):
    def setUp(self):
        self.base = {**{p:('100644','blob','old') for p in MODIFIED}, 'codigo/domain.py': ('100644','blob','a'), 'historico': ('100644','blob','b')}
        self.candidate = {**self.base, **{p:('100644','blob','c') for p in ADDED|MODIFIED}}
    def test_exact_diff(self):
        validate_diff(self.base,self.candidate)
    def test_product_change(self):
        self.candidate['codigo/domain.py']=('100644','blob','x')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_unexpected_addition(self):
        self.candidate['extra']=('100644','blob','x')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_missing_addition(self):
        del self.candidate[next(iter(ADDED))]
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_wrong_mode(self):
        self.candidate[next(iter(ADDED))]=('100755','blob','c')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_route(self):
        validate_event('push','refs/heads/'+BRANCH,'zeldslayer/AIN','abc','abc',BASE)
    def test_bad_routes_or_head_or_base(self):
        for vals in [('pull_request','refs/heads/'+BRANCH,'zeldslayer/AIN','abc','abc',BASE),
                     ('push','refs/heads/other','zeldslayer/AIN','abc','abc',BASE),
                     ('push','refs/heads/'+BRANCH,'fork/AIN','abc','abc',BASE),
                     ('push','refs/heads/'+BRANCH,'zeldslayer/AIN','abc','def',BASE),
                     ('push','refs/heads/'+BRANCH,'zeldslayer/AIN','abc','abc','bad')]:
            with self.subTest(vals=vals),self.assertRaises(ValueError): validate_event(*vals)
    def test_population(self):
        validate_population('PASS: C01 — 68 lotes, 354 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)\n', 'salida')
        for line in ['67 lotes, 351 registros, 0 pendientes','68 lotes, 354 registros, 1 pendientes','68 lotes, 354 registros, 0 pendientes; DO 114/115']:
            with self.assertRaises(ValueError): validate_population(line,'salida')
    def test_authorization(self):
        validate_authorization(b'**S01.3-DP01**  Si\n**S01.3-DP02**  A\n**S01.3-DP03**  Si\n')
        with self.assertRaises(ValueError): validate_authorization(b'**S01.3-DP02** B')
