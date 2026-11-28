#!/bin/bash
# usage: run1.sh KIND N K E OUTROOT PSTARDIR   (KIND = job | member); one run of settled_mass_delta_d56.py, log, err and rc beside it; a finished run (rc 0) is skipped;
# an earlier unfinished log is kept as .run<i> (nothing is overwritten or deleted).
set -u
kind=$1; n=$2; k=$3; e=$4; root=$5; ps=$6
D=$((n + 2)); tag=D${D}_G_k${k}; d=$root/$tag/e$e
sub=chain; [ "$kind" = member ] && sub=member
out=$d/$sub; lg=$d/logs; mkdir -p "$lg"
if [ -f "$lg/$kind.rc" ] && [ "$(cat "$lg/$kind.rc")" = 0 ]; then echo "skip $tag e$e $kind"; exit 0; fi
if [ -f "$lg/$kind.log" ]; then
  i=1; while [ -f "$lg/$kind.log.run$i" ]; do i=$((i + 1)); done
  mv "$lg/$kind.log" "$lg/$kind.log.run$i"
  [ -f "$lg/$kind.err" ] && mv "$lg/$kind.err" "$lg/$kind.err.run$i"
  [ -f "$lg/$kind.rc" ] && mv "$lg/$kind.rc" "$lg/$kind.rc.run$i"
  [ -d "$out" ] && mv "$out" "$out.run$i"
fi
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$HOME/Source/negative-mass-i298/notes/wormhole_evolution" || exit 99
run() {
  timeout 7200 $HOME/Source/negative-mass-venv314/bin/python settled_mass_delta_d56.py "$kind" --n=$n --k=$k --e=$e --out="$out" --pstar="$ps" > "$lg/$kind.log" 2> "$lg/$kind.err"
  echo $? > "$lg/$kind.rc"      # 124 = stopped at the 2 h limit
}
if [ "$kind" = job ] && [ "$n" = 4 ] && [ "$k" = 2 ]; then
  # one D = 6, h = 0.00125 chain at a time (10 to 14 GB each; coordinator's ruling 2026-11-28): wait for the lock and for any earlier one started without it
  exec 9> "$HOME/Source/negative-mass-raw/I298-dh610/scripts/heavy.lock"
  flock 9
  while pgrep -f "settled_mass_delta_d56.py job --n=4 --k=2" > /dev/null; do sleep 15; done
  run
else
  run
fi
