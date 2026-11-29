import sys,glob,pickle
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/nathan/Source/negative-mass-i375/notes/warp')
import conical_series_radius as m
SP='/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/a3173413-0d65-48f1-a69c-3ae631b1d937/scratchpad/'
for nm in ('1_2','2'):
    f=[p for p in glob.glob(SP+f'cache/series_{nm}_60_*.pkl')][0]
    c=pickle.load(open(f,'rb'))[0]
    b=m.pade_estimate(c,ns=(22,23,24,25,26),dps=300)['est']
    for dps in (30,35,40,45,50):
        try:
            a=m.pade_estimate(c,ns=(22,23,24,25,26),dps=dps)['est']
            d=max((abs(a[n]-b[n])/b[n] for n in a if n in b),default=float('inf'))
            print(nm,dps,sorted(a),d,flush=True)
        except Exception as e:
            print(nm,dps,'ERR',type(e).__name__,flush=True)
