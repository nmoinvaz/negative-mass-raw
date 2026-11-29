import pickle, time, sys
WHICH=sys.argv[1]
from eng_dev import *
def even(K):
    coef=[Fraction(0)]*(2*K+4); coef[0]=Fraction(1); coef[2]=Fraction(2,5)
    for k in range(2,K+1):
        o=2*k+2; vals=[]
        for v in (0,1):
            coef[2*k]=Fraction(v); vals.append(nser(coef,o)[o])
        coef[2*k]=-vals[0]/(vals[1]-vals[0])
    return coef
which=WHICH
if which=='even':
    t=time.time(); e=even(60); print('even60',time.time()-t, flush=True); pickle.dump(e,open('even60.pkl','wb'))
else:
    g=Fraction(which); t=time.time(); c=solve_family(1,g,60); print('g',g,time.time()-t,flush=True)
    pickle.dump(c,open(f'fam_{g.numerator}_{g.denominator}.pkl','wb'))
