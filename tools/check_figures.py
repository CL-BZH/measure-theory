"""Check that the generated figure data are up to date.

Runs every figure script in tools/ and reports the files of book/figures/
(and guides/*/figures/) whose content the scripts would change.  Exit
status 1 if any file differs.  Run from anywhere:
    python3 tools/check_figures.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"check_figures.py", "make_placeholders.py"}


def snapshot():
    files = list((ROOT / "book" / "figures").glob("*.tex"))
    files += list((ROOT / "guides").glob("*/figures/*.tex"))
    return {p: p.read_bytes() for p in files}


def main():
    before = snapshot()
    for script in sorted((ROOT / "tools").glob("*.py")):
        if script.name in SKIP:
            continue
        r = subprocess.run([sys.executable, str(script)], cwd=ROOT,
                           capture_output=True, text=True)
        if r.returncode:
            print(f"FAILED: {script.name}\n{r.stderr}")
            return 1
    after = snapshot()
    changed = [p for p in after if before.get(p) != after[p]]
    for p in changed:          # a check leaves the files as they were
        if p in before:
            p.write_bytes(before[p])
    if changed:
        for p in changed:
            print("out of date:", p.relative_to(ROOT))
        return 1
    print(f"all {len(after)} figure data files are up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
