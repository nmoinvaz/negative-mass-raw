#!/bin/sh
# development runs of the two controls whose failing set involves the ode check added in amendment A4 (every check, members 1 and even)
cd ~/w584
D=~/out584/raw/I584-negative-mass-sprite4/dev
for m in ode-coef pade-scale; do
  nice -n 10 ~/venv/bin/python notes/warp/null_pair584.py --mutate=$m --members=1,even --procs=4 > $D/dev_$m.A4.log 2>&1
  echo "$?" > $D/dev_$m.A4.rc
done
echo done > $D/dev_A4_done
