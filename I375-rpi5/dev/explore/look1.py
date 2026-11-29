import time
from eng_dev import *
def even(K):
    coef=[Fraction(0)]*(2*K+4); coef[0]=Fraction(1); coef[2]=Fraction(2,5)
    for k in range(2,K+1):
        o=2*k+2; vals=[]
        for v in (0,1):
            coef[2*k]=Fraction(v); vals.append(nser(coef,o)[o])
        coef[2*k]=-vals[0]/(vals[1]-vals[0])
    return coef
if __name__=="__main__":
  pass
t=time.time(); e=even(30); print('even',time.time()-t)
print(e[:8:2], float(e[60]))
r=[float(e[2*k]/e[2*k-2]) for k in range(1,31)]
print('even ratios', [round(x,4) for x in r])
import pickle; pickle.dump(e,open('even.pkl','wb'))
for g in (Fraction(1,2),Fraction(1),Fraction(2)):
    t=time.time(); c=solve_family(1,g,60); print('g',g,time.time()-t)
    r=[float(c[k]/c[k-1]) for k in range(2,61)]
    print([round(x,4) for x in r[-20:]])
    print('signs', ''.join('+' if x>0 else '-' for x in r))
    pickle.dump(c,open(f'fam_{g.numerator}_{g.denominator}.pkl','wb'))
