#!/bin/bash
# #141 on dh610: the option against main's script at the own sizes, then planted and shift at P = 200, 160 panels (sigma R = 8).
# One process at a time, one thread, nice 10. A P = 200 run waits while available memory is under 16 GB. A log is never overwritten.
WT=$HOME/Source/negative-mass-i141
RAW=$HOME/Source/negative-mass-raw/I141-dh610
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WT" || exit 1
T=notes/warp/tanh_spectrum.py
OLD=$RAW/tanh_spectrum_main_87edbcc.py
echo "$(date -u +%FT%TZ) start, code $(git rev-parse HEAD)" >> "$RAW/run.log"
avail() { free -g | awk '/^Mem:/{print $7}'; }
waitmem() {
  local t0=$(date +%s)
  while [ "$(avail)" -lt 16 ]; do echo "$(date -u +%FT%TZ) waiting: available $(avail) GB < 16 GB" >> "$RAW/run.log"; sleep 120; done
  [ $(( $(date +%s) - t0 )) -gt 0 ] && echo "waited $(( $(date +%s) - t0 )) s for memory" >> "$RAW/run.log"
}
run() {  # run NAME WALL_LIMIT_S command...
  local name=$1 limit=$2; shift 2
  [ -e "$RAW/$name.log" ] && { echo "$name: log exists, not run" >> "$RAW/run.log"; return; }
  waitmem
  local t0=$(date +%s)
  echo "$(date -u +%FT%TZ) $name start, available $(avail) GB: $*" >> "$RAW/run.log"
  timeout "$limit" nice -n 10 /usr/bin/time -v -o "$RAW/$name.time" "$PY" -u "$@" > "$RAW/$name.log" 2>&1
  local rc=$?
  echo "$name rc=$rc s=$(( $(date +%s) - t0 ))" >> "$RAW/run.log"
}
# 1. the option leaves the own sizes unchanged: main's script and this one, same machine
run opt_main_planted 3600 "$OLD" --part=planted
run opt_new_planted 3600 $T --part=planted
run opt_main_shift 3600 "$OLD" --part=shift
run opt_new_shift 3600 $T --part=shift
# 2. planted at P = 200, 160 panels, and its mutation half (same command, full sizes, m = 1/2, 3/2, 5/2)
run planted_p200 7200 $T --part=planted --sigmas=8 --p=8:200 --npan=160
run planted_p200_half 7200 $T --part=planted --sigmas=8 --p=8:200 --npan=160 --mutate=half
# 3. shift's pilot (quick sizes: m = 1/2, dK 14, Lw 16) at P = 200, and its mutation lscale
run shift_quick_p200 7200 $T --part=shift --quick --sigmas=8 --p=8:200 --npan=160
run shift_quick_p200_lscale 7200 $T --part=shift --quick --sigmas=8 --p=8:200 --npan=160 --mutate=lscale
# 4. shift at P = 200 (full sizes), unless the pilot projects over 4.5 h (11 x the pilot's wall)
pw=$(sed -n 's/^shift_quick_p200 rc=0 s=\([0-9]*\)$/\1/p' "$RAW/run.log" | tail -1)
if [ -n "$pw" ] && [ "$pw" -le 1500 ]; then
  run shift_p200 21600 $T --part=shift --sigmas=8 --p=8:200 --npan=160
else
  echo "shift_p200 not started: pilot wall '${pw}' s is missing or over 1500 s" >> "$RAW/run.log"
fi
echo "$(date -u +%FT%TZ) done" >> "$RAW/run.log"
