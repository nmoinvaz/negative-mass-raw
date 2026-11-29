#!/bin/zsh
# usage: [PIPE="NAME ..."] run_muts.sh DEV I284DEVRUNS   (PIPE: the run-level mutations whose pipeline is rerun; default all; the analyses always run)
# The mutations of the development set (h = 0.02, DEV/set_a is the unmutated set with DEV/set_a/baseline_fail.json): run-level ones rerun the pipeline with --mutate=NAME under DEV/mut/NAME,
# analysis-level ones read DEV/set_a. Each ends with `analyze --mutate=NAME --baseline=...`; DEV/mut/NAME.log gives the newly failing checks, DEV/mut/summary.log one line each.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=~/Source/negative-mass-i388/notes/wormhole_evolution/settled_mass_restart2.py
HERE=${0:A:h}
D=$1; R4=$2
mkdir -p $D/mut
ALL=(q_scale q_10 corner_off corner2_label corner_shift no_offset no_fprime rp0_off tol_loose2 fate_short plant_sign)
PIPE=(${=PIPE:-$ALL})
for M in $ALL; do
  [[ ${PIPE[(Ie)$M]} -gt 0 ]] && $HERE/run_h.sh $D/mut/$M 0.02 $R4 $M
  nice -n 10 $PY $S analyze --raw=$D/mut/$M --i284=$R4 --hs=0.02 --mutate=$M --baseline=$D/set_a/baseline_fail.json > $D/mut/$M.log 2>&1
  echo "$(date +%H:%M:%S) $M: $(grep '^mutation' $D/mut/$M.log)" >> $D/mut/summary.log
done
for M in t_unit tau_unit ref_arm t3_off; do
  nice -n 10 $PY $S analyze --raw=$D/set_a --i284=$R4 --hs=0.02 --mutate=$M --baseline=$D/set_a/baseline_fail.json > $D/mut/$M.log 2>&1
  echo "$(date +%H:%M:%S) $M: $(grep '^mutation' $D/mut/$M.log)" >> $D/mut/summary.log
done
M=hdiff_scale
nice -n 10 $PY $S analyze --raw=$D/set_a --i284=$R4 --hs=0.02,0.02 --mutate=$M --baseline=$D/set_a/baseline_fail.json > $D/mut/$M.log 2>&1
echo "$(date +%H:%M:%S) $M: $(grep '^mutation' $D/mut/$M.log)" >> $D/mut/summary.log
echo "$(date +%H:%M:%S) done" >> $D/mut/summary.log
