#!/bin/zsh
# usage: verify_muts.sh DEV I284DEV : each mutation's stored dev analysis re-read with the declared sets in MUTATIONS (prints MATCH / DIFFERENT) -> DEV/mut/verify.log
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
S=${CHAIN_PY:-~/Source/negative-mass-i387/notes/wormhole_evolution/settled_mass_restart_chain.py}
DEV=$1; I284D=$2
: > $DEV/mut/verify.log
for M in xp0_drop xm0_drop corner_off q_scale no_offset short_limit; do
  nice -n 10 $PY $S analyze --raw=$DEV/mut/$M --hs=0.02,0.02 --i284=$I284D --mutate=$M --baseline=$DEV/baseline_fail.json 2>&1 | grep '^mutation' >> $DEV/mut/verify.log
done
for M in slope_off hdiff_scale flux_sign fate_swap rth_off plant_off dp_full no_zoom; do
  nice -n 10 $PY $S analyze --raw=$DEV --hs=0.02,0.02 --i284=$I284D --mutate=$M --baseline=$DEV/baseline_fail.json 2>&1 | grep '^mutation' >> $DEV/mut/verify.log
done
echo done >> $DEV/mut/verify.log
