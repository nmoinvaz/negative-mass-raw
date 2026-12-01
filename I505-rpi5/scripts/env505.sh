# source me: the environment of every I505 dev run (the queue launcher sets the same)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export R505=$HERE NR=$HOME/Source/negative-mass-i505/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export CP_SNAP=$HERE/stars505/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
