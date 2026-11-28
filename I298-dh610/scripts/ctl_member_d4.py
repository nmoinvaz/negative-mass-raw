# Control: the member reading (settled_mass_delta_d56.member_reading, ND = 2) on #267's D = 4 run at delta = 1e-8, h = 0.01, against #267's printed values.
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i298/notes/wormhole_evolution"))
import settled_mass_delta_d56 as dd
base = os.path.expanduser("~/Source/negative-mass-raw/I267-mac/runs/G_B0.1/h0.01/e8/member")
m = dd.member_reading(base, 0.01, 2)
printed = dict(t_dep=13.615, r_th=1.002877, g1=0.048315, rms=7.8e-06)     # settled_mass_member_output.txt, h 0.01, e = 8
ok = True
for k, unit in (("t_dep", 1e-3), ("r_th", 1e-6), ("g1", 1e-6)):
    d = abs(m[k] - printed[k])
    good = d <= 0.5 * unit
    ok &= good
    print(f"{k}: reading {m[k]:.8f}, printed {printed[k]}, |diff| {d:.2e} (half a unit of the last digit {0.5 * unit:.1e}): {'pass' if good else 'FAIL'}")
print(f"rms: reading {m['rms']:.2e}, printed {printed['rms']:.1e}; speed {m['speed']:+.6f}")
print("CONTROL", "pass" if ok else "FAIL")
sys.exit(0 if ok else 1)
