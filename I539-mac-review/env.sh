# source me: environment of this review's Mac runs (copies of #538's star and history; nothing writes into I538-rpi5 or I539-rpi5)
RV=$HOME/Source/negative-mass-raw/I539-mac-review
export R520=$RV R517=$RV R527=$RV R538=$RV R539=$RV NR=$HOME/Source/negative-mass-rv539/phase2/nonradial PY=$HOME/Source/negative-mass/.venv/bin/python
export BRANCH520_HISTORY=$RV/runs/hist538.json CP_SNAP=$RV/stars520/snap OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset RAW
