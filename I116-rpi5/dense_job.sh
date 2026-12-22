#!/bin/bash
# dense_job.sh BOX [ctl] : the dense recount of BOX (grids 24 and 37); with ctl, then each control mutation of near_axis_dense_i116.py on it (each must exit 1)
cd "$NR" || exit 2
W="$PY -u near_axis_dense_i116.py --raw=$RAWROOT --features=complex"
$W --dense=$1; a=$?
echo "EXITS dense=$a"
d=0
if [ "$2" = ctl ]; then
  for m in nowindow reverse wrongdouble misplant; do
    $W --dense=$1 --mutate=$m; r=$?
    echo "EXIT control $m $r (1 = fired)"
    [ $r -eq 1 ] || d=1
  done
fi
[ $a -eq 0 ] && [ $d -eq 0 ]
