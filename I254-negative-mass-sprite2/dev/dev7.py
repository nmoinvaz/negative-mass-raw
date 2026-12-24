import sys,math,pickle; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm
h=sys.argv[1]; T=float(sys.argv[2])
lo,hi,hist,runs=pickle.load(open(f'/tmp/dev6_h{h}.pkl','rb'))
# last pair: lo and hi
La,Lb=runs[lo],runs[hi]
s,tau,dr=sm.pair_series(La,Lb)
print(len(tau),tau[0],tau[-1])
# local slope with +-0.5 window
for t0 in np.arange(2,tau[-1]-0.4,0.5):
    m=(abs(tau-t0)<=0.5)&(np.abs(dr)>0)
    if m.sum()<5: continue
    sl=np.polyfit(tau[m],np.log(np.abs(dr[m])),1)[0]
    i=np.searchsorted(tau,t0)
    print(round(t0,2),'1/lam',round(1/sl,5),'|dr|',dr[i], 'rmin',La['r'][np.searchsorted(La['s'],s[i])],'T r_th', T)
