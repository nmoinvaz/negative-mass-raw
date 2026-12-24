import sys, time, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em
c=float(sys.argv[1]); rb=float(sys.argv[2]); tchk=float(sys.argv[3]); m0=int(sys.argv[4]); nk=int(sys.argv[5])
res=[]
for k in range(nk):
    m=m0*2**k
    g=em.Geom(c,rb,m); h=g.h
    J=int(tchk*math.sqrt(2)/(2*h))+2; N=J+m+3
    t0=time.time()
    e=em.static_error(g,N,J)
    print(f'm={m} h={h:.5f} lb={g.lb:.4f} N={N} J={J} err={e} {time.time()-t0:.1f}s',flush=True)
    res.append(e)
for k in range(nk-1): print('ratio',res[k]/res[k+1])
