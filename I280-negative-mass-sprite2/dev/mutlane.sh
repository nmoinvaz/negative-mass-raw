#!/bin/bash
# one lane of development runs: each mutation (none = no mutation) on `all` (derive, plant, analyze with the cached suite; ts_fit_unit recomputes)
cd ~/w280/notes/wormhole_evolution
for m in "$@"; do
  c="--cache=/tmp/h1_suite.pkl"; [ "$m" = "ts_fit_unit" ] && c=""
  mm="--mutate=$m"; [ "$m" = "none" ] && mm=""
  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python h1_amplitude.py all --i213=$HOME/raw280/r/I213-dh610 --i230=$HOME/raw280/r/I230-dh610 $mm $c > ~/out280/dev/mut/dev_$m.log 2>&1
  echo "exit $?" >> ~/out280/dev/mut/dev_$m.log
done
