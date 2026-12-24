import sys, time
sys.path.insert(0, '.')
import numpy as np
import background as B
from polar_solver import PolarProblem
T=time.time()
w=0.7603
st60=B.solve_star(w,-1); st90=B.solve_star(w,-1,guess=st60,R=90.0)
print('build',time.time()-T)
V={'base':(st60,{}),'rtol':(st60,dict(rtol=1e-12)),'phi':(st60,dict(phi_cut=1e-12)),'R90':(st90,{}),'r0':(st60,dict(r0=3e-3))}
for k,(st,kw) in V.items():
    p=PolarProblem(st,2,**kw); print(k, repr(p.rm), 'r0',p.r0, 'R', st.R)
print('total',time.time()-T)
