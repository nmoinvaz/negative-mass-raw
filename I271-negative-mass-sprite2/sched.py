#!/home/sprite/venv/bin/python
"""4-slot scheduler for the cells' realizations (amendment A1): jobs in the declared order; a job starts only if its estimated end is before the cut-off"""
import subprocess, time, os, datetime, sys
R = "/home/sprite/out271/raw/I271-negative-mass-sprite2"
EST = {(5, "base"): 250, (5, "phi"): 350, (5, "tol"): 1080, (6, "base"): 520, (6, "phi"): 730, (6, "tol"): 2240}
G = {5: 6000, 6: 12000}
CUT = datetime.datetime(2026, 12, 24, 6, 40, tzinfo=datetime.timezone.utc).timestamp()
jobs = [(6, "tol", e) for e in (1, 2, 3)] + [(6, "phi", e) for e in range(4)] + [(6, "base", e) for e in (1, 2, 3)] + [(5, "phi", e) for e in range(8)] \
    + [(5, "base", e) for e in range(1, 8)] + [(5, "tol", e) for e in (1, 2, 3)] + [(6, v, 4) for v in ("tol", "base", "phi")] + [(5, "tol", e) for e in (4, 5, 6, 7)]
for e in range(5, 8):
    jobs += [(6, v, e) for v in ("tol", "base", "phi")]
def out(l, n, e): return f"{R}/jsonl/floor_l{l}_g{G[l]}_{n}_e{e}.jsonl"
def pilot_running(): return not os.path.exists(f"{R}/jsonl/floor_l6_g12000_tol_e0.jsonl")
run = []
log = open(f"{R}/sched.log", "a")
def say(m): print(time.strftime("%H:%M:%S", time.gmtime()), m, file=log, flush=True)
jobs = [j for j in jobs if not os.path.exists(out(j[0], j[1], j[2]))]
while jobs or run:
    run = [(p, j) for p, j in run if p.poll() is None]
    lim = 4 - (1 if pilot_running() else 0)
    while jobs and len(run) < lim:
        pick = next((j for j in jobs if time.time() + EST[(j[0], j[1])] <= CUT), None)
        if pick is None:
            say("no job fits before the cut-off: " + str(len(jobs)) + " not started"); jobs = []; break
        jobs.remove(pick)
        l, n, e = pick
        cmd = f"nice -n 10 /home/sprite/venv/bin/python taylor_drift.py floor-run --out-dir={R}/jsonl --steps={R}/crate_star_steps.jsonl --jtable={R}/crate_jtable_l{l}.jsonl --l={l} --gamma={G[l]} --name={n} --extra-chunks={e} --max-seconds=2700 > {R}/run_floor_{l}_{G[l]}_{n}_e{e}.log 2>&1"
        p = subprocess.Popen(cmd, shell=True, cwd="/home/sprite/w271/phase2/nonradial", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1"))
        run.append((p, pick)); say(f"start {pick}")
    time.sleep(5)
say("done")
