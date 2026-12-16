# source me: the environment of every I568 run (the queue launcher sets the same).  The R5xx names are the ones #551 .. #565 read; all are this folder.
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export R568=$HERE R565=$HERE R559=$HERE NR=$HOME/Source/negative-mass-i568/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export R527=$HERE R520=$HERE R517=$HERE R518=$HERE R552=$HERE R512=$HERE R505=$HERE I556_RAW=$HERE R558=$HERE
export CP_SNAP=$HERE/stars559/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
