#!/bin/bash
# writes jobs_AB.txt (controls, then the l = 3 mutations) and jobs_C.txt (the ladder). The order inside a file is the run order.
D=$HOME/Source/negative-mass-raw/I544-rpi5
OWN=$HOME/Source/negative-mass-raw/I533-rpi5/data/real/own130.npz
S=indep_ell3_544.py
LS='4.2e-5+0.0397j;1.4e-6+0.2587j'; S2='9.9e-5+0.01907j'
AB=$D/scripts/jobs_AB.txt; C=$D/scripts/jobs_C.txt
: > $AB; : > $C
for c in "50 451" "50 601" "60 541" "60 721" "70 631" "70 841"; do set -- $c
  echo "a|c1_L$1_N$2|$S|--ell 2 --L $1 --N $2 --starts $S2 --tag c1" >> $AB; done
for c in "50 451" "60 541"; do set -- $c
  echo "a|c2_L$1_N$2|$S|--ell 2 --L $1 --N $2 --starts $S2 --bgfile $OWN --tag c2" >> $AB
  echo "a|c3_L$1_N$2|$S|--ell 2 --L $1 --N $2 --starts $S2 --bgfile $OWN --tail true1 --tag c3" >> $AB; done
for m in qsign ell; do
  echo "a|cm_${m}_L60_N541|$S|--ell 2 --L 60 --N 541 --starts $S2 --mutate $m --tag cm" >> $AB; done
for c in "30 271" "30 361" "40 361" "40 481"; do set -- $c
  echo "a|i_L$1_N$2|$S|--ell 2 --L $1 --N $2 --starts $S2 --tag info" >> $AB; done
for m in qsign ell; do
  echo "b|m3_${m}_L60_N541|$S|--ell 3 --L 60 --N 541 --starts $LS --tail true1 --mutate $m --tag m3" >> $AB; done
for L in 30 40 50 60 70; do for k in 9 12; do N=$((k*L+1))
  for bg in snap own; do for tl in y t; do
    a="--ell 3 --L $L --N $N --starts $LS --tag c"
    [ $bg = own ] && a="$a --bgfile $OWN"
    [ $tl = t ] && a="$a --tail true1"
    echo "c|${bg}_${tl}_L${L}_N${N}|$S|$a" >> $C
  done; done; done; done
wc -l $AB $C
