#!/bin/zsh
# usage: run_h.sh ROOT H [MUT]
# One h of the restart (#284): the base pair 1e-11 with the corner at t = 18 (c = 0), the two planted shifts (c = -/+ 3e-12), the tunes and readings of both arms,
# REP / REPb, and the planted cases of the data path. Two lanes, nice 10, one numba thread each. ROOT/runs/h<H>/{c0,cp,cm,planted}, logs in ROOT/logs/h<H>.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=~/Source/negative-mass-i284/notes/wormhole_evolution/settled_mass_restart.py
ROOT=$1; H=$2; MU=${3:-}
MA=(); [[ -n "$MU" ]] && MA=(--mutate=$MU)
R=$ROOT/runs/h$H; LG=$ROOT/logs/h$H; mkdir -p $R $LG
run() { local log=$1; shift; echo "$(date +%H:%M:%S) $*" >> $LG/cmds.log; nice -n 10 $PY $S "$@" "${MA[@]}" > $LG/$log.log 2>&1; echo "$(date +%H:%M:%S) exit $? $log" >> $LG/cmds.log; }
lane1() {
  run c0_base base --h=$H --e=11 --t1=18 --c=0 --out=$R/c0
  run c0_tune_grid tune --base=$R/c0 --out=$R/c0/tune_grid --rays=grid
  run c0_tune_resolve tune --base=$R/c0 --out=$R/c0/tune_resolve --rays=resolve
  run c0_read_grid read --base=$R/c0 --tune=$R/c0/tune_grid --out=$R/c0/read_grid --rays=grid --dp=1
  run c0_read_resolve read --base=$R/c0 --tune=$R/c0/tune_resolve --out=$R/c0/read_resolve --rays=resolve --dp=1
  run c0_repro repro --base=$R/c0 --out=$R/c0
}
lane2() {
  run cp_base base --h=$H --e=11 --t1=18 --c=3e-12 --out=$R/cp
  run cp_tune_grid tune --base=$R/cp --out=$R/cp/tune_grid --rays=grid
  run cp_tune_resolve tune --base=$R/cp --out=$R/cp/tune_resolve --rays=resolve
  run cm_base base --h=$H --e=11 --t1=18 --c=-3e-12 --out=$R/cm
  run cm_tune_grid tune --base=$R/cm --out=$R/cm/tune_grid --rays=grid
  run cm_tune_resolve tune --base=$R/cm --out=$R/cm/tune_resolve --rays=resolve
  run planted_exact resolve_exact --h=$H --out=$R/planted
  run planted_move move --h=$H --out=$R/planted
}
lane1 & lane2 & wait
echo "$(date +%H:%M:%S) done" >> $LG/cmds.log
