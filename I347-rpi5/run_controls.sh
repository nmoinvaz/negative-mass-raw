#!/bin/bash
# usage: run_controls.sh OUTDIR [NAME ...]   one process, nice 10; never overwrites a log (a rerun gets a new OUTDIR)
OUT=$1; shift
PY=$HOME/Source/negative-mass-venv314/bin/python
SCRIPT=$HOME/Source/negative-mass-i347/notes/warp/conical_closure_ind.py
mkdir -p "$OUT"
NAMES="$@"
if [ -z "$NAMES" ]; then NAMES=$($PY - <<'PYEOF'
import re
s = open(__import__("os").path.expanduser("~/Source/negative-mass-i347/notes/warp/conical_closure_ind.py")).read()
blk = s.split("MUTATIONS = {")[1].split("\n}\n")[0]
print(" ".join(re.findall(r'^    "([a-z0-9-]+)":', blk, re.M)))
PYEOF
); fi
for n in $NAMES; do
  [ -e "$OUT/ctl_$n.log" ] && { echo "skip $n (log exists)"; continue; }
  /usr/bin/time -f "%e s %M KB" -o "$OUT/ctl_$n.time" nice -n 10 env OMP_NUM_THREADS=1 $PY $SCRIPT --mutate=$n > "$OUT/ctl_$n.log" 2> "$OUT/ctl_$n.err"
  echo $? > "$OUT/ctl_$n.rc"
done
echo done > "$OUT/ALL_DONE"
