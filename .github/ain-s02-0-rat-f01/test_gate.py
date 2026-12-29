import json
import unittest

from gate import (ADDED, MODIFIED, AUTH, AUTH_TEXT, CLOSE, PLAN, IDS,
                  sha, validate_diff, verify_authorization, route)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.before = {p: ("100644", "blob", "a") for p in MODIFIED | {
            ".github/ain-s02-0-rat/gate.py", "continuidad/cierres/AIN-S02-0-RAT.json", "codigo/ain/domain.py"}}
        self.after = {**self.before, **{p: ("100644", "blob", "b") for p in ADDED | MODIFIED}}
        raw = (AUTH_TEXT+"\n").encode()
        ref = {"ruta": AUTH, "sha256": sha(raw), "desde": 1, "hasta": 1}
        self.closure = {"lote": "AIN-S02-0-RAT-F01", "texto_respuesta": AUTH_TEXT, "respuesta": ref,
                        "resultados": [{"id": i, "estado": "aprobacion_explicita", "evidencia": ref} for i in IDS]}
        self.data = {AUTH: raw, CLOSE: json.dumps(self.closure).encode(),
                     PLAN: json.dumps({"lote": "AIN-S02-0-RAT-F01", "ids_esperados": IDS,
                                      "decisiones": [{"id": i} for i in IDS]}).encode()}

    def test_exact(self):
        validate_diff(self.before, self.after)
        verify_authorization(self.data)

    def test_protected_and_extra(self):
        for p in self.before.keys()-MODIFIED:
            with self.subTest(p=p):
                bad = dict(self.after, **{p: ("100644", "blob", "bad")})
                with self.assertRaises(ValueError):
                    validate_diff(self.before, bad)
        with self.assertRaises(ValueError):
            validate_diff(self.before, dict(self.after, extra=("100644", "blob", "bad")))

    def test_partial(self):
        self.closure["resultados"].pop()
        self.data[CLOSE] = json.dumps(self.closure).encode()
        with self.assertRaises(ValueError):
            verify_authorization(self.data)

    def test_route(self):
        env = dict(GITHUB_EVENT_NAME="push", GITHUB_REPOSITORY="zeldslayer/AIN",
                   GITHUB_REF="refs/heads/ain-s02/s02-0-rat", GITHUB_SHA="head")
        route(env, "head")
        env["GITHUB_REF"] = "refs/heads/main"
        with self.assertRaises(ValueError):
            route(env, "head")
