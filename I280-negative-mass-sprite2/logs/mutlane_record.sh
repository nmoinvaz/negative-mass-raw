#!/bin/bash
# mutation runs of record: each mutation on `all`, no cache
cd ~/w280/notes/wormhole_evolution
for m in "$@"; do
  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python h1_amplitude.py all --i213=$HOME/raw280/r/I213-dh610 --i230=$HOME/raw280/r/I230-dh610 --mutate=$m > ~/out280/raw/I280-negative-mass-sprite2/logs/mut/rec_$m.log 2>&1
  echo "exit $?" >> ~/out280/raw/I280-negative-mass-sprite2/logs/mut/rec_$m.log
done
