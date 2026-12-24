import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe'); sys.path.insert(0,'/home/sprite/w244/notes/wormhole_evolution')
import evolve as ev, evolve_potential as ep
c=float(sys.argv[1]); h=float(sys.argv[2]); X=float(sys.argv[3])
mem=ep.Member(c); N=int(round(X/h))
d=ev.member_rays(mem,1.0,N,h); st=ev.Static(mem,1.0,N,h); par=ev.params(mem)
r=ev.evolve_dep(d,par,st,Y0=0.05,stop=True,record=True)
rec=r['rec']; t=rec['t']; Y=rec['Y']
print('c',c,'h',h,'dep',r['dep'])
nxt=0.5
for tt,yy in zip(t,Y):
    if tt>=nxt and np.isfinite(yy): print(f" t={tt:.2f} Y={yy:+.3e}"); nxt+=0.2
