import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
g,t,Y=em.run_untuned(3.0,-3.0,2048,3.0,Ylimit=1.0)
print('c=3 strip, rho_b=-3, m=2048, h=%.5f, 2|l_b|=%.3f (first reflection reaches the observer after this)'%(g.h,2*abs(g.lb)))
prev=None
for tt in np.arange(0.3,3.01,0.1):
    k=np.argmin(abs(t-tt)); 
    r='' if prev is None or Y[k]*prev[1]<=0 else ' local rate %.2f'%(math.log(abs(Y[k]/prev[1]))/(t[k]-prev[0]))
    print(' t=%.2f Y=%+.3e%s'%(t[k],Y[k],r)); prev=(t[k],Y[k])
