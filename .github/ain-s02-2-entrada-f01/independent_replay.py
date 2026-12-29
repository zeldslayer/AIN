"""Independent historical checkout: reset alternate-object depth."""
from contextlib import contextmanager
from pathlib import Path
import subprocess
import tempfile

@contextmanager
def checkpoint(repo, sha, main, env):
    with tempfile.TemporaryDirectory(prefix="r-", dir=repo.parent) as tmp:
        view = Path(tmp)
        def run(args, cwd=repo):
            subprocess.run(args, cwd=cwd, env=env, check=True)
        run(["git", "clone", "--no-local", "--no-checkout", str(repo), str(view)])
        run(["git", "config", "core.longpaths", "true"], view)
        run(["git", "config", "core.autocrlf", "false"], view)
        run(["git", "update-ref", "refs/remotes/origin/main", main], view)
        run(["git", "checkout", "--detach", sha], view)
        yield view
