import os, sys
sys.argv=["x","analyze","--raw="+os.path.expanduser("~/raw332/r")]
sys.path.insert(0, os.path.expanduser("~/w332/notes/wormhole_evolution"))
import settled_mass_trajectory as T
import numpy as np
S=T.S
for eps in (1e-2, 2e-2):
  for g0,r0,v in S.PLANTED_TRAJ:
    for h in (0.01,0.005):
        parts=S.planted_parts(g0,r0,v,1e-8,S.CRIT["alpha"]); en=S.planted_entry(parts,h)
        tr=S.planted_truth(parts,en,eps)
        x=S.ref_read(dict(name=f"q{g0}{r0}{v}{h}{eps}",grp="p",e=en),eps)
        t,tau,rr,odd=S.sp.pair_mean(en["loc"])
        # sawtooth: S0 on a fine grid of t0 around td
        t0s=np.linspace(tr["t"]-0.05,tr["t"]+0.05,201)
        s0=np.array([S.sp.speeds_at(t,tau,rr,t0)["S0"] for t0 in t0s])
        jump=np.max(np.abs(np.diff(s0)))
        print(f"eps {eps:g} g {g0} h {h}: reader-expected {x['rdot']-tr['v_exp']:+.2e}; reader t_dep-true {x['t_dep']-tr['t']:+.1e}; S0 at reader t_dep - S0 at true {S.sp.speeds_at(t,tau,rr,x['t_dep'])['S0']-tr['v_exp']:+.2e}; max step of S0 in +-0.05 {jump:.1e}; S0 range {s0.max()-s0.min():.1e}")
