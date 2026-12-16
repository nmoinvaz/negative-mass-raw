# source me: the environment of every I567 run (the queue launcher sets the same).  R559 and stars559/ keep #559's names because its code reads them; both are this folder.
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export R567=$HERE R559=$HERE NR=$HOME/Source/negative-mass-i567/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python
export R527=$HERE R520=$HERE R517=$HERE R518=$HERE R552=$HERE R512=$HERE R505=$HERE I556_RAW=$HERE R558=$HERE
export CP_SNAP=$HERE/stars559/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
unset RAW
