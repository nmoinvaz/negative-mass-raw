#!/usr/bin/env bash
# Coordinator's review of #367, from phase2/nonradial of a checkout of wip/i367-axial-compact (65b44da).
set -u
R=${R:-$HOME/Source/negative-mass-raw/I367-rpi5/mac_review}; P=${P:-python3}; SN=$R/../stars/snap
OMP_NUM_THREADS=1 nice -n 10 $P axial_compact.py --snap $SN > $R/axial_compact_output.txt; echo "check exit $? (expect 0)"
OMP_NUM_THREADS=1 nice -n 10 $P axial_compact.py --snap $SN --mutate=m_sign > $R/m_sign.txt 2>&1; echo "m_sign exit $? (expect 1)"
diff <(tail -n +2 $R/axial_compact_output.txt) <(tail -n +2 axial_compact_output.txt) && echo "equal to the record below line 1"
