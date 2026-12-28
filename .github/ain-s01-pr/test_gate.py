"""Regression boundary: allowed Git overlay and explicit PR base, not product."""
import unittest
from gate import ADDED, MODIFIED, MAIN, validate_diff, validate_pr_base

class PreparationGateTests(unittest.TestCase):
    def setUp(self):
        self.base={p:('100644','blob','old') for p in MODIFIED}
        self.base['codigo/ain/domain.py']=('100644','blob','protected')
        self.base['.github/ain-s01/gate.py']=('100644','blob','protected')
        self.base['continuidad/cierres/AIN-S01-RATIFICACION.json']=('100644','blob','protected')
        self.candidate=dict(self.base)
        self.candidate.update({p:('100644','blob','new') for p in MODIFIED|ADDED})
    def test_exact_overlay(self):
        validate_diff(self.base,self.candidate)
    def test_product_change_rejected(self):
        self.candidate['codigo/ain/domain.py']=('100644','blob','changed')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_v3_profile_change_rejected(self):
        self.candidate['.github/ain-s01/gate.py']=('100644','blob','changed')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_sealed_ratification_change_rejected(self):
        self.candidate['continuidad/cierres/AIN-S01-RATIFICACION.json']=('100644','blob','changed')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_missing_or_extra_rejected(self):
        original=dict(self.candidate)
        del self.candidate[next(iter(ADDED))]
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
        self.candidate=original
        self.candidate['extra']=('100644','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_mode_change_rejected(self):
        self.candidate[next(iter(ADDED))]=('100755','blob','new')
        with self.assertRaises(ValueError): validate_diff(self.base,self.candidate)
    def test_wrong_pr_base_rejected(self):
        validate_pr_base(MAIN)
        with self.assertRaises(ValueError): validate_pr_base('0'*40)

if __name__=='__main__':
    unittest.main()
