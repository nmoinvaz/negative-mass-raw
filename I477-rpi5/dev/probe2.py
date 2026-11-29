import sys, time, importlib.util, os
sys.argv=[sys.argv[0]]
HERE="/home/nathan/Source/negative-mass-i477/notes/warp"
spec=importlib.util.spec_from_file_location("e376",os.path.join(HERE,"conical_closure_eta0_ind.py"))
e=importlib.util.module_from_spec(spec); sys.modules["e376"]=e; spec.loader.exec_module(e)
cci=e.cci
import sympy as sp
R_=sp.Rational
Ser,kf=e.Ser,e.kf
def run_tail(f,g,m,K,tails):
    a,sl=e.taylor_jets(f,g,K)
    for j,s in tails.items(): a[j]=cci.kfe(s)
    G=Ser({(n,0):a[n] for n in range(K+1)},K+1)
    en,ur=e.eval_block_eta(G)
    kb,ks,Delta,sq=e.pair_eta(en,ur)
    Om,Op=e.frob(kb),e.frob(ks)
    return Om,Op
f,g=R_(2),R_(1)
a,_=e.taylor_jets(f,g,8)
print("a:",[str(e.rat(a[n])) for n in range(9)])
for m,tails in ((3,{4:"F"}),(2,{3:"F",4:"C"}),(1,{2:"F",3:"C",4:"B"})):
    t0=time.time()
    try:
        Om,Op=run_tail(f,g,m,4,tails)
        print("m",m,"Op prec",Op.prec,"val",Op.val,"eta^3:",Op.c.get((3,0)), "(%.1fs)"%(time.time()-t0))
        print("  Om prec",Om.prec,"val",Om.val,Om.c.get((-1,0)), Om.c.get((0,0)))
    except AssertionError as ex:
        print("m",m,"assert",ex)
