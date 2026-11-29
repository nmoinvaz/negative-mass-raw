#!/bin/zsh
# usage: run_muts.sh RAWDEV
# The mutations of the development set (h = 0.02): run-level ones rerun the pipeline with --mutate=NAME under RAWDEV/mut/NAME, analysis-level ones read RAWDEV itself.
# Each ends with `analyze --mutate=NAME --baseline=RAWDEV/baseline_fail.json`, whose log RAWDEV/mut/NAME.log gives the newly failing checks.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=~/Source/negative-mass-i284/notes/wormhole_evolution/settled_mass_restart.py
HERE=${0:A:h}
D=$1
mkdir -p $D/mut
for M in q_scale q_10 corner_off no_offset no_fprime rp0_off tol_loose; do
  $HERE/run_h.sh $D/mut/$M 0.02 $M
  nice -n 10 $PY $S analyze --raw=$D/mut/$M --hs=0.02 --mutate=$M --baseline=$D/baseline_fail.json > $D/mut/$M.log 2>&1
  echo "$(date +%H:%M:%S) $M: $(grep '^mutation' $D/mut/$M.log)" >> $D/mut/summary.log
done
for M in t_unit tau_unit speed_off ref_off; do
  nice -n 10 $PY $S analyze --raw=$D --hs=0.02 --mutate=$M --baseline=$D/baseline_fail.json > $D/mut/$M.log 2>&1
  echo "$(date +%H:%M:%S) $M: $(grep '^mutation' $D/mut/$M.log)" >> $D/mut/summary.log
done
echo "$(date +%H:%M:%S) done" >> $D/mut/summary.log
