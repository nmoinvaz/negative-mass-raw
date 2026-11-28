#!/bin/zsh
# reruns of the pilot's scratch diagnostics with their output kept (the first runs printed to the terminal only)
RAW=$HOME/Source/negative-mass-raw/I6-mac
PY=$HOME/Source/negative-mass/.venv/bin/python
cd $HOME/Source/negative-mass-i6/phase2/nonradial
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for n in "try_crate_star $RAW/stars/snap" "shotclass" "diag_verify $RAW/stars/snap" "diag_splice $RAW/stars/snap" "diag_ivp $RAW/stars/snap 1.30" "diag_h $RAW/stars/snap" "diag_setA $RAW/stars/snap" "diag_tight $RAW/stars/snap"; do
  set -- ${=n}; s=$1; shift
  nice -n 10 $PY $RAW/pilot/$s.py "$@" > $RAW/pilot/$s.log 2>&1; echo $? > $RAW/pilot/$s.rc
done
