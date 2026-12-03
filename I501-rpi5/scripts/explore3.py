import pickle, sympy as sp, time
d=pickle.load(open('eqs.pkl','rb')); eqs=d['eqs']
r,x=sp.symbols('r x')
Ys,Yps=sp.symbols('Ys Yps')
names=['A','B','f','H0','H1','H2','K','p','q']
F={n:sp.Function(n)(r) for n in names}
sub={}
for n in names:
    for k in range(4,0,-1):
        sub[sp.diff(F[n],r,k)]=sp.Symbol(n+'_'+str(k))
subs0={F[n]:sp.Symbol(n+'_0') for n in names}
def tosym(z): return z.subs(sub).subs(subs0)
pert=[n+'_'+str(k) for n in ['H0','H1','H2','K','p','q'] for k in range(0,3)]
out={}
t0=time.time()
for k,v in eqs.items():
    z=tosym(sp.expand(v))
    res={}
    for j in pert:
        sj=sp.Symbol(j)
        c=z.coeff(sj)
        if c==0: continue
        c1=sp.cancel(sp.together(c.coeff(Ys))) ; c2=sp.cancel(sp.together(c.coeff(Yps)))
        res[j]=(c1,c2)
    # print x dependence summary
    xs1=[j for j,(a,b) in res.items() if a.has(x)]; xs2=[j for j,(a,b) in res.items() if b.has(x)]
    print(k,'x-dep in Ys-coef of',xs1,' x-dep in Yps-coef of',xs2, ' time %.0f'%(time.time()-t0), flush=True)
    out[k]=res
pickle.dump(out,open('sep0.pkl','wb'))
# show x dependence for xx and pp
for k in ('xx','pp','tx','rx','tt'):
    for j,(a,b) in out[k].items():
        if a.has(x) or b.has(x):
            print(k,j,'Ys:',sp.factor(a) if len(str(a))<300 else '...','| Yps:',sp.factor(b) if len(str(b))<300 else '...')
            break
