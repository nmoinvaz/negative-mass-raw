#!/bin/bash
# Gated queue worker of I110-rpi5.   Usage: ./launch_I110.sh        (start up to 3 workers; they share jobs.txt and qpos)
# jobs.txt lines: name|l|args of kappa_eff_run.py ($RAW is substituted). Output of a job: <outdir>/kappa_eff_l<l>_output.txt,
# <outdir>/kappa_eff_l<l>_w0.7603.csv, <outdir>/kappa_eff_l<l>.err (per-gamma times), done/<name>.rc.
# Before every job, under one lock, a worker counts this task's kappa_eff_run.py processes and the CPU use of all other processes:
#   other work above 100 % CPU  ->  at most 1 of this task's processes;   otherwise at most 3.   Checked once a minute.
HERE=$(cd "$(dirname "$0")" && pwd)
export RAW=$HERE IP=$HOME/Source/negative-mass-i110/phase2/ill_posed PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "$RAW/done"
next() {
  flock "$RAW/queue.lock" bash -c '
    cd "$RAW"; n=$(cat qpos 2>/dev/null || echo 0)
    while name=$(sed -n "$((n+1))p" jobs.txt | cut -d"|" -f1); [ -n "$name" ]; do
      n=$((n+1))
      [ -f "done/$name.rc" ] && continue
      echo $n > qpos; echo "$name"; exit 0
    done; echo $n > qpos'
}
while name=$(next); [ -n "$name" ]; do
  line=$(grep "^$name|" "$RAW/jobs.txt"); l=$(echo "$line" | cut -d'|' -f2); args=$(echo "$line" | cut -d'|' -f3- | sed "s#\$RAW#$RAW#g")
  outdir=$(echo "$args" | sed -n 's/.*--outdir=\([^ ]*\).*/\1/p'); mkdir -p "$outdir"
  exec 9> "$RAW/gate.lock"; waited=0
  while true; do
    flock 9
    mine=$(pgrep -fc "^$PY -u kappa_eff_run.py")
    other=$(ps -eo pcpu,args | grep -v "kappa_eff_run.py" | awk '$1 > 30 && !/ps -eo|awk|claude|herdr|tailscaled|gnome/ {s += $1} END {printf "%d", s}')
    if [ "$other" -gt 100 ]; then cap=1; else cap=3; fi
    [ "$mine" -lt "$cap" ] && break
    flock -u 9
    [ $waited -eq 0 ] && echo "$(date -Is) waiting to start $name: $mine of mine running, other CPU ${other}% (cap $cap)" >> "$RAW/queue.log"
    waited=1; sleep 60
  done
  echo "$(date -Is) start $name: kappa_eff_run.py $l $args (mine $mine, other CPU ${other}%, cap $cap)" >> "$RAW/queue.log"
  ( cd "$IP" && /usr/bin/time -v nice -n 10 "$PY" -u kappa_eff_run.py "$l" $args > "$outdir/kappa_eff_l${l}_output.txt" 2> "$outdir/kappa_eff_l${l}.err" 9>&- ; echo $? > "$RAW/done/$name.rc" ) &
  pid=$!; sleep 3; flock -u 9; exec 9>&-
  wait $pid
  echo "$(date -Is) end $name rc=$(cat "$RAW/done/$name.rc")" >> "$RAW/queue.log"
done
