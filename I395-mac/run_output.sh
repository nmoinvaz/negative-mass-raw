#!/bin/zsh
# run_output.sh OUT: the output file of #395 (notes/wormhole_evolution/settled_mass_prompt_edge_output.txt): the table and report of the stored records, the p*_h scans of the
# refinement B, and the analysis record logs/analyze_record.txt (112 checks, run at driver commit e9149e2; the report command was added after it and runs no checks).
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}; cd $HERE
OUT=$1; [[ -e $OUT ]] && { echo "$OUT exists"; exit 1; }
BS=0.155,0.16,0.1625,0.165,0.17
{
echo "== table (python3 settled_mass_prompt_edge.py table --raw=I395-mac --bs=$BS)"
nice -n 10 $PY $DRV table --raw=$HERE --bs=$BS
echo; echo "== report (python3 settled_mass_prompt_edge.py report --raw=I395-mac --bs=$BS)"
nice -n 10 $PY $DRV report --raw=$HERE --bs=$BS
echo; echo "== p*_h of the refinement B = 0.1625 (settled_mass_b.py stallscan, I395-mac/logs/stallscan_B0.1625_h*.txt)"
grep -h "^B = 0.1625" logs/stallscan_B0.1625_h0.01.txt | sed 's/^/h = 0.01:  /'
grep -h "^B = 0.1625" logs/stallscan_B0.1625_h0.005.txt | sed 's/^/h = 0.005: /'
echo; echo "== analyze (python3 settled_mass_prompt_edge.py analyze --raw=I395-mac --bs=$BS; I395-mac/logs/analyze_record.txt, $(grep -o 'exit [0-9]*' logs/analyze_exit.txt))"
cat logs/analyze_record.txt
} > $OUT 2>&1
