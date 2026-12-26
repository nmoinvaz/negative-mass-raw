#!/usr/bin/env bash
# Coordinator's review of #345, from notes/warp of a checkout of wip/i345-conical-below (97cfc98).
# R is this folder; P is a Python with mpmath 1.3.0 (the Mac review used ~/Source/negative-mass/.venv).
set -u
R=${R:-$HOME/Source/negative-mass-raw/I345-dh610/mac_review}; P=${P:-python3}
nice -n 10 $P conical_below.py --only=P1 --logdir=$R/p1 > $R/p1.log 2>&1; echo "P1 exit $? (expect 0)"
nice -n 10 $P conical_below.py --mutate=c-sign --only=P1 --methods=L --logdir=$R/mut_c_sign > $R/mut_c_sign.log 2>&1; echo "c-sign exit $? (expect 1)"
nice -n 10 $P conical_below.py --only=real1 --methods=W --s0dir=$R/../s0 --logdir=$R/real1_W > $R/real1_W.log 2>&1; echo "real1 W exit $? (expect 0)"
for k in d_end d_t end gmin kappa_z last reason steps yinf recs; do
  [ "$(jq -c ".$k" $R/../real/real1_W.json)" = "$(jq -c ".$k" $R/real1_W/real1_W.json)" ] && echo "$k equal" || { echo "$k DIFFERS"; exit 1; }
done
