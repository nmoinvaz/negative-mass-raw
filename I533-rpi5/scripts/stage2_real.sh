#!/bin/bash
# Stage 2: the real stars. Starts only when logs/stage1/GATE says PASS. A line whose result differs from its expected
# status is recorded in logs/exits.txt and does not stop the stage (a failed check is a result).
. "$(dirname "$0")/lib.sh"
[ "$(cat $HERE/logs/stage1/GATE 2>/dev/null)" = PASS ] || { echo "stage 1 gate is not PASS"; exit 2; }
S2=logs/stage2; M=$HERE/data/real; Z=$HERE/data/zeros
R110=$($PY -c "import numpy as np; print(repr(float(np.load('$SNAPD/star_a1.1000.npz')['R'])))")
R130=$($PY -c "import numpy as np; print(repr(float(np.load('$SNAPD/star_a1.3000.npz')['R'])))")
mkdir -p $HERE/$S2; echo "snapshot R: 1.10 $R110, 1.30 $R130" >> $HERE/$S2/snapshot_R.txt
S0_130=9.926839e-5+0.01906807j; S0_110=1.441502e-4+0.05283095j
G60=$R501/G_L60_N541.log; G50=$R501/G_L50_N451.log; H50=$R501/H_L50_N451.log; H60=$R501/H_L60_N541.log
# builds: the primary stars at the snapshots' own outer radius, the stars at #529's mesh radius, the mutations
run $S2 build_own110 0 $OWN build --alpha 1.10 --R $R110 --out-dir $M --name own110
run $S2 build_own130 0 $OWN build --alpha 1.30 --R $R130 --out-dir $M --name own130
run $S2 build_st110 0 $OWN build --alpha 1.10 --out-dir $M --name st110
run $S2 build_st130 0 $OWN build --alpha 1.30 --out-dir $M --name st130
for m in qeps lameps rich_odd nonest deg3; do
  run $S2 build_own110_$m 1 $OWN build --alpha 1.10 --R $R110 --out-dir $M --name own110_$m --mutate $m
  run $S2 build_own130_$m 1 $OWN build --alpha 1.30 --R $R130 --out-dir $M --name own130_$m --mutate $m
done
# A0: #501's own residual check of the static-star equations, on the own stars through its unchanged command line
for a in 110 130; do
  run $S2 bgcheck_$a 0 env I501_SNAP=$M/own$a.npz $PY indep_polar501_bgcheck.py --case=t10
  for m in bgq bglam; do run $S2 bgcheck_${a}_$m 1 env I501_SNAP=$M/own$a.npz $PY indep_polar501_bgcheck.py --case=t10 --mutate=$m; done
done
# profile distance to the snapshot at the collocation nodes (diagnostic)
run $S2 diff_110_L50_N451 0 $OWN diff --bg $M/own110.npz --bg2 $SNAPD/star_a1.1000.npz --N 451 --L 50
run $S2 diff_130_L60_N541 0 $OWN diff --bg $M/own130.npz --bg2 $SNAPD/star_a1.3000.npz --N 541 --L 60
# A2: the four zeros
zero() { tag=$1; want=$2; bg=$3; N=$4; L=$5; s0=$6; shift 6
  run $S2 $tag $want $OWN zero --bg $M/$bg.npz --N $N --L $L --s0 $s0 --json $Z/$tag.json "$@"; }
zero z130_L60_N541 0 own130 541 60 $S0_130 --ref $G60 --bar 1e-6 --id A2 --positive
zero z130_L50_N451 0 own130 451 50 $S0_130 --ref $G50 --bar 1e-6 --id A2 --positive
zero z110_L50_N451 0 own110 451 50 $S0_110 --ref $H50 --bar 1e-6 --id A2 --positive
zero z110_L60_N541 0 own110 541 60 $S0_110 --ref $H60 --bar 1e-6 --id A2 --positive
# mutated stars at the two task settings: qeps is expected to pass A2, lameps to fail it
zero z130_L60_N541_qeps 0 own130_qeps 541 60 $S0_130 --ref $G60 --bar 1e-6 --id A2
zero z130_L60_N541_lameps 1 own130_lameps 541 60 $S0_130 --ref $G60 --bar 1e-6 --id A2
zero z110_L50_N451_qeps 0 own110_qeps 451 50 $S0_110 --ref $H50 --bar 1e-6 --id A2
zero z110_L50_N451_lameps 1 own110_lameps 451 50 $S0_110 --ref $H50 --bar 1e-6 --id A2
# error-bar controls: the finest raw level instead of the extrapolated profile
zero z130_L60_N541_raw16000 0 own130_raw16000 541 60 $S0_130
zero z110_L50_N451_raw16000 0 own110_raw16000 451 50 $S0_110
# T1 diagnostic: the stars on #529's mesh radius (the exterior then differs), and the 1.10 exterior continuations
zero z130_L60_N541_stored 0 st130 541 60 $S0_130
zero z110_L50_N451_stored 0 st110 451 50 $S0_110
zero z110_L50_N451_stored_flat 0 st110 451 50 $S0_110 --tail flat
zero z110_L50_N451_stored_nolog 0 st110 451 50 $S0_110 --tail nolog
# A4: the mutated zero moves further than the shift found (and the identity mutation must fail it)
cmpz() { tag=$1; want=$2; shift 2; run $S2 $tag $want $OWN cmp "$@"; }
for m in qeps lameps; do
  cmpz A4_130_$m 0 --mode gt --a $Z/z130_L60_N541_$m.json --b $Z/z130_L60_N541.json --c $G60 --id A4_130_$m
  cmpz A4_110_$m 0 --mode gt --a $Z/z110_L50_N451_$m.json --b $Z/z110_L50_N451.json --c $H50 --id A4_110_$m
done
cmpz A4_130_identity 1 --mode gt --a $Z/z130_L60_N541.json --b $Z/z130_L60_N541.json --c $G60 --id A4_130_identity --mutate identity
cmpz A4_110_identity 1 --mode gt --a $Z/z110_L50_N451.json --b $Z/z110_L50_N451.json --c $H50 --id A4_110_identity --mutate identity
# differences printed for the report (diagnostics)
cmpz D_130_raw16000 0 --mode diag --a $Z/z130_L60_N541_raw16000.json --b $Z/z130_L60_N541.json --id D_130_raw16000
cmpz D_110_raw16000 0 --mode diag --a $Z/z110_L50_N451_raw16000.json --b $Z/z110_L50_N451.json --id D_110_raw16000
cmpz T1_130 0 --mode diag --a $Z/z130_L60_N541_stored.json --b $Z/z130_L60_N541.json --id T1_130
cmpz T1_110 0 --mode diag --a $Z/z110_L50_N451_stored.json --b $Z/z110_L50_N451.json --id T1_110
cmpz T1_110_flat 0 --mode diag --a $Z/z110_L50_N451_stored_flat.json --b $Z/z110_L50_N451_stored.json --id T1_110_flat
cmpz T1_110_nolog 0 --mode diag --a $Z/z110_L50_N451_stored_nolog.json --b $Z/z110_L50_N451_stored.json --id T1_110_nolog
echo "stage2 done" >> $HERE/logs/exits.txt
