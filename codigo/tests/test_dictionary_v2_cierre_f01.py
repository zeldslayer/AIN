"""H01: reject unrepresentable positive revisions at the public claim seam."""
from pathlib import Path
import tempfile
import unittest

from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import PROVENANCE, RAW


class DictionaryV2CierreF01Tests(unittest.TestCase):
    def test_h01_nonexistent_positive_revision_outside_sqlite_range(self):
        context = {
            'ai': {'state': 'known', 'literal': 'SyntheticAI'},
            'family': {'state': 'known', 'literal': 'Roads'},
            'elevation': {'state': 'unknown', 'literal': None},
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'synthetic.sqlite3'
            with CatalogV3(path) as catalog:
                catalog.import_source(RAW, PROVENANCE, 0)
                before = catalog.query_revision(1)
                property_id = before['definitions'][0]['property_id']
                expected = dict(revision=1, claims=())
                for revision in (2**63 - 1, 2**63, 2**100):
                    with self.subTest(revision=revision):
                        with self.assertRaisesRegex(KeyError, 'Revisión de diccionario inexistente'):
                            catalog.query_claims(revision, property_id, context)
                        self.assertEqual(catalog.query_claims('latest', property_id, context), expected)
                        self.assertEqual(catalog.query_revision('latest'), before)
                for invalid in (0, -1, True, 1.0, '1'):
                    with self.subTest(invalid=invalid):
                        with self.assertRaises(ValueError):
                            catalog.query_claims(invalid, property_id, context)
                with self.assertRaisesRegex(KeyError, 'Propiedad activa fuera de revisión'):
                    catalog.query_claims(1, 'nonexistent-property', context)
                self.assertEqual(catalog.query_claims(1, property_id, context), expected)
            with CatalogV3(path) as catalog:
                self.assertEqual(catalog.query_revision('latest'), before)
                self.assertEqual(catalog.query_claims('latest', property_id, context), expected)
