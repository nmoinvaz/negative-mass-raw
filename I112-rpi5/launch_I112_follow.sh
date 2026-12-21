#!/bin/bash
# run of record for #112: continue the family from the pilot's last star (alpha_c 4.535, w 1.1135) until
# alpha_c = 12, 2I(r_s) < 30, Thin or a failed solve; from the committed phantom_quasi.py (7302b12), one process
RAW=$HOME/Source/negative-mass-raw/I112-rpi5
cd $HOME/Source/negative-mass-i112/phase2/radial || exit 1
export OMP_NUM_THREADS=1
nice -n 10 $HOME/Source/negative-mass-venv314/bin/python phantom_quasi.py follow --resume $RAW/run/pilot_ckpt.npz --out $RAW/run/follow.jsonl --ckpt $RAW/run/follow_ckpt.npz --h0 0.01 --hmax 0.01 --max-seconds 80000 > $RAW/run/follow.log 2>&1
echo $? > $RAW/run/follow.rc
