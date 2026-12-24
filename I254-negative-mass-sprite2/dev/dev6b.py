import sys,math,time,os,pickle; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm
name=sys.argv[1]; h=float(sys.argv[2])
case=sm.CRIT['cases'][name]
t0=time.time()
lo,hi,hist,runs=sm.tune(case,h,log=lambda r: print(r,flush=True),b0=1e-3,tol=1e-10)
print('lo hi',lo,hi,time.time()-t0)
pickle.dump((lo,hi,hist,{k:{kk:v for kk,v in L.items() if kk in ('t','r','l','f','tau','s','v')} for k,L in runs.items()}),open(f'/tmp/dev6_{name}_h{h}.pkl','wb'))
