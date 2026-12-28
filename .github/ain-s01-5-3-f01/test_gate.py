import json
import subprocess
from pathlib import Path
import unittest

from gate import (ADDED, MODIFIED, MAIN, BRANCH, REPO, BASE, DIR, PLAN,
                  RESPONSE, CLOSE, RAT, validate_diff, validate_event,
                  validate_population, validate_authorization, validate_profile, validate_supersession)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.base = {**{p: ('100644', 'blob', 'old') for p in MODIFIED},
                     'codigo/ain/catalog.py': ('100644', 'blob', 'protected'),
                     'codigo/tests/test_s01_families.py': ('100644', 'blob', 'protected'),
                     RAT: ('100644', 'blob', 'closed')}
        self.new = {**self.base, **{p: ('100644', 'blob', 'new') for p in ADDED | MODIFIED}}

    def test_exact_diff(self):
        validate_diff(self.base, self.new)

    def test_protected_product(self):
        for path in ('codigo/ain/catalog.py', 'codigo/tests/test_s01_families.py'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                validate_diff(self.base, {**self.new, path: ('100644', 'blob', 'edited')})

    def test_protected_history(self):
        with self.assertRaises(ValueError):
            validate_diff(self.base, {**self.new, RAT: ('100644', 'blob', 'edited')})

    def test_extra_or_missing(self):
        with self.assertRaises(ValueError):
            validate_diff(self.base, {**self.new, 'extra': ('100644', 'blob', 'new')})
        for path in ADDED:
            with self.subTest(path=path), self.assertRaises(ValueError):
                validate_diff(self.base, {p: v for p, v in self.new.items() if p != path})

    def test_mode(self):
        self.new['codigo/tests/test_s01_5_3.py'] = ('100755', 'blob', 'new')
        with self.assertRaises(ValueError):
            validate_diff(self.base, self.new)

    def test_event(self):
        validate_event('push', 'refs/heads/' + BRANCH, REPO, 'abc', MAIN, 'abc')
        for args in [('pull_request', 'refs/heads/' + BRANCH, REPO, 'abc', MAIN, 'abc'),
                     ('push', 'refs/heads/main', REPO, 'abc', MAIN, 'abc'),
                     ('push', 'refs/heads/' + BRANCH, REPO, 'abc', 'other', 'abc'),
                     ('push', 'refs/heads/' + BRANCH, REPO, 'abc', MAIN, 'other')]:
            with self.assertRaises(ValueError):
                validate_event(*args)

    def test_population(self):
        validate_population('entrada', 'PASS: C01 — 81 lotes, 373 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        validate_population('salida', 'PASS: C01 — 82 lotes, 374 registros, 0 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')
        with self.assertRaises(ValueError):
            validate_population('salida', 'PASS: C01 — 82 lotes, 374 registros, 1 pendientes; DO 115/115 (85 explícitos, 30 contextuales)')

    def fixture(self):
        root = Path(__file__).resolve().parents[2]
        return {p: subprocess.check_output(["git", "show", "HEAD:" + p], cwd=root)
                for p in (PLAN, RESPONSE, CLOSE, RAT, 'continuidad/fuentes/AIN-S01-5-3-F01_PROPUESTA.md', "continuidad/cierres/AIN-S01-5-3.json")}

    def test_authorization(self):
        validate_authorization(self.fixture())

    def test_literal_changed(self):
        data = self.fixture()
        data[RESPONSE] += b' extra'
        with self.assertRaises(ValueError):
            validate_authorization(data)

    def test_disposition_changed(self):
        data = self.fixture()
        record = json.loads(data[CLOSE])
        record['resultados'][0]['estado'] = 'pendiente'
        data[CLOSE] = json.dumps(record).encode()
        with self.assertRaises(ValueError):
            validate_authorization(data)

    def test_ratification_changed(self):
        data = self.fixture()
        data[RAT] += b' '
        with self.assertRaises(ValueError):
            validate_authorization(data)

    def test_profile(self):
        data = {p: b'abc' for p in ADDED | MODIFIED}
        fixed = 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
        reference = {'version': 'AIN-S01-GIT-V3-S01.5.3-F01', 'base_commit': BASE, 'main_commit': MAIN,
                     'adiciones': sorted(ADDED), 'modificaciones': sorted(MODIFIED),
                     'sha256_overlay': {p: fixed for p in ADDED | MODIFIED if p != DIR + 'profile.json'}}
        validate_profile(reference, data)
        data['codigo/tests/test_s01_5_3.py'] = b'altered'
        with self.assertRaises(ValueError):
            validate_profile(reference, data)
        data['codigo/tests/test_s01_5_3.py'] = b'abc'
        del reference['sha256_overlay']['codigo/tests/test_s01_5_3.py']
        with self.assertRaises(ValueError):
            validate_profile(reference, data)

    def test_supersession(self):
        root = Path(__file__).resolve().parents[2]
        path = 'codigo/tests/test_s01_5_3.py'
        prior = subprocess.check_output(['git', 'show', BASE + ':' + path], cwd=root)
        current = subprocess.check_output(['git', 'show', 'HEAD:' + path], cwd=root)
        validate_supersession(prior, current)
        for bad in (prior, current + b'\n# altered', current.replace(b'assertEqual', b'assertTrue', 1)):
            with self.assertRaises(ValueError):
                validate_supersession(prior, bad)
