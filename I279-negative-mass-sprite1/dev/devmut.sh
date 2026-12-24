#!/bin/bash
# usage: devmut.sh NAME "affected cases"   (NAME = none for the unmutated baseline)
NAME=$1; AFF="$2"
D=~/out279/dev/mut_$NAME; mkdir -p $D
for nm in G R O1 mode gauge; do
  case " $AFF " in *" $nm "*) ;; *) for h in 0.005 0.0025 0.00125; do [ -f ~/out279/dev/cache_pilot/${nm}_$h.npz ] && cp ~/out279/dev/cache_pilot/${nm}_$h.npz $D/; done;; esac
done
MARG=""; [ "$NAME" != "none" ] && MARG="--mutate=$NAME"
cd ~/w279 && OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python notes/black_universe/late_growth.py check --cache=$D --hs=0.005,0.0025,0.00125 $MARG > ~/out279/dev/mut_$NAME.log 2>&1
echo "exit $?" >> ~/out279/dev/mut_$NAME.log
