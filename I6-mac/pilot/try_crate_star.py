import sys, time
sys.path.insert(0, '/Users/nathan/Source/negative-mass-i6/phase2/nonradial')
sys.path.insert(0, '/Users/nathan/Source/negative-mass-raw/I6-mac/pilot'); import compact_polar_v1 as CP
snap = sys.argv[1]
for a0 in (1.10, 1.15, 1.20, 1.25, 1.30):
    st, ac = CP.load_star(snap, a0)
    t = time.time()
    try:
        cs, kw = CP.crate_star(st)
        print(a0, 'OK', cs['phic'], st.phic, cs['alpha_c'], st.alpha_c, cs['secant_iters'], f"{time.time()-t:.1f}s", flush=True)
    except Exception as e:
        print(a0, 'FAIL', str(e)[-160:].replace('\n', ' '), f"{time.time()-t:.1f}s", flush=True)
