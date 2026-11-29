#!/bin/zsh
# usage: run_muts.sh DEV I284DEV   (DEV = the development folder with runs/h0.02 and baseline_fail.json)
# Run-level mutations: the whole h = 0.02 set rerun under --mutate (DEV/mut/<name>), then analyzed with --mutate against the baseline's failing set.
# Analysis-level mutations: the stored baseline runs analyzed under --mutate. Output DEV/mut/<name>/analyze.log, DEV/mut/summary.log.
# No edit of settled_mass_restart_chain.py while this runs (each run re-reads it).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=${CHAIN_PY:-~/Source/negative-mass-i387/notes/wormhole_evolution/settled_mass_restart_chain.py}
HERE=${0:A:h}
DEV=$1; I284D=$2
mkdir -p $DEV/mut
for M in xp0_drop xm0_drop corner_off q_scale no_offset short_limit; do
  $HERE/run_h.sh $DEV/mut/$M $I284D 0.02 $M
  nice -n 10 $PY $S analyze --raw=$DEV/mut/$M --hs=0.02,0.02 --i284=$I284D --mutate=$M --baseline=$DEV/baseline_fail.json > $DEV/mut/$M/analyze.log 2>&1
  echo "$M: $(grep '^mutation' $DEV/mut/$M/analyze.log)" >> $DEV/mut/summary.log
done
for M in slope_off hdiff_scale flux_sign fate_swap rth_off plant_off dp_full no_zoom; do
  mkdir -p $DEV/mut/$M
  nice -n 10 $PY $S analyze --raw=$DEV --hs=0.02,0.02 --i284=$I284D --mutate=$M --baseline=$DEV/baseline_fail.json > $DEV/mut/$M/analyze.log 2>&1
  echo "$M: $(grep '^mutation' $DEV/mut/$M/analyze.log)" >> $DEV/mut/summary.log
done
echo done >> $DEV/mut/summary.log
