#!/bin/bash
# dev (#428): run the base (name "base") or one mutation per name, sequentially; one log per name in dev/ctl/. usage: run_ctl.sh name...
PY=$HOME/Source/negative-mass-venv314/bin/python
S=$HOME/Source/negative-mass-i428/notes/warp/conical_closure_eta0_ind2.py
D=$HOME/Source/negative-mass-raw/I428-rpi5/dev/ctl
cd $HOME/Source/negative-mass-i428
for n in "$@"; do
  L=$D/$n.log
  [ -e "$L" ] && { echo "$L exists, skipped"; continue; }
  if [ "$n" = base ]; then A="--no-controls"; else A="--mutate=$n"; fi
  /usr/bin/time -v -o $D/$n.time nice -n 10 env OMP_NUM_THREADS=1 $PY $S $A > $L 2> $D/$n.err
  echo $? > $D/$n.rc
done
