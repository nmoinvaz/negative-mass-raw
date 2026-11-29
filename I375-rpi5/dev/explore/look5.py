import pickle, numpy as np
from fractions import Fraction
def ratios(c): return [float(c[k]/c[k-1]) if c[k-1]!=0 else float('nan') for k in range(1,len(c))]
for name in ('fam_1_10','fam_1_4','fam_1_2','fam_1_1'):
    c=pickle.load(open(name+'.pkl','rb'))[:61]
    r=ratios(c)
    print(name,'a2,a3',c[2],c[3])
    print('  signs',''.join('+' if x>0 else '-' for x in r))
    print('  last ratios',[round(x,3) for x in r[-10:]])
e=pickle.load(open('even60.pkl','rb'))
z=[e[2*k] for k in range(61)]
r=ratios(z)
print('even60 ratios in z', [round(x,4) for x in r[-30:]])
print('signs',''.join('+' if x>0 else '-' for x in r))
