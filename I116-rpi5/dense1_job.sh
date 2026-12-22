#!/bin/bash
# dense1_job.sh BOX [only] [AFTER_RC] : the dense recount of BOX on one grid (24); with AFTER_RC, first wait for that .rc file (the plain job that writes the box's jsonl);
# with only, then the E runs of the box (f64 against dd, and the Zerilli start 3 times larger, 3 points) on the points the recount stored (the box has no plain count)
cd "$NR" || exit 2
[ -n "$3" ] && { /home/nathan/.local/bin/wait-arriba file "$3" --timeout 12h --interval 60s || exit 3; }
W="$PY -u near_axis_dense_i116.py --raw=$RAWROOT --features=complex --grids=24"
$W --dense=$1; a=$?
echo "EXITS dense=$a"
b=0; c=0
if [ "$2" = only ]; then
  V="$PY -u near_axis_i116.py --raw=$RAWROOT --features=complex"
  $V --evalcmp=dd --boxes=$1 --npts=3; b=$?
  $V --evalcmp=zf --boxes=$1 --npts=3; c=$?
  echo "EXITS evalcmp_dd=$b evalcmp_zf=$c"
fi
[ $a -eq 0 ] && [ $b -eq 0 ] && [ $c -eq 0 ]
