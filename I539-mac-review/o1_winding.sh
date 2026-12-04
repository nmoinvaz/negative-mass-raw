#!/bin/bash
# O1a: the contour of box B575 at alpha_0 = 1.012575 (README), D, R_s and lg recorded per node.
source "$HOME/Source/negative-mass-raw/I539-mac-review/env.sh"
cd "$NR" || exit 2
L=$RV/logs/O1_winding_B575.log
[ -e "$L" ] && { echo "$L exists"; exit 3; }
echo "# $(date -u +%FT%TZ) $(git rev-parse --short=7 HEAD) compact_polar_moment539_winding.py B575" > "$L"
nice -n 10 "$PY" -u compact_polar_moment539_winding.py 2 1.000000000e-06 2.000000000e-03 0.322550000 --y0=0.321300000 --star=a1.012575 --plant=5.007500000e-04,0.322237500 --cachedir=$RV/rec/B575_a1.012575 >> "$L" 2>&1
echo "exit $?" >> "$L"
