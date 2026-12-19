#!/bin/bash
# Compare every finished rerun with its stored table. Usage: ./compare_all.sh [SUFFIX]   (SUFFIX 5x or 10x, default 5x)
# Output goes to cmp_<table>_<SUFFIX>.log (cmp_scans.py --selftest, its exit code on the last line) and
# mutate_<table>_<SUFFIX>.log (value-scale and flag-flip controls from mutate_cmp.py).
HERE=$(cd "$(dirname "$0")" && pwd); SUF=${1:-5x}
PY=$HOME/Source/negative-mass-venv314/bin/python
cd "$HOME/Source/negative-mass-i56/phase2/radial" || exit 2
while IFS='|' read -r stored name rerun; do
  [ -f "$HERE/done/${name}_${SUF}.rc" ] || { [ "$SUF" != 5x ] && [ -f "$HERE/$rerun" ]; } || { echo "skip $name (not finished)"; continue; }
  [ -f "$HERE/$rerun" ] || { echo "skip $name (no $rerun)"; continue; }
  nice -n 10 $PY cmp_scans.py "$stored" "$HERE/$rerun" --selftest > "$HERE/cmp_${name}_${SUF}.log" 2>&1; rc=$?
  echo "cmp_scans exit $rc" >> "$HERE/cmp_${name}_${SUF}.log"
  nice -n 10 $PY "$HERE/mutate_cmp.py" "$stored" "$HERE/$rerun" "$HERE/mutate_$SUF" > "$HERE/mutate_${name}_${SUF}.log" 2>&1; mrc=$?
  echo "mutate_cmp exit $mrc" >> "$HERE/mutate_${name}_${SUF}.log"
  echo "$name $SUF: cmp exit $rc, mutate exit $mrc: $(grep -E '^(PASS|FAIL)' "$HERE/cmp_${name}_${SUF}.log")"
done <<'LIST'
scan_eps+1.json|scan_eps+1|scan_eps+1_5x.json
scan_eps-1.json|scan_eps-1|scan_eps-1_5x.json
fine_p.txt|fine_p|fine_p_5x.log
fine_m.txt|fine_m|fine_m_5x.log
crossing_p.txt|crossing_p|crossing_p_5x.log
crossing_m.txt|crossing_m|crossing_m_5x.log
strong_p.txt|strong_p|strong_p_5x.log
strong_m.txt|strong_m|strong_m_5x.log
strong_p_turn.txt|strong_p_turn|strong_p_turn_5x.log
LIST
