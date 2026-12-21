#!/bin/bash
# Controls of I110-rpi5, run from anywhere after the queue's repro_* and mut_* jobs are done. Exit 0 only if
# the reproduction passes, every mutation makes it fail, and the planted table checks (with their mutations) behave.
HERE=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass-venv314/bin/python
cd $HOME/Source/negative-mass-i110/phase2/ill_posed || exit 2
rc=0
echo "== planted tables, then --selftest (the reader's own mutations must fail)"
$PY kappa_eff_l.py --planted || rc=1
$PY kappa_eff_l.py --selftest > /dev/null || { echo "selftest FAIL"; rc=1; }
echo "== reproduction of l = 2, 4, 5, 6 (must PASS)"
$PY kappa_eff_l.py --reproduce "$HERE/repro" || rc=1
for m in qsign nog qext wrongnull vz; do
  echo "== mutation $m at l = 4, gamma rows 0, 15, 30 (reproduction must FAIL)"
  if $PY kappa_eff_l.py --reproduce "$HERE/mut/$m" --ls=4 --mutated; then echo "mutation $m: SILENT"; rc=1; else echo "mutation $m: fires"; fi
done
echo "vz exit code of the run itself: $(cat "$HERE/done/mut_vz.rc") (3 = V_Z identity check fired)"; tail -2 "$HERE/mut/vz/kappa_eff_l4_output.txt"
exit $rc
