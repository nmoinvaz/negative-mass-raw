import sympy as sp, sys
from sym_dev import ricci, t, l, eps
n=int(sys.argv[1])
out,(N,L,Y,r0)=ricci(n)
R,w=sp.symbols('R w',positive=True)
g=sp.Function('g')(l); c=sp.Function('c')(t)
def rules(e):
    d3=sp.diff(r0,l,3); d2=sp.diff(r0,l,2)
    e=e.subs(d3,(n-1)*(1-2*n)*r0**(-2*n)*sp.diff(r0,l)).subs(d2,(n-1)*r0**(1-2*n))
    return e.subs(sp.diff(r0,l),w).subs(r0,R)
Ls=sp.diff(Y,l)/sp.diff(r0,l)+g
Ns=Ls-n*Y/r0+c
def sub(e):
    return sp.simplify(e.subs({L:Ls,N:Ns}).doit())
ab=sub(out['ab'][1]); tt=sub(out['tt'][1]); ll=sub(out['ll'][1]); tl=sub(out['tl'][1])
print('tl',sp.simplify(rules(tl)))
def red(e):
    e=sp.together(rules(e)); num,den=sp.fraction(e)
    num=sp.expand(num)
    num=sp.rem(sp.Poly(num,w),sp.Poly(w**2-(1-R**(-2*(n-1))),w)).as_expr()
    return sp.simplify(num)/den
print('tt',red(tt)); print('ll',red(ll))
# ab: solve for Y_tt
Ytt=sp.diff(Y,t,2)
eq=sp.expand(ab*r0)  # coefficient of Ytt should be 1
cf=sp.simplify(eq.coeff(Ytt)); print('coef Ytt',cf)
rest=sp.expand(eq-Ytt*cf)
# Y_tt = -rest/cf ; D Y = Y'' - p Y' + q Y + gterm
Y2=sp.diff(Y,l,2);Y1=sp.diff(Y,l)
rest=sp.expand(rest)
a2=rest.coeff(Y2); a1=rest.coeff(Y1); a0=rest.subs({Y2:0,Y1:0}).coeff(Y)
gt=sp.expand(rest.subs({Y2:0,Y1:0,Y:0}))
print('Y2 coef',red(a2)); 
p_mine=red(a1); q_mine=red(a0)
print('p_mine = -a1 ->',sp.simplify(-p_mine) if False else p_mine)
print('q_mine ->',q_mine); print('gterm',red(gt))
# note's p,q
rp=(n-1)*R**(1-2*n)
p_note=2*rp/w+n*w/R; q_note=n*w**2/R**2+rp/R
# D Y = Y'' - pY' + qY and Ytt = DY + gt' => rest = -(Y''-pY'+qY)+... => a1 = +p, a0=-q (if cf=1)
print('check p:',red(a1-p_note*1) if False else sp.simplify(red(sp.together(a1 - p_note)) ))
print('check q:', sp.simplify(red(sp.together(-a0 - q_note))))
