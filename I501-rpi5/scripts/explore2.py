import pickle, sympy as sp, time
d=pickle.load(open('eqs.pkl','rb')); eqs=d['eqs']
r,x=sp.symbols('r x')
Ys,Yps=sp.symbols('Ys Yps')
# jet symbols
names=['A','B','f','H0','H1','H2','K','p','q']
F={n:sp.Function(n)(r) for n in names}
jets={}
sub={}
for n in names:
    for k in range(4,0,-1):
        sy=sp.Symbol(n+'_'+str(k)); jets[(n,k)]=sy; sub[sp.diff(F[n],r,k)]=sy
subs0={F[n]:sp.Symbol(n+'_0') for n in names}
def tosym(z):
    z=z.subs(sub)       # high derivatives first
    return z.subs(subs0)
t0=time.time()
for k,v in eqs.items():
    z=tosym(sp.expand(v))
    cY=z.coeff(Ys); cYp=z.coeff(Yps)
    rest=sp.expand(z-cY*Ys-cYp*Yps)
    used=sorted([str(sy) for sy in z.free_symbols if '_' in str(sy)])
    print(k,'terms',len(z.args),'| x in cY',cY.has(x),'x in cYp',cYp.has(x),'rest0',rest==0)
    print('   jets:',used, flush=True)
