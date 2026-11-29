#!/bin/bash
# Reading mutations on the record (reported, not declared): the full script on the real e11/e12 with one input broken. Usage: run_record_mutations.sh <n>
# Logs: record_mut/<name>.<n>.log, record_mut/<name>.<n>/projected_data.json; the exit code is 1 where the effect differs from the development declaration, which does not cover ACC2/ACC3.
WT=$HOME/Source/negative-mass-i341/notes/wormhole_evolution
RAW=$HOME/Source/negative-mass-raw/I341-mac
PY=$HOME/Source/negative-mass/.venv/bin/python
N=${1:-1}
export NUMBA_NUM_THREADS=1
cd "$WT" || exit 2
lane() {
  for m in "$@"; do
    mkdir -p "$RAW/record_mut/$m.$N"
    nice -n 10 "$PY" settled_mass_projected.py analyze --part=record --raw="$RAW/record_mut/$m.$N" --mutate="$m" --baseline="$RAW/record/analyze_record.1.log" > "$RAW/record_mut/$m.$N.log" 2>&1
    echo "$m rc $?" >> "$RAW/record_mut/rc.$N.txt"
  done
}
lane m1_sign m1_half &
lane rdot_off s_off &
wait
echo done >> "$RAW/record_mut/rc.$N.txt"
