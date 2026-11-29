#!/bin/sh
# runs of record: base, then each mutation; logs and return codes in this folder
cd "$HOME/Source/negative-mass-i415/notes/wormhole_largeD" || exit 2
R="$HOME/Source/negative-mass-raw/I415-mac"
PY="$HOME/Source/negative-mass/.venv/bin/python"
nice -n 10 "$PY" omega7_weight7_trace.py > "$R/run_02.log" 2>&1; echo $? > "$R/run_02.rc"
for m in der_C G_coef end_P12_0 beta_lt4 beta_lt2th2 row_scale lam cE holo_L4 target_const closed377 N1_coef der_Q23; do
  nice -n 10 "$PY" omega7_weight7_trace.py --mutate=$m > "$R/ctl_02_$m.log" 2>&1; echo $? > "$R/ctl_02_$m.rc"
done
echo done > "$R/ctl_02.done"
