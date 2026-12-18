#!/bin/bash
# one process at a time, nice 10, one thread; each job logs to logs/<name>.log and writes done/<name>.rc; a job whose .rc exists is skipped
RAW=$HOME/Source/negative-mass-raw/I42-rpi5
NR=$HOME/Source/negative-mass-i42/notes/wormhole_evolution
PY=$HOME/Source/negative-mass-venv314/bin/python
mkdir -p "$RAW/logs" "$RAW/done"
cd "$NR" || exit 1
jobs=(
  "scan_S_h0.01|scan --fam=S --h=0.01"
  "scan_O_h0.01|scan --fam=O --h=0.01"
  "scan_S15_h0.01|scan --fam=S15 --h=0.01"
  "scan_S_h0.005|scan --fam=S --h=0.005"
  "scan_O_h0.005|scan --fam=O --h=0.005"
  "scan_S15_h0.005|scan --fam=S15 --h=0.005"
  "late_S_h0.01|late --fam=S --h=0.01"
  "late_O_h0.01|late --fam=O --h=0.01"
  "late_S15_h0.01|late --fam=S15 --h=0.01"
  "late_S_h0.005|late --fam=S --h=0.005"
  "late_O_h0.005|late --fam=O --h=0.005"
  "late_S15_h0.005|late --fam=S15 --h=0.005"
)
for j in "${jobs[@]}"; do
  name=${j%%|*}; args=${j#*|}
  [ -f "$RAW/done/$name.rc" ] && continue
  echo "$(date -Is) start $name (load $(cut -d' ' -f1-3 /proc/loadavg))" >> "$RAW/logs/queue.log"
  nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 "$PY" second_window.py $args --raw="$RAW" > "$RAW/logs/$name.log" 2>&1
  echo $? > "$RAW/done/$name.rc"
  echo "$(date -Is) end $name rc $(cat "$RAW/done/$name.rc")" >> "$RAW/logs/queue.log"
done
echo "$(date -Is) queue finished" >> "$RAW/logs/queue.log"
