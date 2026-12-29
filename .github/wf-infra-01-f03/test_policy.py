"""F03 regressions at the workflow and runtime-report interfaces."""
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
BASE = "5c5e427c07b7d41b655c1d190aeb734004128e07"
WORKFLOW = ".github/workflows/ain-ci.yml"
BRANCH = "wf-infra-01/f03-python315"
ROUTE = "      INFRA_F03: ${{ github.event_name == 'push' && github.repository == 'zeldslayer/AIN' && github.ref_name == 'wf-infra-01/f03-python315' }}\n"
STEP = ("      - name: PQA-01 WF-INFRA-01-F03\n"
        "        if: env.INFRA_F03 == 'true'\n"
        "        run: python -B .github/wf-infra-01-f03/gate.py\n")
PIP_STEP = ("      - name: Normalizar pip\n"
            "        run: python -m pip install pip==26.3.1\n")


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.base_path = os.getenv("AIN_F03_BASE_WORKFLOW") if os.getenv("GITHUB_ACTIONS") != "true" else None
        self.workflow = ((ROOT / WORKFLOW).read_bytes() if self.base_path else
                         subprocess.check_output(["git", "show", "HEAD:" + WORKFLOW], cwd=ROOT)).decode("utf-8")

    def test_python_exact_bilateral(self):
        self.assertEqual(re.findall(r"^\s+python-version: (.*)$", self.workflow, re.M), ["'3.15.3'"])
        self.assertIn("os: [ubuntu-latest, windows-latest]", self.workflow)

    def test_pip_exact_before_qt(self):
        self.assertEqual(self.workflow.count(PIP_STEP), 1)
        self.assertLess(self.workflow.index(PIP_STEP), self.workflow.index("python -m pip install PySide6-Essentials==6.12.1"))

    def test_route_and_rest_of_workflow_preserved(self):
        base = (Path(self.base_path).read_bytes().decode("utf-8") if self.base_path else
                subprocess.check_output(["git", "show", BASE + ":" + WORKFLOW], cwd=ROOT).decode("utf-8"))
        self.assertIn("wf-infra-01/f02-node24, " + BRANCH + "]", self.workflow)
        self.assertEqual(self.workflow.count(ROUTE), 1)
        self.assertEqual(self.workflow.count(STEP), 1)
        self.assertIn("env.INFRA_F02 != 'true' && env.INFRA_F03 != 'true'", self.workflow)
        self.assertIn("env.INFRA_F02 == 'true' || env.INFRA_F03 == 'true'", self.workflow)
        restored = self.workflow.replace("python-version: '3.15.3'", "python-version: '3.12'")
        restored = restored.replace(PIP_STEP, "").replace(", " + BRANCH + "]", "]")
        restored = restored.replace(ROUTE, "").replace(STEP, "")
        restored = restored.replace(" && env.INFRA_F03 != 'true'", "").replace(" || env.INFRA_F03 == 'true'", "")
        self.assertEqual(restored, base)

    def test_runtime_record_rejects_each_incompatible_version(self):
        from runtime import emit_report
        good = {"python": "3.15.3", "pip": "26.3.1", "pyside6_essentials": "6.12.1",
                "shiboken6": "6.12.1", "qt": "6.12.1", "sqlite": "3.51.0",
                "architecture_bits": 64, "architecture": "x86_64", "qt_platform": "offscreen"}
        with redirect_stdout(io.StringIO()) as output:
            emit_report(good)
        self.assertEqual(json.loads(output.getvalue().removeprefix("AIN F03 runtime: ")), good)
        for key, value in (("python", "3.15.2"), ("pip", "26.3"), ("qt", "6.12.0"),
                           ("pyside6_essentials", "6.12.0"), ("shiboken6", "6.12.0"),
                           ("sqlite", ""), ("architecture_bits", 32), ("architecture", "arm64"), ("qt_platform", "windows")):
            with self.subTest(key=key), redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
                emit_report(dict(good, **{key: value}))


if __name__ == "__main__":
    unittest.main()
