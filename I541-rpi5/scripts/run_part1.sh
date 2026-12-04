#!/bin/bash
# part 1 of #541: builds, B13 and mutations, E checks and mutations, MMS, rhs. Mutation runs are expected to exit 1.
# usage: run_part1.sh   (from anywhere; logs in I541-rpi5/logs, never overwritten)
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
OLD=$RAW/I532-rpi5/data
OUT=$D/data
RJ=$D/scripts/run_job.sh
J() { tag=$1; shift; "$RJ" "$D/logs" "p1_$tag" "$@"; echo "p1_$tag exit $?"; }
J build_R120 indep_bg541.py --mode build --R 120 --p 16 --hp 0.25 --guess "$OLD/minibs_R130.npz" --out "$OUT/bg541_R120.npz"
J build_R150 indep_bg541.py --mode build --R 150 --p 20 --hp 0.2 --guess "$OLD/minibs_R130.npz" --out "$OUT/bg541_R150.npz"
J b13 indep_bg541_check.py --b13 "$OUT/bg541_R120.npz" "$OUT/bg541_R150.npz"
for m in shiftA shiftB shiftu shiftF2 shiftpsi; do
  J b13_$m indep_bg541_check.py --b13 "$OUT/bg541_R120.npz" "$OUT/bg541_R150.npz" --mutate=$m
done
J e_R120 indep_bg541_check.py --e "$OUT/bg541_R120.npz" --e5
J e_R150 indep_bg541_check.py --e "$OUT/bg541_R150.npz"
for m in q thin w rho; do J e_R120_$m indep_bg541_check.py --e "$OUT/bg541_R120.npz" --mutate=$m; done
J e_R120_w5 indep_bg541_check.py --e "$OUT/bg541_R120.npz" --e5 --mutate=w5
J mms indep_bg541.py --mode mms --R 60
for m in nosrc hscale bcl qrel double; do J mms_$m indep_bg541.py --mode mms --R 60 --mutate=$m; done
J mms_coarse indep_bg541.py --mode mms --R 60 --hp 0.5
J rhs indep_bg541.py --mode rhs
for m in q w; do J rhs_$m indep_bg541.py --mode rhs --mutate=$m; done
J info_old130 indep_bg541_check.py --b13 "$OUT/bg541_R120.npz" "$OLD/minibs_R130.npz" --info
J info_old150 indep_bg541_check.py --b13 "$OUT/bg541_R120.npz" "$OLD/minibs_R150.npz" --info
J info_old150_new150 indep_bg541_check.py --b13 "$OUT/bg541_R150.npz" "$OLD/minibs_R150.npz" --info
