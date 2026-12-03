#!/bin/bash
# Development run (not evidence): each tail check and the effect of each of its mutations, before the README fixes the bars.
. "$(dirname "$0")/lib.sh"
D=logs/dev
for c in sym ricc ode jac default starbc; do run $D chk_$c 0 $TAIL $c; done
for m in sym_eq msign nok; do run $D sym_$m 1 $TAIL sym --mutate $m; done
for m in ric_f msign nok; do run $D ricc_$m 1 $TAIL ricc --mutate $m; done
run $D ode_ode_om 1 $TAIL ode --mutate ode_om
run $D jac_jac_dm 1 $TAIL jac --mutate jac_dm
run $D default_default_true1 1 $TAIL default --mutate default_true1
for m in msign nok; do run $D starbc_$m 1 $TAIL starbc --mutate $m; done
echo "dev_effects done" >> $HERE/logs/exits.txt
