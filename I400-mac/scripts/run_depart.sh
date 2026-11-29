#!/bin/zsh
# usage: run_depart.sh ROOT H I388ROOT I284ROOT [MUT] [CODEDIR] [TS...]
# The departure reads (no fate run, no chain) of the corner-2 members (#400) at one h: delta'' for each target t_dep from #388's final-bracket pair and #284's first pair, and the departure state
# (t_dep, r_th, gamma_1, speed). Two lanes (every second target each), nice 10, one numba thread each. ROOT/runs/h<H>/t<T>/{dep.json,pair.npz,rows.json}, logs in ROOT/logs/h<H>.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
ROOT=$1; H=$2; R388=$3; R284=$4; MU=${5:-}; CD=${6:-~/Source/negative-mass-i400/notes/wormhole_evolution}
TS=(${@:7}); (( ${#TS} )) || TS=(38 42 46 50 54 36 40 44 48 52 56)
S=$CD/settled_mass_restart_chain2.py
MA=(); [[ -n "$MU" && "$MU" != "-" ]] && MA=(--mutate=$MU)
R=$ROOT/runs/h$H; LG=$ROOT/logs/h$H; mkdir -p $R $LG
run() { local log=$1; shift; echo "$(date +%H:%M:%S) $*" >> $LG/cmds.log; nice -n 10 $PY $S "$@" "${MA[@]}" > $LG/$log.log 2>&1; local rc=$?; echo "$(date +%H:%M:%S) exit $rc $log" >> $LG/cmds.log; }
lane() { local k; for k in "$@"; do run depart_t$k depart --h=$H --t=$k --out=$R/t$k --i388=$R388 --i284=$R284; done }
A=(); B=(); i=0
for k in $TS; do if (( i % 2 == 0 )); then A+=($k); else B+=($k); fi; i=$((i+1)); done
lane $A & lane $B & wait
echo "$(date +%H:%M:%S) departures done" >> $LG/cmds.log
