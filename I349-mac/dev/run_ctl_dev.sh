#!/bin/bash
# development run of the controls: each mutation on its target check(s) only (the record runs every check under each mutation)
cd ~/Source/negative-mass-i349 || exit 1
RAW=~/Source/negative-mass-raw/I349-mac
PY=~/Source/negative-mass/.venv/bin/python
while read -r m t; do
  nice -n 10 $PY notes/warp/conical_closure_eta0.py --mutate=$m --only=$t > $RAW/dev/ctl_dev/$m.log 2> $RAW/dev/ctl_dev/$m.err
  echo $? > $RAW/dev/ctl_dev/$m.rc
done <<'LIST'
n-ysign hats_n
bes-sum planted_bessel
bes-ode planted_bessel
ser-dr planted_series
ser-trunc planted_series
ser-prec planted_series
norm-scale normalization
coord-u coord_num
sym-sign symmetry
zset-add zero_set
eb-cross obstruction
trunc-over truncation
num-g taylor_num
tay-a2 taylor
tay-even taylor
LIST
echo done > $RAW/dev/ctl_dev/ALLDONE
