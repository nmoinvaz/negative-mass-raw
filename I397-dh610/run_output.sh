#!/bin/bash
# run_output.sh OUT: the output file of the note (notes/wormhole_evolution/settled_mass_prompt_edge0025_output.txt): the analysis of record (logs/analyze_record.log), the new p*_h scans, the failing checks under each
# mutation on the real records (logs/real_<MUT>.log), the run costs (logs/*.time and the memory log) and the numbers of the graphs. Never overwrites.
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
R=~/Source/negative-mass-raw/I397-dh610; cd $R
OUT=$1; [ -e $OUT ] && { echo "$OUT exists"; exit 1; }
PY=~/Source/negative-mass-venv314/bin/python
{
echo "== analyze (python3 settled_mass_prompt_edge0025.py analyze --raw=I397-dh610; I397-dh610/logs/analyze_record.log, $(grep -h 'analyze_record' logs/real_mutations_exit.txt | head -1; grep -E '^none ' logs/real_mutations_exit.txt))"
cat logs/analyze_record.log
echo; echo "== the new p*_h scans of #286's code at h = 0.0025 (I397-dh610/runs/stallscan_B<B>_h0.0025/stallscan.log) and the control at h = 0.02"
for d in runs/stallscan_B0.175_h0.0025 runs/stallscan_B0.2_h0.0025 runs/stallscan_B0.175_h0.02; do echo "-- $d (rc $(cat $d/stallscan.rc))"; grep -h "^B = " $d/stallscan.log; done
echo; echo "== failing checks of the analysis under each mutation on the real records (I397-dh610/logs/real_<MUT>.log)"
for M in shift_e det_one_h det_noD e3_swap runs_bar cls_swap gr1_T ctrl_T ps_next; do
  echo "-- $M: $(grep -c '^\[FAIL\]' logs/real_$M.log) failing lines; last line: $(tail -1 logs/real_$M.log)"
  grep '^\[FAIL\]' logs/real_$M.log | sed -E 's/^\[FAIL\] ([A-Za-z0-9]+): (B [0-9.]+ h [0-9.]+( side [mp])?)?.*/   \1 \2/' | sort | uniq -c
done
echo; echo "== costs of the steps (logs/*.time: wall, peak RSS) and the points' wall times"
for f in logs/edge_B*.time logs/gain_ps_B*.time logs/scan_B*.time logs/pilot_*.time; do
  echo "$(basename $f .time): $(grep -E 'Elapsed' $f | sed 's/.*: //') wall, $(grep -E 'Maximum resident' $f | sed 's/.*: //') kB peak RSS, rc $(cat ${f%.time}.rc 2>/dev/null || echo -)"
done
jq -s -r 'map(select(.wall!=null))|"edge points (all cells): n \(length), median wall \(map(.wall)|sort|.[(length/2|floor)]) s, min \(map(.wall)|min) s, max \(map(.wall)|max) s, max maxrss_MB \(map(.maxrss_MB)|max)"' points/B*_h0.0025.jsonl
awk -F, 'NR>1{if(min==""||$2<min)min=$2; n++} END{printf "memory log: %d samples every 30 s, minimum MemAvailable %.2f GB\n", n, min}' memlog.csv
echo; echo "== graph numbers (graph_edge0025.py)"
$PY graph_edge0025.py $R $R 2>&1
} > $OUT 2>&1
