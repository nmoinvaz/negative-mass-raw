import sys,math,time,os; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm, throat_locus as tl, dn
case=(2,'g',0.5,None,1.0); h=float(sys.argv[1])
t0=time.time()
lo,hi,hist,runs=sm.tune(case,h,log=lambda r: print(r,flush=True),b0=1e-3,tol=1e-10)
print('lo hi',lo,hi,time.time()-t0)
import pickle; pickle.dump((lo,hi,hist,{k:{kk:v for kk,v in L.items() if kk in ('t','r','l','f','tau','s','v')} for k,L in runs.items()}),open(f'/tmp/dev6_h{h}.pkl','wb'))
