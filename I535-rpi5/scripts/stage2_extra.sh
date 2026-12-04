#!/bin/bash
# Added after A5 failed (post hoc, no bar, not part of the acceptance): the wrong sign of M on the stored-radius 1.10 star
# (R = 47.62 < L = 50, so the star's tail acts), against the true tail and the old tail. Run after stage2_post.sh.
. "$(dirname "$0")/lib.sh"
S2=logs/stage2; M=$HERE/data/real; Z=$HERE/data/zeros
S0_110=1.441502e-4+0.05283095j
run $S2 build_st110_ms 0 $OWN build --alpha 1.10 --R 0 --out-dir $M --name st110_ms --tail true1 --tmut msign
run $S2 z110_st_msign 0 $OWN zero --bg $M/st110_ms.npz --N 451 --L 50 --s0 $S0_110 --robin true1 --ext true1 --tmut msign --json $Z/z110_st_msign.json
run $S2 X_st110_msign_tt 0 $OWN cmp --mode diag --a $Z/z110_st_msign.json --b $Z/z110_st_tt.json --id X_st110_msign_tt
run $S2 X_st110_msign_yy 0 $OWN cmp --mode diag --a $Z/z110_st_msign.json --b $Z/z110_st_yy.json --id X_st110_msign_yy
