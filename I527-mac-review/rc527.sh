#!/bin/bash
# The coordinator's recheck of #527 (criteria in README.md). Usage: bash rc527.sh <review worktree> <scratch copy of I527-rpi5>
WT=${1:?worktree}; R527=${2:?scratch}; HERE=$(cd "$(dirname "$0")" && pwd); PY=${PY:-$HOME/Source/negative-mass/.venv/bin/python}
export OMP_NUM_THREADS=2 R527 R520=$R527 R517=$R527 CP_SNAP=$R527/stars520/snap NR=$WT/phase2/nonradial
cd "$NR" || exit 2
nice -n 10 $PY -u compact_polar_cross527.py polish --moment=$R527/runs/moment527.json --box=locR:BA --limit=7200 --out=$HERE/polish_mac.json > $HERE/polish_mac.log 2>&1
echo "exit $?" >> $HERE/polish_mac.log
$PY - "$R527/runs/polish527.json" "$HERE/polish_mac.json" <<'PYEOF'
import json, sys
def root(f):
    d = json.load(open(f)); st = d.get("stars", [d])[0]; return complex(*st["s"])
pi, mac = root(sys.argv[1]), root(sys.argv[2])
for tag, ref in (("RC1", pi), ("RC2 (stored + 1e-8)", pi + 1e-8)):
    good = abs(mac - ref) <= 1e-9 and mac.real > 0
    print(f"{tag}: Mac {mac.real:+.12e} {mac.imag:+.12f}i  ref {ref.real:+.12e} {ref.imag:+.12f}i  |diff| {abs(mac - ref):.1e}  Re s > 0: {mac.real > 0}: {'PASS' if good else 'FAIL'}")
PYEOF
