"""Successor negative controls: do not let counts conceal missing evidence."""
import copy
import json
import unittest
import subprocess
from gate import AUTHORITY, DIR, ROOT, validate_semantics

class ClosureTests(unittest.TestCase):
    def setUp(self):
        self.data = {p:subprocess.check_output(["git", "show", "HEAD:" + p], cwd=ROOT) for p in (
            DIR+"MATRIZ_ACEPTACION.json", DIR+"EVIDENCIA_MANUAL.json",
            ".github/ain-s01-6/MATRIZ_CA.json", "continuidad/cierres/AIN-S01-6-MANUAL.json", "continuidad/cierres/AIN-S01-6-CIERRE.json", *AUTHORITY)}
    def change(self, path, edit):
        data = copy.copy(self.data)
        item = json.loads(data[path])
        edit(item)
        data[path] = json.dumps(item).encode()
        with self.assertRaises(ValueError):
            validate_semantics(data)
    def test_exact_acceptance(self):
        validate_semantics(self.data)
    def test_no_missing_ca(self):
        self.change(DIR+"MATRIZ_ACEPTACION.json", lambda j:j["rows"].pop())
    def test_no_visual_pass_for_vm03(self):
        self.change(DIR+"MATRIZ_ACEPTACION.json", lambda j:j["manual"][3].update(resultado="PASS"))
    def test_no_missing_reserve(self):
        self.change(DIR+"MATRIZ_ACEPTACION.json", lambda j:j["reservas_documentales"].pop())
    def test_reject_wrong_native_size(self):
        self.change(DIR+"EVIDENCIA_MANUAL.json", lambda j:j["captures"][0].update(client=[1100,689],central=[1100,689]))
    def test_reject_wrong_commit(self):
        self.change(DIR+"EVIDENCIA_MANUAL.json", lambda j:j.update(commit="0"*40))
    def test_no_pending_manual_disposition(self):
        self.change("continuidad/cierres/AIN-S01-6-MANUAL.json", lambda j:j["resultados"][0].update(estado="pendiente"))
    def test_reserve_contents_not_replaced(self):
        self.change(DIR+"MATRIZ_ACEPTACION.json", lambda j:j["reservas_documentales"][0].update(limite="Otro texto"))
    def test_not_differed_authorization(self):
        self.change("continuidad/cierres/AIN-S01-6-CIERRE.json", lambda j:j["resultados"][0].update(estado="diferido"))
    def test_literal_source_not_replaced(self):
        self.data["continuidad/fuentes/AIN-S01-6-CIERRE_RESPUESTA.md"] = b"Otro texto"
        with self.assertRaises(ValueError):
            validate_semantics(self.data)
