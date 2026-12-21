#!/bin/bash
# controls of record for #112, then every mutation: one process, from the committed phantom_quasi.py (51188c4)
RAW=$HOME/Source/negative-mass-raw/I112-rpi5
cd $HOME/Source/negative-mass-i112/phase2/radial || exit 1
export OMP_NUM_THREADS=1
PY=$HOME/Source/negative-mass-venv314/bin/python
nice -n 10 $PY phantom_quasi.py controls --raw $RAW/run > $RAW/run/controls_record.log 2>&1
echo $? > $RAW/run/controls_record.rc
nice -n 10 $PY phantom_quasi.py selftest --raw $RAW/run > $RAW/run/selftest_record.log 2>&1
echo $? > $RAW/run/selftest_record.rc
