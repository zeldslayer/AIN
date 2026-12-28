import unittest

from ain import families


class FamilyContractTests(unittest.TestCase):
    def test_road_and_quay_have_distinct_divisions(self):
        road = families.contract_for("Roads")
        quay = families.contract_for("Quays")
        self.assertEqual((road.name, road.division), ("Roads", "Roads"))
        self.assertEqual((quay.name, quay.division), ("Quays", "Auxiliary Networks"))

    def test_family_catalog_keeps_four_divisions_and_five_network_families(self):
        self.assertEqual(families.catalog_divisions(),
                         ("Roads", "Auxiliary Networks", "Props", "Decals"))
        self.assertEqual(families.families_for_division("Roads"), ("Roads",))
        self.assertEqual(families.families_for_division("Auxiliary Networks"),
                         ("Quays", "Flood Walls", "Canals", "Fences"))
        for division in ("Props", "Decals"):
            self.assertEqual(families.families_for_division(division), ())
            with self.assertRaises(ValueError):
                families.contract_for(division)
        with self.assertRaises(ValueError):
            families.families_for_division("unknown")
        for name in ("Flood Walls", "Canals", "Fences"):
            self.assertEqual(families.contract_for(name).division, "Auxiliary Networks")

    def test_road_quay_applicability_and_contextual_half_width(self):
        road = families.contract_for("Roads")
        quay = families.contract_for("Quays")
        for field in ("W", "HW", "PW", "C"):
            self.assertEqual(road.parameter(field).applicability, "applicable")
        self.assertEqual(road.parameter("HW").meaning, "semiancho")
        self.assertEqual(quay.parameter("HW").applicability, "applicable")
        self.assertEqual(quay.parameter("HW").meaning, "Corner Radius")
        self.assertEqual(quay.parameter("PW").applicability, "raw_only")
        for field in ("W", "C"):
            self.assertEqual(quay.parameter(field).applicability, "not_applicable")
        self.assertTrue(road.road_geometry)
        self.assertFalse(quay.road_geometry)

    def test_flood_walls_canals_and_fences_do_not_inherit_road_rules(self):
        for name in ("Flood Walls", "Canals"):
            with self.subTest(name=name):
                contract = families.contract_for(name)
                self.assertEqual(contract.parameter("HW").meaning, "semiancho")
                self.assertEqual(contract.parameter("HW").applicability, "applicable")
                self.assertEqual(contract.parameter("PW").applicability, "raw_only")
                for field in ("W", "C"):
                    self.assertEqual(contract.parameter(field).applicability, "not_applicable")
                self.assertFalse(contract.road_geometry)
        fence = families.contract_for("Fences")
        for field in ("W", "HW", "PW", "C"):
            rule = fence.parameter(field)
            self.assertEqual(rule.applicability, "unknown")
            self.assertIsNone(rule.meaning)
            self.assertTrue(rule.reason)
        self.assertFalse(fence.road_geometry)

    def test_parameter_validation_rejects_inapplicable_and_unobserved_fields(self):
        road = families.contract_for("Roads")
        self.assertEqual(road.require_applicable("C").meaning, "ancho central")
        for name in ("Quays", "Flood Walls", "Canals"):
            contract = families.contract_for(name)
            self.assertEqual(contract.require_applicable("HW").applicability, "applicable")
            for field in ("C", "W", "PW"):
                with self.subTest(name=name, field=field), self.assertRaises(ValueError):
                    contract.require_applicable(field)
        for field in ("HW", "PW", "W", "C"):
            with self.assertRaises(ValueError):
                families.contract_for("Fences").require_applicable(field)
        with self.assertRaises(ValueError):
            road.require_applicable("invalid")

    def test_road_rule_dispatch_rejects_all_auxiliary_families(self):
        self.assertIsNone(families.contract_for("Roads").require_road_geometry())
        for name in ("Quays", "Flood Walls", "Canals", "Fences"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                families.contract_for(name).require_road_geometry()
