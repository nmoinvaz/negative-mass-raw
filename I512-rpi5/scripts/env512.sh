# source me: the environment of every I512 dev run (the queue launcher sets the same)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export R512=$HERE NR=$HOME/Source/negative-mass-i512/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export CP_SNAP=$HERE/stars512/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
