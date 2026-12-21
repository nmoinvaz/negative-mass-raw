#!/bin/bash
# the first 5 stars beyond omega = 1 again, from the committed phantom_quasi.py at 51188c4 (the code of the controls of
# record; the pilot ran from 326894f), then a field-by-field comparison with the pilot's rows 1 to 5. One process.
RAW=$HOME/Source/negative-mass-raw/I112-rpi5
cd $HOME/Source/negative-mass-i112/phase2/radial || exit 1
export OMP_NUM_THREADS=1
nice -n 10 $HOME/Source/negative-mass-venv314/bin/python phantom_quasi.py follow --out $RAW/run/rerun_final_code/rows5.jsonl --ckpt $RAW/run/rerun_final_code/ckpt.npz --max-stars 5 --max-seconds 1800 > $RAW/run/rerun_final_code/rerun.log 2>&1
echo $? > $RAW/run/rerun_final_code/rerun.rc
$HOME/Source/negative-mass-venv314/bin/python - "$RAW/run/pilot.jsonl" "$RAW/run/rerun_final_code/rows5.jsonl" > $RAW/run/rerun_final_code/compare.txt <<'PY'
import json, sys
a = [json.loads(l) for l in open(sys.argv[1])][:5]
b = [json.loads(l) for l in open(sys.argv[2])]
b = [r for r in b if not r.get("stop")][:5]
skip = {"t_solve", "rss_mb", "nsteps"}
worst = 0.0
for i, (x, y) in enumerate(zip(a, b), 1):
    d = {}
    for k in x:
        if k in skip or not isinstance(x[k], (int, float)) or isinstance(x[k], bool):
            continue
        if x[k] != y.get(k):
            d[k] = abs(x[k] - y[k]) / max(abs(x[k]), 1e-300)
    w = max(d.values(), default=0.0)
    worst = max(worst, w)
    print(f"row {i} alpha_c {x['alpha_c']:.8f} w {x['w']:.10f} ln_wI {x['ln_wI']:.4f}: fields differing {len(d)}, largest relative {w:.2e}")
print(f"rows compared {min(len(a), len(b))}, largest relative difference {worst:.2e}")
PY
