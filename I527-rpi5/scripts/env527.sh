# source me: the environment of every I527 by-hand run (the queue launcher sets the same)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export R520=$HERE R517=$HERE R527=$HERE NR=$HOME/Source/negative-mass-i527/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export CP_SNAP=$HERE/stars520/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
