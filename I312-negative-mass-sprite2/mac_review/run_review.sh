#!/bin/bash
# coordinator's Mac review of #312: derive, planted, quotes against the sources, and the m_noN control
cd /Users/nathan/Worktrees/negative-mass/wip-i312-first-law-lit/notes/black_universe
P=/Users/nathan/Source/negative-mass/.venv/bin/python
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
SRC=/Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i312/out312/raw/I312-negative-mass-sprite2
job() { n=$1; shift; nice -n 10 $P first_law_lit.py "$@" --src=$SRC > /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i312/out312/raw/I312-negative-mass-sprite2/mac_review/$n.log 2>&1; echo "exit $?" >> /Users/nathan/Source/negative-mass-sprite-out/negative-mass-sprite2/i312/out312/raw/I312-negative-mass-sprite2/mac_review/$n.log; }
job derive derive &
job planted planted &
job quotes quotes &
job mut_m_noN derive --mutate=m_noN &
wait
