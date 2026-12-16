#!/bin/bash
# Development smoke run of the S and E wrappers at the two anchors (stored roots as D roots). Output in dev/, not a result of record.
set -u
cd "$NR" || exit 2
D=$R559/dev/${SMOKE:-smoke559}; mkdir -p $D/runs $D/runs554
$PY $R559/scripts/dev_keys.py $D/keys_dev.json || exit 2
export C559_KEYS=$D/keys_dev.json C559_RUNS=$D/runs C559_RUNS554=$D/runs554
rc=0
step() { echo "=== $*"; "$@" || { echo "rc $? for $*"; rc=1; }; }
step $PY chain559_star.py build --keys=c04_1.3000,c03_1.1500 --out=$D/runs/S0.json
step $PY chain559_star.py kappa --k2 --keys=c03_1.1500 --out=$D/runs/K2.json
step $PY chain559_star.py kappa_e --keys=c04_1.3000 --out=$D/runs/K2e.json
step $PY chain559_real.py run554 --key=c04_1.3000
step $PY chain559_real.py run554 --key=c03_1.1500
step $PY chain559_real.py cand --key=c04_1.3000 --out=$D/runs/R1_c04_1.3000.json
step $PY chain559_energy.py --key=c04_1.3000 --out=$D/runs/E_c04_1.3000
exit $rc
