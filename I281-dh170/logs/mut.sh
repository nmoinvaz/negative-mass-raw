#!/bin/bash
# usage: mut.sh name...   (one stream)
SP=/tmp/claude-1000/-home-nathan-Source-negative-mass/e3c88867-2165-4e6c-b46c-ebf75c2974b8/scratchpad
cd ~/Source/negative-mass-i281/notes/wormhole_evolution
for m in "$@"; do
  OMP_NUM_THREADS=1 nice -n 19 ~/Source/negative-mass-venv314/bin/python -u asym_throat.py mutate --mutate=$m --i230=$HOME/Source/negative-mass-raw/I230-dh610 --cache=$SP/cache > $SP/mut_$m.log 2>&1
  echo "$m exit $?" >> $SP/mut_done.txt
done
