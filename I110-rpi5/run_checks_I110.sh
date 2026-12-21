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
echo "== csv read-back: the writer must pass, the old unquoted writer (rawcsv) must fail"
T=$(mktemp -d)
$PY kappa_eff_l.py --table "$HERE/repro" --ls=2,4 --out=$T/t.csv | tail -1 || rc=1
if $PY kappa_eff_l.py --table "$HERE/repro" --ls=2,4 --out=$T/m.csv --mutate=rawcsv > /dev/null; then echo "mutation rawcsv: SILENT"; rc=1; else echo "mutation rawcsv: fires"; fi
echo "== low-gamma model: planted selftest (must PASS; its two mutations fail inside)"
$PY kappa_eff_lowgamma_model.py selftest || rc=1
echo "== low-gamma compare against the measured rows (must PASS), then with each mutation (must FAIL)"
$PY kappa_eff_lowgamma_model.py compare --low="$HERE/lowgamma" || rc=1
for m in signq0 dropq0; do
  if $PY kappa_eff_lowgamma_model.py compare --low="$HERE/lowgamma" --mutate=$m > /dev/null; then echo "mutation $m: SILENT"; rc=1; else echo "mutation $m: fires"; fi
done
echo "== rtol spread: planted selftest (must PASS; its shift mutation fails inside), then the real table (must PASS), then --mutate=shift (largest change must grow by more than half the 1e-3 shift)"
$PY kappa_eff_rtol_spread.py --selftest || rc=1
$PY kappa_eff_rtol_spread.py --hi="$HERE/rtol12" --lo="$HERE/repro,$HERE/runs" | tail -3 || rc=1
# the spread script is a report with no threshold, so the mutation is seen in the printed value, not in the exit code
big() { sed -n 's/^largest |relative change|[^:]*: *\([0-9.e+-]*\).*/\1/p'; }
v0=$($PY kappa_eff_rtol_spread.py --hi="$HERE/rtol12" --lo="$HERE/repro,$HERE/runs" | big)
v1=$($PY kappa_eff_rtol_spread.py --hi="$HERE/rtol12" --lo="$HERE/repro,$HERE/runs" --mutate=shift | big)
if python3 -c "import sys; sys.exit(0 if float('$v1') - float('$v0') > 5e-4 else 1)"; then echo "mutation shift: fires (largest change $v0 -> $v1)"; else echo "mutation shift: SILENT ($v0 -> $v1)"; rc=1; fi
echo "vz exit code of the run itself: $(cat "$HERE/done/mut_vz.rc") (3 = V_Z identity check fired)"; tail -2 "$HERE/mut/vz/kappa_eff_l4_output.txt"
exit $rc
