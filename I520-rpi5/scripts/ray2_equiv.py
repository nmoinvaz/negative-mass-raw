#!/usr/bin/env python3
"""#520 part 4: the projected ray D (compact_polar_branch520_ray2) against the values of scripts/proj_probe.py (typed in from runs/proj_probe.txt).
Plain: relative difference to the projected values below 1e-9 at all four points.  With RAY2_MUT=noproj the script must disagree with the projected values (1.26e-3 .. 4.2) and agree
with the unprojected ones (mutation).  Run from $NR with env520.sh sourced:  $PY $R520/scripts/ray2_equiv.py > $R520/runs/ray2_equiv.txt   (and RAY2_MUT=noproj > runs/ray2_equiv_noproj.txt)"""
import sys, numpy as np
sys.path.insert(0,'.')
import compact_polar as CP
from compact_polar_branch520_ray2 import RayBoxProblem2, PROJ
st = CP.make_star("a1.0131", 1e-10)[0]; w=float(st.w)
P = RayBoxProblem2(st, 2, rtol=1e-10, phi_cut=CP.PHICUT, theta=0.6, nsc=40.0)
ref = {0.31:(4.456386194e-03,-3.480691285e-03),0.32:(-1.640881239e-03,7.337222857e-03),0.3208:(-1.476302239e-04,7.462615835e-03),0.3215:(2.543717336e-03,6.977307227e-03)}
unp = {0.31:(4.456386194e-03,-3.480691285e-03),0.32:(-1.638077926e-03,7.346266575e-03),0.3208:(-1.696777320e-02,6.657852617e-03),0.3215:(-1.652266152e-02,-1.794496799e-02)}
print("PROJ", PROJ)
for im in ref:
    s=complex(6.924317e-4, im)
    kp,km=np.sqrt(1+(s-1j*w)**2),np.sqrt(1+(s+1j*w)**2)
    d=P.D(s)*np.exp(-1j*((kp+km)*(P.Rs_fixed-P.rm)+(kp+km+s)*P.rm).imag)
    r=complex(*ref[im]); u=complex(*unp[im])
    print(f"Im {im}: |d-proj|/|proj| {abs(d-r)/abs(r):.2e}  |d-unproj|/|unproj| {abs(d-u)/abs(u):.2e}", flush=True)
