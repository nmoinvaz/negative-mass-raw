#!/bin/bash
# usage: lane.sh <part> <laneid> mut1 mut2 ...
part=$1; lane=$2; shift 2
cd /Users/nathan/Source/negative-mass-i306/notes/wormhole_evolution
S=/private/tmp/claude-501/-Users-nathan-Source-negative-mass-i306/3e13999c-c739-4b96-a8e9-cf85f8867736/scratchpad
for m in "$@"; do
  NUMBA_NUM_THREADS=1 nice -n 10 ~/Source/negative-mass/.venv/bin/python settled_mass_fourth.py analyze --part=$part --mutate=$m --baseline=$S/logs/$part.base.log > $S/logs/mut_$m.$part.1.log 2>&1
  echo "$m exit $?" >> $S/logs/lane_$lane.$part.done
done
echo ALLDONE >> $S/logs/lane_$lane.$part.done
