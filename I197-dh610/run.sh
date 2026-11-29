#!/bin/bash
# #197 on dh610: dd's five variants (one process), then qd's five on four lanes (one thread each, nice 10), then analyze and its
# mutation. Each step's rc and seconds go to run.log; logs are numbered and never overwritten; the last line of run.log is "done".
RAW=$(cd "$(dirname "$0")" && pwd)
WT=$HOME/Source/negative-mass-i197/phase2/nonradial
PY=$HOME/Source/negative-mass-venv314/bin/python
J=$RAW/jsonl
mkdir -p "$J" "$RAW/logs"
cd "$WT" || exit 1
run() {
  local name=$1; shift
  local log=$RAW/logs/$name.log n=1
  while [ -e "$log" ]; do n=$((n + 1)); log=$RAW/logs/$name.$n.log; done
  local t0=$(date +%s)
  nice -n 10 "$PY" -X utf8 "$@" > "$log" 2>&1
  local rc=$?
  echo "$(date -u +%FT%TZ) $name rc=$rc s=$(( $(date +%s) - t0 ))" >> "$RAW/run.log"
  return $rc
}
run dd taylor_qd197.py run --lane=dd --jsonl-dir="$J" || { echo "failed" >> "$RAW/run.log"; exit 1; }
lane() { for k in "$@"; do run "qd_$k" taylor_qd197.py run --lane=qd --variant="$k" --jsonl-dir="$J"; done; }
lane phi & lane r90 & lane base & lane r0 tol &
wait
run analyze taylor_qd197.py analyze --jsonl-dir="$J" --ref="$HOME/Source/negative-mass-raw/I187-mac/jsonl/rows_l5_dd.jsonl"
run analyze_scale taylor_qd197.py analyze --jsonl-dir="$J" --mutate=scale
echo "done" >> "$RAW/run.log"
