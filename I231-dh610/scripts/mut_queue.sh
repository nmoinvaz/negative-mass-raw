#!/bin/bash
# the mutation runs on the committed code (60531d3): each must print "exactly the declared set". One unit each, at most 4 at a time.
L=$HOME/Source/negative-mass-raw/I231-dh610/scripts/launch.sh
$L mut-six-amp_h runs/mut_amp_h6 3600 @PY@ ct_convergence.py mutate --mutate=amp_h --suite=six
$L mut-six-ratio_inv runs/mut_ratio_inv6 3600 @PY@ ct_convergence.py mutate --mutate=ratio_inv --suite=six
for m in finder_sign control_ghost theta_coef amp_h ghost_h interp_off interp_row static_pulse w_scale ratio_inv; do
  $L mut-$m runs/mut_$m 3600 @PY@ ct_convergence.py mutate --mutate=$m
done
