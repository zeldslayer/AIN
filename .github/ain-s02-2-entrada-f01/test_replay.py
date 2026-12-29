import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from independent_replay import checkpoint


class IndependentReplayTests(unittest.TestCase):
    def test_checkpoint_does_not_extend_alternate_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            env = dict(os.environ, GIT_AUTHOR_NAME="test", GIT_AUTHOR_EMAIL="test@example.invalid",
                       GIT_COMMITTER_NAME="test", GIT_COMMITTER_EMAIL="test@example.invalid")
            def git(cwd, *args):
                return subprocess.check_output(["git", *args], cwd=cwd, env=env).decode().strip()
            git(root, "init", "-q")
            git(root, "commit", "--allow-empty", "-m", "historical")
            sha = git(root, "rev-parse", "HEAD")
            git(root, "tag", "v1.103.4", sha)
            git(root, "checkout", "--detach", sha)
            with checkpoint(root, sha, sha, env) as view:
                self.assertFalse((view / ".git/objects/info/alternates").exists(),
                                 "checkpoint extends alternate chain")
                self.assertEqual(git(view, "rev-parse", "HEAD"), sha)
                self.assertEqual(git(view, "rev-parse", "refs/remotes/origin/main"), sha)
                parent = view
                for i in range(6):
                    nested = Path(tmp) / ("r" + str(i))
                    git(root, "clone", "--shared", "--no-checkout", str(parent), str(nested))
                    parent = nested
                self.assertEqual(git(parent, "rev-parse", "v1.103.4"), sha)
                git(parent, "cat-file", "-e", sha + "^{commit}")


if __name__ == "__main__":
    unittest.main()
