#!/bin/bash
# pilot of #112: at most 60 stars or 30 minutes from the last star of #10, one process
RAW=$HOME/Source/negative-mass-raw/I112-rpi5
cd $HOME/Source/negative-mass-i112/phase2/radial || exit 1
export OMP_NUM_THREADS=1
nice -n 10 $HOME/Source/negative-mass-venv314/bin/python phantom_quasi.py follow --out $RAW/run/pilot.jsonl --ckpt $RAW/run/pilot_ckpt.npz --max-stars 60 --max-seconds 1800 > $RAW/run/pilot.log 2>&1
echo $? > $RAW/run/pilot.rc
