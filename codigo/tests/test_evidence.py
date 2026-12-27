from dataclasses import replace
from pathlib import Path
import tempfile
import unittest
from ain.catalog import Catalog
from ain.domain import Candidate
from ain.evidence import Source, Measure, derive_widths


def source():
    return Source('fixture:IT-01', 'Fuente sintética IT (no normativa)', 'demo 1',
                  'p. 2 / tabla A', 'IT; sección hipotética', '2026-12-09')


def measure(value='3.75', **changes):
    fields = dict(source=source(), original=value, unit='m', meaning='ancho neto',
                  context='Carril hipotético', nominal_width=True, method='truncamiento',
                  reason='Adaptación sintética P13', minimum=value)
    fields.update(changes)
    return Measure(**fields)


class EvidenceTests(unittest.TestCase):
    def test_nominal_and_derived_at01(self):
        lane, edge = measure(), measure('1.25')
        self.assertEqual((lane.original, lane.exact_m, lane.nominal_m), ('3.75', '3.75', '3.7'))
        self.assertEqual(edge.nominal_m, '1.2')
        self.assertEqual(derive_widths(['1.2', '1.2'], '-1.25').total_m, '2.4')
        spans = derive_widths(['1.2', '3.7', '1.2'], '-3.05')
        self.assertEqual(spans.centers_m, ('-2.45', '0', '2.45'))
        self.assertEqual(spans.total_m, '6.1')
        self.assertEqual(lane.diagnostic, 'No conformidad exacta: submínimo documentado')
        self.assertIn('no acreditada', lane.regional_status)

    def test_exact_conversion_and_non_nominal_values(self):
        from ain.evidence import calculated_pw
        observation = measure('12.00', unit='ft', nominal_width=False, method='sin adaptación', donor=True, minimum=None)
        self.assertEqual((observation.original, observation.exact_m, observation.nominal_m), ('12.00', '3.6576', None))
        self.assertEqual(measure('12.00', unit='ft', minimum=None).nominal_m, '3.6')
        vertical = measure('-0.15', meaning='cota vertical', nominal_width=False, method='sin adaptación', minimum=None)
        self.assertEqual(vertical.exact_m, '-0.15')
        self.assertIsNone(vertical.nominal_m)
        precise = measure('0.12345678901234567890123456789', unit='ft', nominal_width=False, method='sin adaptación', minimum=None)
        self.assertEqual(precise.exact_m, '0.037629629290962962929096296292872')
        self.assertEqual(derive_widths(['1.25', '3.75']).half_m, '2.5')
        self.assertEqual(derive_widths(['1.25']).centers_m, ('0.625',))
        self.assertEqual(calculated_pw('8.125', '5.25'), '1.4375')
        for changes in (dict(donor=True), dict(meaning='cota vertical'), dict(original=3.75), dict(original='NaN'), dict(original='-1'), dict(method='sin adaptación')):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                measure(**changes)
        alternative = measure(method='deliberada', manual_m='3.8')
        self.assertEqual(alternative.nominal_m, '3.8')
        self.assertIn('no acreditada', alternative.regional_status)

    def test_evidence_revision_reopens_with_raw_and_source(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'catalog.sqlite3'
            with Catalog(path) as catalog:
                first = catalog.create(Candidate('Roads', 'SYNTHETIC AIN-01', 'fixture'))
                m = measure('3.750')
                second = catalog.confirm(first.as_id, 1, replace(first.candidate, evidence=(m, measure('1.25'))))
                self.assertEqual(second.revision, 2)
                self.assertEqual(catalog.confirm(first.as_id, 2, second.candidate), second)
            with Catalog(path) as catalog:
                self.assertEqual(catalog.get(first.as_id, 1), first)
                restored = catalog.get(first.as_id)
                self.assertEqual(restored, second)
                self.assertEqual(restored.candidate.evidence[0].original, '3.750')
                self.assertEqual(restored.candidate.evidence[0].source.locator, 'p. 2 / tabla A')
                self.assertEqual(restored.candidate.evidence[0].nominal_m, '3.7')
                self.assertEqual(restored.production_state, 'Propuesto')
                third = catalog.confirm(first.as_id, 2, replace(restored.candidate, name='Edited'))
                self.assertEqual(third.candidate.evidence, restored.candidate.evidence)
                with self.assertRaises(ValueError):
                    catalog.confirm(first.as_id, 2, first.candidate)
                self.assertEqual(catalog.get(first.as_id), third)
