import pickle, sympy as sp
out=pickle.load(open('sep0.pkl','rb'))
r,x=sp.symbols('r x'); Ys,Yps=sp.symbols('Ys Yps')
J=lambda n: sp.Symbol(n)
def comb(k, which, pert):
    # return sum_j coef_j * jet_j for chosen coefficient 0 -> Ys, 1 -> Yps
    return sum(out[k][j][which]*sp.Symbol(j) for j in out[k] )
# E_tt etc
E={}
E['tt']=comb('tt',0,None); E['tr']=comb('tr',0,None); E['rr']=comb('rr',0,None)
E['tx']=comb('tx',1,None); E['rx']=comb('rx',1,None)
E['KGp']=comb('KGp',0,None); E['KGq']=comb('KGq',0,None)
# angular: (1-x^2) E_xx +- E_pp/(1-x^2)
def full(k):
    # k-> expression with Ys,Yps
    return sum((out[k][j][0]*Ys+out[k][j][1]*Yps)*sp.Symbol(j) for j in out[k])
Exx=full('xx'); Epp=full('pp')
S=sp.expand(sp.cancel(sp.together((1-x**2)*Exx+Epp/(1-x**2))))
Dd=sp.expand(sp.cancel(sp.together((1-x**2)*Exx-Epp/(1-x**2))))
print('trace has x:',S.has(x),' diff has x:',Dd.has(x))
E['trace']=sp.expand(S.coeff(Ys)/2)
print('trace Yps coef:',sp.simplify(S.coeff(Yps)))
cdY=sp.cancel(Dd.coeff(Yps)/x)   # coefficient of x*Yps
E['tf']=sp.expand(cdY/2)
print('tf Ys coef + LL/2 * cdY check:', sp.simplify(Dd.coeff(Ys)+sp.Symbol('LL')/2*cdY))
for k,v in E.items():
    v=sp.expand(v)
    print(k, [str(a) for a in sorted(v.free_symbols,key=str) if '_' in str(a) and str(a)[0] in 'HKpq'])
    if k=='tf': print('   tf =',sp.factor(v))
pickle.dump(E,open('sep1.pkl','wb'))
