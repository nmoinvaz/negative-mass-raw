#!/bin/bash
# usage: chain.sh HK   the run of record at h = hk (0, 1, 2 = 0.005, 0.0025, 0.00125): the bisection at B = 0 from the hand bracket, then the pairs at delta = 1e-10 and 1e-11, each by run1.sh.
#   The bisection waits inside its run for $RAW/README_2_DONE (created once README part 2 is pushed); a pair needs the bisection's summary.json.
RAW=${RAW:-$HOME/Source/negative-mass-raw/I352-dh610}
HK=$1
case $HK in 0) H=0.005;; 1) H=0.0025;; 2) H=0.00125;; *) echo "hk 0, 1 or 2" >&2; exit 2;; esac
WAITFOR=$RAW/README_2_DONE $RAW/scripts/run1.sh runs/bisect_B0_hk$HK 7200 @PY@ drift_b6_static.py bisect --hk=$HK --out=@RAW@/runs/bisect
if [ -e "$RAW/runs/bisect/D6_B0_h$H/summary.json" ]; then
  for d in 1e-10 1e-11; do
    $RAW/scripts/run1.sh runs/pair_B0_d${d}_hk$HK 7200 @PY@ g_d6.py drift stall --D=6 --B=0 --hk=$HK --delta=$d --bis=@RAW@/runs/bisect --out=@RAW@/runs/stall_drift
  done
else
  echo "no summary.json for hk=$HK" >&2
fi
