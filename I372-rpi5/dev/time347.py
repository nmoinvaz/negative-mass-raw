import sys, time, os
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i372/notes/warp"))
argv = sys.argv; sys.argv = [argv[0]]
t0 = time.time()
import conical_closure_ind as ci
ci.MUT = None; ci.ONLY = None
print("import", time.time() - t0, flush=True)
t1 = time.time()
bp = ci.block_polys()
print("block_polys", time.time() - t1, {k: len(v.terms()) for k, v in bp.items()}, flush=True)
t1 = time.time()
r = ci.obstruction_ser(8)
print("obstruction_ser(8)", time.time() - t1, "Op prec", r["Op"].prec, "Om prec", r["Om"].prec, "val", r["Op"].val, r["Om"].val, flush=True)
import pickle
pickle.dump({k: {kk: str(vv.as_expr()) for kk, vv in r[k].c.items()} for k in ("Op", "Om")}, open("O8.pkl", "wb"))
print({k: sorted(r[k].c)[:20] for k in ("Op",)})
