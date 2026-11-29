import sys, time, importlib.util, os
sys.argv=[sys.argv[0]]
HERE="/home/nathan/Source/negative-mass-i477/notes/warp"
spec=importlib.util.spec_from_file_location("e376",os.path.join(HERE,"conical_closure_eta0_ind.py"))
e=importlib.util.module_from_spec(spec); sys.modules["e376"]=e; spec.loader.exec_module(e)
import sympy as sp
R_=sp.Rational
f,g=R_(2),R_(1)
for K in range(2,9):
    t0=time.time()
    try:
        r=e.run_point(f,g,K)
        print(K, "Op prec",r["Op"].prec,"val",r["Op"].val, "Om prec", r["Om"].prec, "time %.1f"%(time.time()-t0), "lead", e.coef(r["Op"],3) if r["Op"].prec>3 else None, flush=True)
    except AssertionError as ex:
        print(K,"assert",ex, flush=True)
