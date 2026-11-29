#!/bin/zsh
# usage: run_chain.sh ROOT H I388ROOT I284ROOT I387ROOT PRED COMMIT [MUT] [CODEDIR] [TS...]
# The fates and chains of the corner-2 members read by run_depart.sh, under the committed prediction PRED (COMMIT: its commit; "-" with NOGATE=1 only in development), and REPC2 (#387's t_dep = 38 member
# through corner 2). Two lanes, nice 10, one numba thread each. ROOT/runs/h<H>/t<T>/{member.json,series.npz}, ROOT/runs/h<H>/repc2, logs in ROOT/logs/h<H>.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
ROOT=$1; H=$2; R388=$3; R284=$4; R387=$5; PRED=$6; CM=$7; MU=${8:-}; CD=${9:-~/Source/negative-mass-i400/notes/wormhole_evolution}
TS=(${@:10}); (( ${#TS} )) || TS=(38 42 46 50 54 36 40 44 48 52 56)
S=$CD/settled_mass_restart_chain2.py
MA=(); [[ -n "$MU" && "$MU" != "-" ]] && MA=(--mutate=$MU)
GA=(--pred=$PRED --pred_commit=$CM); [[ -n "$NOGATE" ]] && GA=(--no_gate)
R=$ROOT/runs/h$H; LG=$ROOT/logs/h$H; mkdir -p $R $LG
run() { local log=$1; shift; echo "$(date +%H:%M:%S) $*" >> $LG/cmds.log; nice -n 10 $PY $S "$@" "${MA[@]}" > $LG/$log.log 2>&1; local rc=$?; echo "$(date +%H:%M:%S) exit $rc $log" >> $LG/cmds.log; }
lane() { local k; for k in "$@"; do run chain_t$k chain --h=$H --t=$k --out=$R/t$k --i388=$R388 $GA; done }
A=(); B=(); i=0
for k in $TS; do if (( i % 2 == 0 )); then A+=($k); else B+=($k); fi; i=$((i+1)); done
run repc2_t38 repc2 --h=$H --t=38 --out=$R/repc2 --i284=$R284 --i387=$R387 --i388=$R388
lane $A & lane $B & wait
echo "$(date +%H:%M:%S) chains done" >> $LG/cmds.log
