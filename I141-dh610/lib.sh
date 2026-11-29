# Helpers of run2.sh (#141 amendment 1). RAW may be overridden for a test.
WT=${WT:-$HOME/Source/negative-mass-i141}
RAW=${RAW:-$HOME/Source/negative-mass-raw/I141-dh610}
PY=$HOME/Source/negative-mass-venv314/bin/python
T=notes/warp/tanh_spectrum.py
MINAVAIL=${MINAVAIL:-20}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
avail() { free -g | awk '/^Mem:/{print $7}'; }
# One loop: wait until at least MINAVAIL GB are available, a line to run.log every 120 s.
waitmem() {
  local t0=$(date +%s)
  while [ "$(avail)" -lt "$MINAVAIL" ]; do
    echo "$(date -u +%FT%TZ) waiting: available $(avail) GB < $MINAVAIL GB" >> "$RAW/run.log"; sleep 120
  done
  [ $(( $(date +%s) - t0 )) -gt 0 ] && echo "waited $(( $(date +%s) - t0 )) s for memory" >> "$RAW/run.log"
  return 0
}
# Report-only: available memory and the resident size of the tanh_spectrum.py solves, every 120 s.
sampler() {
  while true; do
    echo "$(date -u +%FT%TZ) avail=$(avail)GB tanh_rss=$(ps -eo rss,args | awk '$2 ~ /venv314\/bin\/python$/ && /tanh_spectrum/ {s+=$1} END{printf "%.2f", s/1048576}')GiB load=$(cut -d' ' -f1 /proc/loadavg)" >> "$RAW/mem.log"
    sleep 120
  done
}
# run NAME WALL_LIMIT_S args-of-python...
run() {
  local name=$1 limit=$2; shift 2
  [ -e "$RAW/$name.log" ] && { echo "$name: log exists, not run" >> "$RAW/run.log"; return; }
  waitmem
  local t0=$(date +%s)
  echo "$(date -u +%FT%TZ) $name start, available $(avail) GB: $*" >> "$RAW/run.log"
  timeout "$limit" nice -n 10 /usr/bin/time -v -o "$RAW/$name.time" "$PY" -u "$@" > "$RAW/$name.log" 2>&1
  local rc=$?
  echo "$name rc=$rc s=$(( $(date +%s) - t0 ))" >> "$RAW/run.log"
}
# run_stop1 NAME WALL_LIMIT_S PATTERN args-of-python... : as run, but SIGTERM the solve once PATTERN is in the log (one sector).
run_stop1() {
  local name=$1 limit=$2 pat=$3; shift 3
  [ -e "$RAW/$name.log" ] && { echo "$name: log exists, not run" >> "$RAW/run.log"; return; }
  waitmem
  local t0=$(date +%s) first=-1
  echo "$(date -u +%FT%TZ) $name start, available $(avail) GB, stop at '$pat': $*" >> "$RAW/run.log"
  timeout "$limit" nice -n 10 /usr/bin/time -v -o "$RAW/$name.time" "$PY" -u "$@" > "$RAW/$name.log" 2>&1 &
  local bg=$!
  while kill -0 "$bg" 2>/dev/null; do
    if grep -q -- "$pat" "$RAW/$name.log"; then
      first=$(( $(date +%s) - t0 ))
      pkill -TERM -f "^$PY -u $*"
      break
    fi
    sleep 15
  done
  wait "$bg"
  local rc=$?
  echo "$name rc=$rc s=$(( $(date +%s) - t0 )) first_line_s=$first" >> "$RAW/run.log"
}
