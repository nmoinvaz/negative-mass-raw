#!/bin/bash
# usage: recmut.sh NAME "affected cases"  -> runs/mut_NAME.log in the raw folder
NAME=$1; AFF="$2"
RAW=$HOME/out279/raw/I279-negative-mass-sprite1
D=$HOME/out279/mutcache/$NAME; mkdir -p $D
for nm in G R mode gauge; do
  case " $AFF " in *" $nm "*) ;; *) for h in 0.005 0.0025 0.00125; do cp $RAW/cache/${nm}_$h.npz $D/; done;; esac
done
cd ~/w279 && OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python notes/black_universe/late_growth.py check --cache=$D --hs=0.005,0.0025,0.00125 --mutate=$NAME > $RAW/runs/mut_$NAME.log 2>&1
echo "exit $?" >> $RAW/runs/mut_$NAME.log
