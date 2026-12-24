#!/bin/bash
# Coordinator's rerun on the Mac: the analysis of record and one mutation, from notes/wormhole_evolution of the #333 branch.
cd "$(dirname "$0")/../../../Worktrees/negative-mass/wip-i333-route7/notes/wormhole_evolution" 2>/dev/null || cd ~/Worktrees/negative-mass/wip-i333-route7/notes/wormhole_evolution
# settled_mass_route7.py reads FROZEN.json, ROUTE.json and DESIGN.md from ~/out333 (the sprite path); on the Mac ~/out333 is a link to this raw folder.
[ -e ~/out333 ] || ln -s ~/Source/negative-mass-raw/I333-negative-mass-sprite1 ~/out333
P=~/Source/negative-mass/.venv/bin/python
RAW=~/Source/negative-mass-raw
OUT=$RAW/I333-negative-mass-sprite1/mac_review
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 10 $P settled_mass_route7.py analyze --part=record --raw=$RAW --out=$RAW/I333-negative-mass-sprite1 > $OUT/analyze_record.log 2>&1; echo "analyze record exit $?" | tee $OUT/exits.txt
nice -n 10 $P settled_mass_route7.py analyze --part=record --mutate=swap_triples --baseline=$RAW/I333-negative-mass-sprite1/analyze_record.4.log --raw=$RAW --out=$RAW/I333-negative-mass-sprite1 > $OUT/mut_swap_triples.log 2>&1; echo "swap_triples exit $?" | tee -a $OUT/exits.txt
