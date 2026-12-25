import json, subprocess, os
BIN = os.path.expanduser("~/w204/notes/warp/conical_global/target/release/offgrid")
ENV = dict(os.environ, OMP_NUM_THREADS="1", RAYON_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
def run(fi, c, prec="dd", muts=("deep=1e-12",), extra=()):
    cmd = ["nice", "-n", "10", BIN, "scan", "--prec", prec, "--mode", "conserve", "--fi", repr(fi), "--c", repr(c)]
    cmd += list(extra) + [f"--mutate={m}" for m in muts]
    p = subprocess.run(cmd, capture_output=True, text=True, env=ENV)
    if p.returncode != 0:
        raise RuntimeError(p.stderr[-400:])
    return [json.loads(l) for l in p.stdout.splitlines() if l.strip()]
def show(r):
    e = r.get("est")
    return (r["class"], r["kind"], r["xstar"], r["bar"], r["steps"], r["x_last"], e and (round(e["r"], 25), round(e["alpha"], 4), e["field"]), r["deep"]["stop"] if r.get("deep") else None)
