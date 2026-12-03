import pickle, sympy as sp
d=pickle.load(open('eqs.pkl','rb')); eqs=d['eqs']
Ys,Yps=sp.symbols('Ys Yps'); x=sp.Symbol('x')
for k,v in eqs.items():
    v=sp.expand(v)
    cY=sp.simplify(v.coeff(Ys)); cYp=sp.simplify(v.coeff(Yps))
    print(k, 'has x in cY:', cY.has(x), ' cYp has x:', cYp.has(x), ' nterms', len(v.args))
    print('   cY  =', sp.factor(cY) if len(str(cY))<400 else '...')
    print('   cYp =', sp.factor(cYp) if len(str(cYp))<400 else '...')
