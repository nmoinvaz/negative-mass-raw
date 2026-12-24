# family b on stored development columns: the scan of commit a078395 against the exact test of the script in the worktree
import ast, subprocess, sys, time
import numpy as np
raw = "/home/nathan/Source/negative-mass-raw/I241-rpi5"
wt = "/home/nathan/Source/negative-mass-i241"
sys.argv = ["x", "--raw=" + raw]
sys.path.insert(0, wt + "/notes/black_universe")
import evolve_endstate as es

old = subprocess.run(["git", "-C", wt, "show", "a078395:notes/black_universe/evolve_endstate.py"], capture_output=True, text=True, check=True).stdout
ns = dict(es.__dict__)
for node in ast.parse(old).body:
    if isinstance(node, ast.FunctionDef) and node.name in ("m_b", "rel", "fit_b"):
        exec(compile(ast.Module([node], []), "a078395", "exec"), ns)

print("script", es.hashlib.sha256(open(es.__file__, "rb").read()).hexdigest()[:12])
for name in ["c-1.5_h0.01_dA0.0001_deg3", "c-1_h0.01_dA0.0001_deg3"]:
    out = dict(np.load(f"{raw}/cols/{name}.npz"))
    mem = es.ep.Member(float(name.split("_")[0][1:]))
    for x, col in zip(es.SLICES, es.columns(out, es.SLICES)):
        do, bo = ns["fit_b"](mem, col)
        t0 = time.time()
        d, b = es.fit_b(mem, col)
        y = 2 * col.M / col.r
        print(f"{name} x+ = {x:g}: cells {len(col.r)}, min r {col.r.min():.4g}, 2M/r in [{y.min():.3g}, {y.max():.3g}]; "
              f"scan d = {do:.6g} at b = {bo:.6g}; exact d = {d:.6g} at b = {b:.6g} ({time.time() - t0:.0f} s)", flush=True)
