import sys, time, numpy as np
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
c=float(sys.argv[1]); rb=float(sys.argv[2]); tchk=float(sys.argv[3]); m0=int(sys.argv[4])
res=[]
for k in range(3):
    m=m0*2**k
    g=em.Geom(c,rb,m); h=g.h
    N=int(round(tchk*1.0/h*1.0)) + 5   # rows needed ~ t*sqrt2/(2h)... generous
    J=int(tchk*np.sqrt(2)/(2*h)*1.0)+2
    N=J+2
    t0=time.time()
    e=em.static_error(g,N,J)
    print(f'c={c} rho_b={rb} m={m} h={h:.6f} lb={g.lb:.6f} N={N} err(r,f,phi)={e} t={time.time()-t0:.1f}s',flush=True)
    res.append(e)
for k in range(2):
    print('ratios',res[k]/res[k+1])
