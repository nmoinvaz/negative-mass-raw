#!/bin/bash
# runs every #15 script and mutation from the checkout, logs and exit codes into this folder
PY=$HOME/Source/negative-mass-venv314/bin/python
SRC=$HOME/Source/negative-mass-i15/phase4/radiation
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$SRC" || exit 1
export OMP_NUM_THREADS=1
# ONLY=<script.py> reruns just that script (its lines in exit_codes.txt are replaced), after a change to it
if [ -n "$ONLY" ]; then grep -v "^$ONLY " "$OUT/exit_codes.txt" | grep -v '^done$' > "$OUT/exit_codes.new"; mv "$OUT/exit_codes.new" "$OUT/exit_codes.txt"; else : > "$OUT/exit_codes.txt"; fi
run() { # script mutation
  local s=$1 m=$2 log
  if [ -n "$ONLY" ] && [ "$s" != "$ONLY" ]; then return; fi
  if [ -z "$m" ]; then log="$OUT/${s%.py}.log"; nice -n 10 $PY "$s" > "$log" 2>&1; else log="$OUT/${s%.py}_mutate-$m.log"; nice -n 10 $PY "$s" --mutate=$m > "$log" 2>&1; fi
  echo "$s ${m:-base} exit $?" >> "$OUT/exit_codes.txt"
}
for s in news_factor15_vacuum.py news_factor15_extract.py news_factor15_direct.py news_factor15_linear.py news_factor15_source.py; do
  run $s ""
done
for m in lam_linear_sign drop_f drop_quad mu_const swap_a k2; do run news_factor15_vacuum.py $m; done
for m in sign factor2 wrong_e; do run news_factor15_extract.py $m; done
for m in lam_linear_sign swap_a wrong_e drop_mu; do run news_factor15_direct.py $m; done
for m in string_sign drop_strut m_swap mirror_off wedge_point mass_half asym_branch printed_exp repo_mirror; do run news_factor15_linear.py $m; done
for m in swap_masses drop_strut_energy wrong_dipole plus_a2; do run news_factor15_source.py $m; done
echo done >> "$OUT/exit_codes.txt"
