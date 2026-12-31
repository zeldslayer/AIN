"""Regression at the GitHub Actions job configuration boundary."""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
BASE = "e79486274741dea851deaaeedf3c5f05bb4daf1a"
WORKFLOW = ".github/workflows/ain-ci.yml"
BRANCH = "wf-infra-01/f04-windows-timeout"
TIMEOUT = "${{ matrix.os == 'windows-latest' && 45 || 25 }}"
ROUTE = (
    "      INFRA_F04: ${{ github.event_name == 'push' && github.repository == "
    "'zeldslayer/AIN' && github.ref_name == 'wf-infra-01/f04-windows-timeout' }}\n"
)
STEP = (
    "      - name: PQA-01 WF-INFRA-01-F04\n"
    "        if: env.INFRA_F04 == 'true'\n"
    "        run: python -B .github/wf-infra-01-f04/gate.py\n"
)


class PolicyTests(unittest.TestCase):
    def test_windows_timeout_and_original_routes(self):
        workflow = (ROOT / WORKFLOW).read_text(encoding="utf-8")
        base = subprocess.check_output(
            ["git", "show", BASE + ":" + WORKFLOW], cwd=ROOT
        ).decode("utf-8")
        self.assertEqual(
            re.findall(r"^    timeout-minutes: (.*)$", workflow, re.M),
            [TIMEOUT],
            "Windows must have 45 minutes rather than the 25-minute cancellation boundary",
        )
        self.assertIn("os: [ubuntu-latest, windows-latest]", workflow)
        self.assertEqual(workflow.count(", " + BRANCH + "]"), 1)
        self.assertEqual(workflow.count(ROUTE), 1)
        self.assertEqual(workflow.count(STEP), 1)
        self.assertEqual(workflow.count(" && env.INFRA_F04 != 'true'"), 1)
        self.assertEqual(workflow.count(" || env.INFRA_F04 == 'true'"), 1)
        # Compare the entire expected derivative, including the placement of
        # the conditions inside the original rejection and Windows-only guards.
        expected = base.replace("    timeout-minutes: 25\n",
                                "    timeout-minutes: " + TIMEOUT + "\n", 1)
        expected = expected.replace("ain-s02/s02-2-v4-5-rat-cierre]\n",
                                    "ain-s02/s02-2-v4-5-rat-cierre, " + BRANCH + "]\n", 1)
        anchor = next(line for line in base.splitlines(True) if line.startswith("      INFRA_F03:"))
        expected = expected.replace(anchor, anchor + ROUTE, 1)
        expected = expected.replace(" && env.INFRA_F03 != 'true'",
                                    " && env.INFRA_F03 != 'true' && env.INFRA_F04 != 'true'", 1)
        expected = expected.replace(" || env.INFRA_F03 == 'true'",
                                    " || env.INFRA_F03 == 'true' || env.INFRA_F04 == 'true'", 1)
        gate_anchor = "      - name: PQA-01 S02.2 V4.5 RAT CIERRE\n"
        expected = expected.replace(gate_anchor, STEP + gate_anchor, 1)
        self.assertEqual(workflow, expected, "Unrelated or misplaced workflow change")



if __name__ == "__main__":
    unittest.main(verbosity=2)
