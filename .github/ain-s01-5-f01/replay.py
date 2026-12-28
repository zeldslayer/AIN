"""Replay a sealed commit in a disposable worktree, preserving raw Git bytes."""
from contextlib import contextmanager
import os
from pathlib import Path
import subprocess
import tempfile

def git_environment():
    env = dict(os.environ)
    count = int(env.get('GIT_CONFIG_COUNT', '0'))
    env[f'GIT_CONFIG_KEY_{count}'] = 'core.autocrlf'
    env[f'GIT_CONFIG_VALUE_{count}'] = 'false'
    env['GIT_CONFIG_COUNT'] = str(count + 1)
    return env

@contextmanager
def exact_checkout(root, sha):
    env = git_environment()
    with tempfile.TemporaryDirectory(prefix='ain-f01-', dir=root.parent) as directory:
        view = Path(directory) / 'view'
        subprocess.run(['git', 'worktree', 'add', '--detach', str(view), sha],
                       cwd=root, env=env, check=True)
        try:
            yield view, env
        finally:
            subprocess.run(['git', 'worktree', 'remove', '--force', str(view)],
                           cwd=root, env=env, check=True)
