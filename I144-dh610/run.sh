#!/bin/bash
# dh610 rerun of #140's window re-tabulation: retab (and abscut), the window part (and abscut).
WT=$HOME/Source/negative-mass-i144
RAW=$HOME/Source/negative-mass-raw/I144-dh610
R140=$HOME/Source/negative-mass-raw/I140-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WT" || exit 1
run() {
  local name=$1; shift
  [ -e "$RAW/$name.log" ] && { echo "$name: log exists, not overwritten" >> "$RAW/run.log"; return; }
  local t0=$(date +%s)
  nice -n 10 "$PY" -X utf8 "$@" > "$RAW/$name.log" 2>&1
  local rc=$?
  echo "$name rc=$rc s=$(( $(date +%s) - t0 ))" >> "$RAW/run.log"
}
run retab_dh610 $R140/retab.py --tag=dh610 --ts=$WT/notes/warp --csv=$RAW/retab_dh610.csv
run retab_dh610_abscut $R140/retab.py --tag=dh610 --ts=$WT/notes/warp --mutate=abscut --csv=$RAW/retab_dh610_abscut.csv
run window notes/warp/tanh_spectrum.py --part=window
run window_abscut notes/warp/tanh_spectrum.py --part=window --mutate=abscut
echo done >> "$RAW/run.log"
