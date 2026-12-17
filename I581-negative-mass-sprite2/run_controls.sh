#!/bin/bash
# one log per control, 3 at a time (the run of record is the 4th process); from the repository root
cd ~/w581
OUT=~/out581/raw/I581-negative-mass-sprite2/ctl
for m in der-ricci id-i1 id-l2 ineq-sq lens-l2 zeros-q lead-a3 symm-eta pole-id samp-n flow-sig flow-phi2; do echo $m; done | \
  xargs -P3 -I{} sh -c "nice -n 10 ~/venv/bin/python notes/warp/review_sigma422.py --mutate={} --nsamp=20000 > $OUT/ctl_{}.log 2>&1; echo \$? > $OUT/ctl_{}.exit"
