"""Run historical checkpoints as sibling clones, not nested replays."""
from contextlib import contextmanager
from pathlib import Path
import subprocess
import tempfile


@contextmanager
def checkpoint(repo, sha, main, env):
    # Direct child of the current checkout's parent, as in the successful
    # S02.0 audit. No extra /rat-.../v path segment for the audit's replay.
    with tempfile.TemporaryDirectory(prefix="r-", dir=repo.parent) as tmp:
        view = Path(tmp)
        def run(args, cwd=repo):
            subprocess.run(args, cwd=cwd, env=env, check=True)
        run(["git", "clone", "--shared", "--no-checkout", str(repo), str(view)])
        run(["git", "config", "core.longpaths", "true"], view)
        run(["git", "config", "core.autocrlf", "false"], view)
        run(["git", "update-ref", "refs/remotes/origin/main", main], view)
        run(["git", "checkout", "--detach", sha], view)
        yield view


def replay_audit(repo, audit, main, env, command):
    with checkpoint(repo, audit, main, env) as view:
        subprocess.run(command, cwd=view, env=env, check=True)
