# source me: the environment of every I539 by-hand run (the queue launcher sets the same)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export R520=$HERE R517=$HERE R527=$HERE R539=$HERE NR=$HOME/Source/negative-mass-i539/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export BRANCH520_HISTORY=$HERE/runs/hist527.json
# read-only star snapshots of I527-rpi5 (no star is built here)
export CP_SNAP=$HOME/Source/negative-mass-raw/I527-rpi5/stars520/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
