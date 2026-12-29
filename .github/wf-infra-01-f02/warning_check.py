"""Detect deprecated Node 20 annotations for the two active actions."""
import re
import sys
from pathlib import Path

TARGETS = {"actions/checkout", "actions/setup-python"}


def deprecated_actions(log):
    found = set()
    for line in log.splitlines():
        if re.match(r"^(?:\ufeff?\d{4}-\S+ )?##\[warning\]Node\.js 20 is deprecated\.", line):
            found.update(TARGETS.intersection(re.findall(r"([\w-]+/[\w-]+)@", line)))
    return found


if __name__ == "__main__":
    actions = deprecated_actions(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("FAIL: Node 20: " + ", ".join(sorted(actions)) if actions else "PASS: no target Node 20 warning")
    sys.exit(bool(actions))
