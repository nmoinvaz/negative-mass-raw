import sys, time
keys = sys.argv[1:]
dps = 40
sys.argv=['x']
sys.path.insert(0,'/Users/nathan/Source/negative-mass-i475/notes/wormhole_largeD')
import omega7_weight8_review as R
R.load_table()
import mpmath as mp
for k in keys:
    t0=time.time()
    cA,cB,z=R.entry_forms(k)
    mp.mp.dps=dps
    q=R.quad_entry(k,dps)
    d=abs(q-R.cnum(cA,8))
    print(k,mp.nstr(d,3),mp.nstr(q,25),'%.1fs'%(time.time()-t0),flush=True)
