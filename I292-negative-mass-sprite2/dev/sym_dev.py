import sympy as sp, sys, time
t,l,eps=sp.symbols('t l epsilon')
def ricci(n):
    th=sp.symbols('th1:%d'%(n+1))
    N=sp.Function('N')(t,l); L=sp.Function('L')(t,l); Y=sp.Function('Y')(t,l); r0=sp.Function('r0')(l)
    rho=r0+eps*Y
    coords=[t,l]+list(th)
    gd=[-sp.exp(2*eps*N), sp.exp(2*eps*L)]
    s=1
    for i in range(n):
        gd.append(rho**2*s)
        s=s*sp.sin(th[i])**2
    g=sp.diag(*gd); gi=sp.diag(*[1/x for x in gd])
    D=len(coords)
    Gam=[[[sum(gi[a,d]*(sp.diff(g[d,b],coords[c])+sp.diff(g[d,c],coords[b])-sp.diff(g[b,c],coords[d])) for d in range(D))/2 for c in range(D)] for b in range(D)] for a in range(D)]
    def Ric(b,c):
        e=0
        for a in range(D):
            e+=sp.diff(Gam[a][b][c],coords[a])-sp.diff(Gam[a][b][a],coords[c])
            for d in range(D):
                e+=Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a]
        return e
    out={}
    for name,(b,c) in {'tt':(0,0),'tl':(0,1),'ll':(1,1),'ab':(2,2)}.items():
        e=Ric(b,c)
        e0=e.subs(eps,0); e1=sp.diff(e,eps).subs(eps,0)
        if name=='ab': 
            e0=e0/gd[2].subs(eps,0)*1; e1=None
            # angular: R_22 = rho^2 * f ; linearize f=R_22/rho^2 => keep R22 and rho
            f=sp.simplify(e/ (rho**2))
            e0=f.subs(eps,0); e1=sp.diff(f,eps).subs(eps,0)
        out[name]=(sp.simplify(e0),sp.simplify(e1))
    return out,(N,L,Y,r0)
if __name__=='__main__':
    n=int(sys.argv[1]); t0=time.time()
    out,fs=ricci(n)
    for k,v in out.items(): print(k,'bg:',v[0]); print(k,'lin:',v[1])
    print(time.time()-t0)
