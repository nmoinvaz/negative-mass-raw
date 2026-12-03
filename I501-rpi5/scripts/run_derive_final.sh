#!/bin/bash
SP=$1
cd /home/nathan/Source/negative-mass-i501/phase2/nonradial
PY=~/Source/negative-mass-venv314/bin/python
nice -n 10 $PY -u indep_polar501_derive.py $SP/derfinal/eqs.pkl > $SP/derfinal/derive.log 2>&1; echo "none exit $?" >> $SP/derfinal/summary.log
nice -n 10 $PY -u indep_polar501_derive.py $SP/derfinal/eqs_bgq.pkl --mutate=bgq > $SP/derfinal/derive_bgq.log 2>&1; echo "bgq exit $?" >> $SP/derfinal/summary.log
