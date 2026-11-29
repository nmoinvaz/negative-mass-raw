import sys, time, importlib.util, os
sys.argv=[sys.argv[0]]
HERE="/home/nathan/Source/negative-mass-i477/notes/warp"
spec=importlib.util.spec_from_file_location("e376",os.path.join(HERE,"conical_closure_eta0_ind.py"))
e=importlib.util.module_from_spec(spec); sys.modules["e376"]=e; spec.loader.exec_module(e)
cci=e.cci
import sympy as sp
from sympy.polys.fields import field
from sympy import QQ
KTOP=int(os.environ.get("KTOP","8"))
names=["F","C"]+["T%d"%j for j in range(2,KTOP+1)]
KF2,*gens=field(",".join(names),QQ)
cci.KF=KF2
e.Z=cci.Ser({(1,0):cci.kf(1)},cci.INF)
Ser,kf=cci.Ser,cci.kf
Fg,Cg=gens[0],gens[1]; T={j:gens[j] for j in range(2,KTOP+1)}
tailidx={gens[i]:names[i] for i in range(len(names))}
def jets_field(f,g,K):
    a={0:f,1:g}
    for j in range(K-1):
        vals=[]
        for trial in (0,1,2):
            c={n:a[n] for n in range(j+2)}; c[j+2]=kf(trial)
            S=e.n_ser(Ser({(n,0):v for n,v in c.items()},j+3))
            vals.append(S.c.get((j,0),kf(0)))
        slope=vals[1]-vals[0]
        assert vals[2]-vals[1]==slope
        a[j+2]=-vals[0]/slope
    return a
def tails_in(x):
    s=set()
    if x is None: return s
    ex=x.as_expr()
    return {str(t) for t in ex.free_symbols if str(t).startswith("T")}
def run(f,g,m,K,atrue):
    a=dict(atrue)
    for j in range(m+1,K+1): a[j]=T[j]
    G=Ser({(n,0):a[n] for n in range(K+1)},K+1)
    en,ur=e.eval_block_eta(G)
    kb,ks,Delta,sq=e.pair_eta(en,ur)
    return e.frob(kb),e.frob(ks)
pt=sys.argv[1] if len(sys.argv)>1 else "num"
for label,(f,g) in {"(2,1)":(kf(2),kf(1)),"sym":(Fg,Cg)}.items():
    if label=="sym" and os.environ.get("SYM")!="1": continue
    atrue=jets_field(f,g,KTOP)
    Op0=None
    for m in range(KTOP,0,-1):
        t0=time.time()
        Om,Op=run(f,g,m,KTOP,atrue)
        if m==KTOP: Om0,Op0=Om,Op
        row=[]
        for n in range(3,8):
            c=Op.c.get((n,0)); c0=Op0.c.get((n,0))
            row.append((n,sorted(tails_in(c)),(c==c0) if n<Op.prec and n<Op0.prec else None))
        rowm=[]
        for n in range(-1,3):
            c=Om.c.get((n,0)); c0=Om0.c.get((n,0))
            rowm.append((n,sorted(tails_in(c)),(c==c0) if n<Om.prec and n<Om0.prec else None))
        print(label,"m",m,"Op val",Op.val,"prec",Op.prec,"| Om val",Om.val,"prec",Om.prec,"%.1fs"%(time.time()-t0))
        print("   Op",[(n,len(t) and t,eq) for n,t,eq in row])
        print("   Om",[(n,len(t) and t,eq) for n,t,eq in rowm])
        sys.stdout.flush()
