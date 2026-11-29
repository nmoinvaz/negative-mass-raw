#!/bin/zsh
# usage: run_h.sh ROOT H I284RUNS [MUT] [CODEDIR]
# One h of the second restart (#388): per arm (grid, resolve) the first restart's pair of I284RUNS evolved to corner 2 (t = 34), the bisection of A_2, the reading, REP2/REP2b/REP2c/REP2d,
# and the two planted modes (+/- 0.3 delta'); then the planted moving throat through two restarts. Two lanes (one per arm), nice 10, one numba thread each.
# ROOT/runs/h<H>/<arm>/{base.npz,base.json,tune,read,repro.json,plantp,plantm}, ROOT/runs/h<H>/planted, logs in ROOT/logs/h<H>.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
ROOT=$1; H=$2; R4=$3; MU=${4:-}; CD=${5:-~/Source/negative-mass-i388/notes/wormhole_evolution}
S=$CD/settled_mass_restart2.py
MA=(); [[ -n "$MU" && "$MU" != "-" ]] && MA=(--mutate=$MU)
R=$ROOT/runs/h$H; LG=$ROOT/logs/h$H; mkdir -p $R $LG
run() { local log=$1; shift; echo "$(date +%H:%M:%S) $*" >> $LG/cmds.log; nice -n 10 $PY $S "$@" "${MA[@]}" > $LG/$log.log 2>&1; local rc=$?; echo "$(date +%H:%M:%S) exit $rc $log" >> $LG/cmds.log; }
lane() {
  local arm=$1; local D=$R/$arm
  run ${arm}_base base2 --h=$H --arm=$arm --i284=$R4 --out=$D
  run ${arm}_repro repro2 --base=$D --out=$D --i284=$R4
  run ${arm}_tune tune2 --base=$D --out=$D/tune --rays=$arm
  run ${arm}_read read2 --base=$D --tune=$D/tune --out=$D/read --rays=$arm
  run ${arm}_plantp tune2 --base=$D --out=$D/plantp --rays=$arm --plant=0.3
  run ${arm}_plantm tune2 --base=$D --out=$D/plantm --rays=$arm --plant=-0.3
}
lane grid & lane resolve & wait
run planted_move2 move2 --h=$H --out=$R/planted
echo "$(date +%H:%M:%S) done" >> $LG/cmds.log
