#!/bin/bash
# the controls of #204: each runs every check on the ctl grid; usage: run_controls.sh TAG NAME,NAME
cd ~/w204
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
R=~/out204/raw/I204-negative-mass-sprite2
tag=$1; names=$2
t0=$(date +%s)
nice -n 10 ~/venv/bin/python notes/warp/conical_offgrid.py --below --nobuild --controls-only --controls=$names --logdir=$R/ctl > $R/ctl_$tag.log 2>&1
echo $? > $R/ctl_$tag.rc
echo "$(( $(date +%s) - t0 )) s" > $R/ctl_$tag.time
