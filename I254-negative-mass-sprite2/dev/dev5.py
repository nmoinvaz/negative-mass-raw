import sys,math,time; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm, throat_locus as tl, dn
SQ2=math.sqrt(2)
def run(case,h,A,T=30.0,**kw):
    m=sm.make_member(case); n=case[0]
    smax=int(T*SQ2/h); d=sm.member_rays(m,smax,h,A=A)
    L=tl.sweep(d,smax=smax,stop=True,col_levels=tl.LEVELS['col'],exp_levels=tl.LEVELS['exp'],**kw)
    tl.locus_series(L); return L,tl.record(L)
case=(2,'g',0.5,None,1.0)
for A in (0.0,1e-4,-1e-4,1e-3,-1e-3,1e-2,-1e-2):
    t0=time.time(); L,rec=run(case,0.02,A)
    print(A,rec['fate_loc'],rec['loc'],rec['fate40'],round(time.time()-t0,1),flush=True)
