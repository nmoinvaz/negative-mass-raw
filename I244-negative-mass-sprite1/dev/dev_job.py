import sys, numpy as np, math, time, json
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev
c=float(sys.argv[1]); rb=float(sys.argv[2]); m=int(sys.argv[3]); Yext=float(sys.argv[4]); Yb=float(sys.argv[5]); Tmax=float(sys.argv[6])
g=em.Geom(c,rb,m); h=g.h; par=ev.params(g.mem)
Nf=int(Tmax/(math.sqrt(2)*h))+4
t0=time.time()
dR,dL,info=em.extract_mode(g,par,Nf+int(5.0/(math.sqrt(2)*h)),Y_ext=Yext,tmin=2.0)
print('h',h,'extract t_s',info['t_s'],'js',info['js'],'Yc',info['Yc'],'maxd_R',info['maxd_R'],'maxd_L',info['maxd_L'],'dL_end',info['dL_end'],time.time()-t0,flush=True)
run=em.family_run(g,par,Nf,dR,dL,Yb)
# bisect sign at Y_b
br=1e-3
lo,hi,fl,k=ev.bisect(run,-br,br,1e-14)
print('A*',0.5*(lo+hi),'bisect runs',k,time.time()-t0,flush=True)
ps=0.5*(lo+hi)
J=Nf-2
Yref=em.reference_Y(g,par,Nf,dR,dL,ps,J)
print('ref Y max over rows',np.abs(Yref).max(),'at t=',(2*np.argmax(np.abs(Yref))+1)*h/math.sqrt(2), 'len',len(Yref))
tt=(2*np.arange(len(Yref))+1)*h/math.sqrt(2)
for t in (1,2,3,4,5,6,7,8,9,10,11,12,13): 
    k=np.argmin(abs(tt-t)); 
    if k<len(Yref): print(' ref t=%.1f Y=%+.2e'%(tt[k],Yref[k]))
run2=em.family_run(g,par,Nf,dR,dL,2e-5,Yref=Yref)
for e in np.arange(5,12.1,0.5):
    out=[]
    for s_ in (-1,1):
        r=run2(ps+s_*10.0**(-e)); out.append((r['fate'],r['T']))
    print('e=%.1f'%e,out,flush=True)
