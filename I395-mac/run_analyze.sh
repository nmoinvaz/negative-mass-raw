#!/bin/zsh
# run_analyze.sh: `analyze` (planted and real checks) over the records of record; the log is logs/analyze_record.txt (never overwritten) and its exit code logs/analyze_exit.txt
export NUMBA_NUM_THREADS=1
HERE=${0:A:h}; cd $HERE
[[ -e logs/analyze_record.txt ]] && { echo "analyze_record.txt exists" >> logs/analyze_exit.txt; exit 0; }
nice -n 10 ~/Source/negative-mass/.venv/bin/python ~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py analyze --raw=$HERE --bs=0.155,0.16,0.1625,0.165,0.17 > logs/analyze_record.txt 2>&1
echo "analyze exit $?" >> logs/analyze_exit.txt
