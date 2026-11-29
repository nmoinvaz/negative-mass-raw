import sys, time
sys.argv=['x']
sys.path.insert(0,'/Users/nathan/Source/negative-mass-i475/notes/wormhole_largeD')
import omega7_weight8_review as R
R.load_table()
for k in sys.argv[1:] or ['lt^4*C^2','lt^3*C*K2','lt^2*C*G4','lt^4*P22','lt^2*K2^2','lt^3*th*G4','lt*th*C*P13','lt^2*C*Q13']:
    t0=time.time()
    try:
        cA,cB,zero=R.entry_forms(k)
        print(k,'nN',R.n_nielsen(R.parse_key(k)),'A',R.fr_tuple(cA),'B',R.fr_tuple(cB) if cB else None,'zero',zero,'AB',cA==cB if cB else '-', '%.1fs'%(time.time()-t0))
    except Exception as e:
        import traceback; traceback.print_exc()
