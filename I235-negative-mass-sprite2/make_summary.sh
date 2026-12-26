#!/bin/bash
# summary.txt and checks.txt from the files of this folder; run from here
cd ~/out235/raw/I235-negative-mass-sprite2
export PYTHONDONTWRITEBYTECODE=1
./run_checks.sh
{
python3 summarize235.py
echo
echo "== theta_0 at the same point and ds under several floors (dev_06_theta.jsonl, arcdiag=2)"
python3 theta_table.py dev_06_theta.jsonl; echo "theta_table exit $?"
echo
echo "== the predictor error's shares in the scaled norm, mean over accepted steps (arcdiag=1)"
python3 - <<'PY'
import json
for f in ["dev_05_default_diag", "dev_04_logp_default", "dev_04_logp_f1e-2"]:
    sh, n, top = {}, 0, []
    for l in open(f + ".jsonl"):
        if l.startswith('{"cmd":"arc_err_shares"'):
            for s in json.loads(l)["steps"]:
                n += 1
                top.append(s["top_share"])
                for k, v in s["shares"].items():
                    sh[k] = sh.get(k, 0) + v
    print(f"{f}: {n} steps, mean shares " + ", ".join(f"{k} {v / n:.3f}" for k, v in sorted(sh.items()) if v / n > 0.005) + f"; largest single unknown's share: median {sorted(top)[len(top) // 2]:.3f}, max {max(top):.3f}")
PY
echo
echo "== runs: command, exit code"
for s in run_01_pilot dev_01_floor1e-30 dev_01_floor1e-12 dev_01_floor1e-6 dev_03_floor1e-3 dev_03_floor1e-2 dev_03_floor1e-1 dev_04_logp dev_05_default_diag dev_06_theta ctl_arcnorm_full queue_02 queue_03 queue_04 queue_05; do
  [ -f $s.sh ] && { echo "-- $s.sh (rc: $(cat $s.rc 2>/dev/null || echo -))"; grep -E 'tr\.[a-z.]+native' $s.sh | sed 's/^ *//' | cut -c1-330; }
done
for f in plant_toy1 plant_toy2 plant_toy1_plant_skew plant_toy1_plant_nofloor plant_toy2_plant_skew plant_toy2_plant_nofloor plant_toy1_logp plant_toy2_logp; do :; done
echo "-- planted: plant_mut.rc"; cat plant_mut.rc
for f in plant_toy1 plant_toy2; do echo "$f.rc: $(cat $f.rc)"; done
} > summary.txt 2>&1
