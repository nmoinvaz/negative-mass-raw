set -e
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=$HOME/Source/negative-mass-venv314/bin/python
nice -n 10 $PY dev01_mode.py -1 0.01
nice -n 10 $PY dev16_cols.py -1 0.01 0.02 1e-4 25 66 1e5 cm1_h02
