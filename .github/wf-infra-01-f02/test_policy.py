"""Regressions at the active workflow and runner-log boundaries."""
import os
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
BASE = "74c401ca792ea9d52ce89d81db596ab2faef3f1b"
WORKFLOW = ".github/workflows/ain-ci.yml"
OLD = (
    "actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4",
    "actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5",
)
NEW = (
    "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1",
    "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0",
)
BRANCH = "wf-infra-01/f02-node24"
ROUTE = "      INFRA_F02: ${{ github.event_name == 'push' && github.repository == 'zeldslayer/AIN' && github.ref_name == 'wf-infra-01/f02-node24' }}\n"
STEP = ("      - name: PQA-01 WF-INFRA-01-F02\n"
        "        if: env.INFRA_F02 == 'true'\n"
        "        run: python -B .github/wf-infra-01-f02/gate.py\n")


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.workflow = ((ROOT / WORKFLOW).read_bytes() if os.getenv("AIN_F02_BASE_WORKFLOW") else
                         subprocess.check_output(["git", "show", "HEAD:" + WORKFLOW], cwd=ROOT)).decode("utf-8")

    def test_active_actions_are_pinned_to_verified_node24_releases(self):
        self.assertEqual(re.findall(r"^\s*- uses: (.*)$", self.workflow, re.M), list(NEW))

    def test_isolated_push_route_and_gate(self):
        self.assertIn("ain-s02/s02-2-v2-plan-rat, " + BRANCH + "]", self.workflow)
        self.assertEqual(self.workflow.count(ROUTE), 1)
        self.assertEqual(self.workflow.count(STEP), 1)
        self.assertIn("env.S02_V2_PLAN_RAT != 'true' && env.INFRA_F02 != 'true'", self.workflow)
        self.assertIn("env.S02_V2_PLAN_RAT == 'true' || env.INFRA_F02 == 'true')", self.workflow)

    def test_all_other_workflow_content_is_preserved(self):
        base_path = os.getenv("AIN_F02_BASE_WORKFLOW")
        base = (Path(base_path).read_bytes() if base_path else
                subprocess.check_output(["git", "show", BASE + ":" + WORKFLOW], cwd=ROOT)).decode("utf-8")
        restored = self.workflow
        for old, new in zip(OLD, NEW):
            restored = restored.replace(new, old)
        restored = restored.replace(", " + BRANCH + "]", "]")
        restored = restored.replace(ROUTE, "").replace(STEP, "")
        restored = restored.replace(" && env.INFRA_F02 != 'true'", "")
        restored = restored.replace(" || env.INFRA_F02 == 'true'", "")
        self.assertEqual(restored, base)  # no changes to historic routes, permissions or jobs

    def test_deprecation_detector_distinguishes_target_actions_and_other_warnings(self):
        from warning_check import deprecated_actions
        warning = ("##[warning]Node.js 20 is deprecated. The following actions target Node.js 20 "
                   "but are being forced to run on Node.js 24: " + OLD[0].split(" #")[0] +
                   ", " + OLD[1].split(" #")[0] + ".")
        self.assertEqual(deprecated_actions(warning), {"actions/checkout", "actions/setup-python"})
        self.assertEqual(deprecated_actions("##[warning]Node.js 20 is deprecated: other/action@v1"), set())
        self.assertEqual(deprecated_actions("INFO Node.js 20 is deprecated: actions/checkout@v4"), set())


if __name__ == "__main__":
    unittest.main()
