import mpmath as mp
mp.mp.dps=30
W0=mp.mpc('-4.2347','0.3743')
def lam(a,nu,W=W0):
    f=lambda z: mp.sqrt(z)*mp.besselk(nu,W*z)
    return mp.diff(f,a)/f(a)
for nu in (1.7,1.0,2.3):
    print('nu',nu)
    prev=None
    for k in range(1,80):
        a=mp.mpf(k)/40
        v=lam(a,nu)
        print('  a=%.3f lam=%s'%(a,mp.nstr(v,6))) if k%4==0 else None
        if prev is not None and (prev.imag*v.imag<0): print('  sign change Im lam near a=',a)
        prev=v
