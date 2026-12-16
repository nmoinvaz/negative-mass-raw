#!/bin/bash
source ~/Source/negative-mass-raw/I567-rpi5/scripts/env567.sh
cd $NR
export C559_KEYS=$R567/dev/keys_smoke2.json C559_RUNS=$R567/dev/te_runs C559_RUNS554=$R567/dev/te_runs554
$PY -u chain559_real.py cand --key=c03_1.12720 --out=$R567/dev/te_runs/R1_c03_1.12720.json > $R567/dev/te_C.log 2>&1; echo "C exit $?" >> $R567/dev/te_C.log
$PY -u mut568_energy.py --key=c03_1.12720 --settled=0.01 --out=$R567/dev/te_runs/E_c03_1.12720 > $R567/dev/te_E.log 2>&1; echo "E exit $?" >> $R567/dev/te_E.log
