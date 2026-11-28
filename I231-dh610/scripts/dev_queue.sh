#!/bin/bash
# the development runs on the frozen code: the reduced suite unmutated and under each mutation (dev/), and the six-level suite (normal m = 0..5) for PRE. Each is its own unit.
L=$HOME/Source/negative-mass-raw/I231-dh610/scripts/launch.sh
$L dev-six dev/baseline6 3600 @PY@ ct_convergence.py dev --suite=six
$L dev-amph6 dev/mut_amp_h6 3600 @PY@ ct_convergence.py mutate --mutate=amp_h --suite=six
$L dev-ratioinv6 dev/mut_ratio_inv6 3600 @PY@ ct_convergence.py mutate --mutate=ratio_inv --suite=six
$L dev-finder dev/mut_finder_sign 3600 @PY@ ct_convergence.py mutate --mutate=finder_sign
$L dev-base dev/baseline 3600 @PY@ ct_convergence.py dev
for m in amp_h ghost_h interp_off interp_row theta_coef static_pulse w_scale ratio_inv control_ghost; do
  $L dev-$m dev/mut_$m 3600 @PY@ ct_convergence.py mutate --mutate=$m
done
# the pilot (normal pulse, h = 0.00177, tol 1e-2) and the exploration scripts that were looked at before the criteria were written (rerun with the frozen code)
$L pilot pilot 3600 @PY@ ct_convergence.py job --kind=normal --ms=2 --out=@RAW@/pilot
for k in 1 2 3 4; do $L explore$k dev/explore_log$k 3600 @PY@ @RAW@/dev/explore/explore$k.py; done
