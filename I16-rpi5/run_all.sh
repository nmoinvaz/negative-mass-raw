#!/bin/bash
# runs every #16 script and mutation from the checkout, logs and exit codes into this folder
PY=$HOME/Source/negative-mass-venv314/bin/python
SRC=$HOME/Source/negative-mass-i16/phase4/radiation
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$SRC" || exit 1
export OMP_NUM_THREADS=1
# ONLY=<script.py> reruns just that script (its lines in exit_codes.txt are replaced), after a change to it
if [ -n "$ONLY" ]; then grep -v "^$ONLY " "$OUT/exit_codes.txt" | grep -v '^done$' > "$OUT/exit_codes.new"; mv "$OUT/exit_codes.new" "$OUT/exit_codes.txt"; else : > "$OUT/exit_codes.txt"; fi
run() { # script mutation
  local s=$1 m=$2 log opts
  if [ -n "$ONLY" ] && [ "$s" != "$ONLY" ]; then return; fi
  if [ -z "$m" ]; then log="$OUT/${s%.py}.log"; nice -n 10 $PY -I "$s" > "$log" 2>&1
  else log="$OUT/${s%.py}_mutate-$m.log"; nice -n 10 $PY -I "$s" --mutate=$m > "$log" 2>&1; fi
  echo "$s ${m:-base} exit $?" >> "$OUT/exit_codes.txt"
}
# mass_sum16_planted.py imports only sympy and mpmath; mass_sum16_map.py imports the #15 library and phase3/collinear.py
run mass_sum16_planted.py ""
for m in identity_map opposite_map drop_strut strut_sign wrong_gamma komar_half; do run mass_sum16_planted.py $m; done
PY_MAP=$PY
run_map() { # mutation
  local m=$1 log
  if [ -n "$ONLY" ] && [ "$ONLY" != "mass_sum16_map.py" ]; then return; fi
  if [ -z "$m" ]; then log="$OUT/mass_sum16_map.log"; nice -n 10 $PY_MAP mass_sum16_map.py > "$log" 2>&1
  else log="$OUT/mass_sum16_map_mutate-$m.log"; nice -n 10 $PY_MAP mass_sum16_map.py --mutate=$m > "$log" 2>&1; fi
  echo "mass_sum16_map.py ${m:-base} exit $?" >> "$OUT/exit_codes.txt"
}
run_map ""
for m in identity_map opposite_map swap_psi half_map positive_only wrong_m lam_sign ivanov_sign; do run_map $m; done
echo done >> "$OUT/exit_codes.txt"
