#!/bin/bash
# strip_job.sh BOX NPTS [ctl] : the record count of BOX, then its E runs (f64 against dd, and the Zerilli start 3 times larger) at NPTS points; with ctl, then every mutation of the driver on the box (each must exit 1)
cd "$NR" || exit 2
W="$PY -u near_axis_i116.py --raw=$RAWROOT --features=complex"
$W --boxes=$1; a=$?
$W --evalcmp=dd --boxes=$1 --npts=$2; b=$?
$W --evalcmp=zf --boxes=$1 --npts=$2; c=$?
echo "EXITS count=$a evalcmp_dd=$b evalcmp_zf=$c"
d=0
if [ "$3" = ctl ]; then
  for m in reverse wrongdouble misplant jsign star_eps rs_shift kmin_shift strip_off conj_s; do
    $W --boxes=$1 --mutate=$m; r=$?
    echo "EXIT control $m $r (1 = fired)"
    [ $r -eq 1 ] || d=1
  done
fi
[ $a -eq 0 ] && [ $b -eq 0 ] && [ $c -eq 0 ] && [ $d -eq 0 ]
