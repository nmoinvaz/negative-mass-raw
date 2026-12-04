#!/bin/bash
# the #550 chain: builds -> checks, cells, #6 runs -> floors -> record. A stage that did not produce what the next needs stops the chain.
S=$(cd "$(dirname "$0")" && pwd); D=$S/..; X=$D/logs/exits.txt
NR=$HOME/Source/negative-mass-i550/phase2/nonradial; PY=$HOME/Source/negative-mass-venv314/bin/python
last() { grep "^$1 exit" "$X" | tail -1 | awk '{print $3}'; }
stage() { bash "$S/run_stage.sh" "$1" 0 2 & bash "$S/run_stage.sh" "$1" 1 2 & wait; }
stop() { echo "chain: $1" >> "$X"; exit 1; }
mkdir -p "$D/logs"
stage "$S/jobs_0.txt"
for t in build80 build100 build_nu0 build_alpha build_qeps build_dx; do [ "$(last b/$t)" = 0 ] || stop "build $t did not exit 0"; done
stage "$S/jobs_1.txt"
python3 -c "import json,sys; sys.exit(0 if len(json.load(open('$D/data/v/VN.json'))['variants']) == 8 else 1)" || stop "VN.json has no 8 variants"
python3 "$S/make_fl_jobs.py" || stop "make_fl_jobs failed"
stage "$S/jobs_FL_e.txt"
stage "$S/jobs_FL_n.txt"
cd "$NR" && nice -n 10 $PY indep_ell3_550_record.py > "$D/record.txt" 2>&1; echo "record exit $?" >> "$X"
