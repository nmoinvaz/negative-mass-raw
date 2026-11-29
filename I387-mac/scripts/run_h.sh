#!/bin/zsh
# usage: run_h.sh ROOT I284ROOT H [MUT]
# One h of the restart chain (#387): REPC/REPD, and for each arm (grid, resolve) the members at t_dep = 26, 30, 34, 38 (gating), 22, 24, 28, 32, 36 (supplementary) and the
# link member (t_dep of #267's 1e-12 at this h). Two lanes (one per arm), nice 10, one numba thread each. ROOT/runs/h<H>/{repc,grid/t<T>,resolve/t<T>}, logs in ROOT/logs/h<H>.
# I284ROOT: the raw folder of #284 (read only) or its dev folder (h = 0.02).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=${CHAIN_PY:-~/Source/negative-mass-i387/notes/wormhole_evolution/settled_mass_restart_chain.py}
ROOT=$1; I284R=$2; H=$3; MU=${4:-}
MA=(); [[ -n "$MU" ]] && MA=(--mutate=$MU)
R=$ROOT/runs/h$H; LG=$ROOT/logs/h$H; mkdir -p $R $LG
run() { local log=$1; shift; echo "$(date +%H:%M:%S) $*" >> $LG/cmds.log; nice -n 10 $PY $S "$@" "${MA[@]}" > $LG/$log.log 2>&1; echo "$(date +%H:%M:%S) exit $? $log" >> $LG/cmds.log; }
lane() {
  local arm=$1
  [[ $arm == grid ]] && run repc repc --h=$H --out=$R/repc --i284=$I284R
  for T in 26 30 34 38 22 24 28 32 36; do
    run ${arm}_t$T member --h=$H --arm=$arm --t=$T --out=$R/$arm/t$T --i284=$I284R
  done
  run ${arm}_tlink member --h=$H --arm=$arm --target_ref --out=$R/$arm/tlink --i284=$I284R
}
lane grid & lane resolve & wait
echo "$(date +%H:%M:%S) done" >> $LG/cmds.log
