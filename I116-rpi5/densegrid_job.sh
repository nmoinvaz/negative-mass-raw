#!/bin/bash
# densegrid_job.sh BOX GRID : one more grid for the dense recount of BOX (the stored grids are kept; see near_axis_i116.md, addendum 2026-12-23)
cd "$NR" || exit 2
$PY -u near_axis_dense_i116.py --raw=$RAWROOT --features=complex --grids=$2 --dense=$1
