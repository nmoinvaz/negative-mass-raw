# Per-star relative shift of the qd star against the dd star under each qd mutation (run_03 controls).
# Run from this folder: ~/Source/negative-mass-venv314/bin/python -I star_shifts.py > star_shifts.txt
import json
from mpmath import mp, mpf
mp.dps = 70
for name in ('qdtol', 'qdpi', 'qdorder30'):
    rows = [json.loads(l) for l in open(f'controls/{name}/q1E_eps+1.jsonl') if l.strip()]
    rows = [r for r in rows if r.get('cmd') == 'qdstar']
    for q in ('M', 'N'):
        d = [mpf(r['qd'][q]) / mpf(r['dd'][q]) - 1 for r in rows]
        print(name, q, 'stars', len(d), 'min %.3e max %.3e spread over the window %.2e' % (float(min(d)), float(max(d)), float(max(d) - min(d))))
