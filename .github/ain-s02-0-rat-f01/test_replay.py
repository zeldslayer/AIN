"""Integration tests with real Git, independent of platform path limits."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from replay import replay_audit


class ReplayTests(unittest.TestCase):
    def test_audit_checkout_is_direct_child_of_short_parent(self):
        # The real failure grew by one directory. Require the audit checkout
        # itself to be a direct child of the designated short parent.
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp).resolve()
            repo = parent / "rat-source"
            repo.mkdir()
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=repo, stderr=subprocess.STDOUT, text=True).strip()
            git("init")
            git("config", "user.email", "test@example.invalid")
            git("config", "user.name", "Test")
            (repo / "fixture.py").write_text(
                "from pathlib import Path\nimport os, subprocess\n"
                "assert Path.cwd().parent == Path(os.environ['EXPECTED_PARENT']), 'nested audit checkout'\n"
                "assert subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip() == os.environ['EXPECTED_SHA']\n"
                "assert subprocess.check_output(['git','rev-parse','refs/remotes/origin/main'],text=True).strip() == os.environ['EXPECTED_SHA']\n",
                encoding="utf-8")
            git("add", "fixture.py")
            git("commit", "-m", "fixture")
            sha = git("rev-parse", "HEAD")
            env = dict(os.environ, EXPECTED_PARENT=str(parent), EXPECTED_SHA=sha)
            replay_audit(repo, sha, sha, env, [sys.executable, "-B", "fixture.py"])
            self.assertEqual(list(parent.iterdir()), [repo])
            self.assertEqual(git("rev-parse", "HEAD"), sha)


if __name__ == "__main__":
    unittest.main()
