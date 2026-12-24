import sys,math,pickle; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm
f=sys.argv[1]
lo,hi,hist,runs=pickle.load(open(f,'rb'))
R=[]
for h_ in hist:
    L=runs[h_['A']]; R.append(dict(A=h_['A'],fate=h_['fate'],**{k:L[k] for k in ('t','r','l','f','tau','s','v')}))
for lo_,hi_,Ra,Rb in sm.brackets(R):
    w=hi_-lo_
    if not (1e-10*0.999<=w<=1e-8*1.001): continue
    e,lam,se,n,win=sm.efold_of_pair(Ra,Rb)
    print('%.2e'%w, round(e,6), n, 'win',[round(x,2) for x in win])
