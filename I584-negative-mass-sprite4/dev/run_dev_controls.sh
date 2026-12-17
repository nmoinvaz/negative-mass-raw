#!/bin/sh
# development runs of the 8 mutations: every check, members 1 and even (the failing set declared in the README comes from these)
cd ~/w584
D=~/out584/raw/I584-negative-mass-sprite4/dev
for m in taylor-coef lead-coef sigma-coef pade-scale expect-flip samp-sig joint-min sign-lead; do
  nice -n 10 ~/venv/bin/python notes/warp/null_pair584.py --mutate=$m --members=1,even --procs=4 > $D/dev_$m.log 2>&1
  echo "$?" > $D/dev_$m.rc
done
echo done > $D/dev_done
