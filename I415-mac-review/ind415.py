#!/usr/bin/env python3
"""Own check of #415's identity G(θ) = θ C + P12 − D3/2 = ζ(3)/8 on [0, π/2] (README.md). Imports nothing from the repository.
C = Cl2(π − 2θ), D3 = Cl3(π − 2θ) + (3/4) ζ(3), P12 = Re S_{1,2}(−e^{2iθ}) with S_{1,2}(z) = (1/2) ∫_0^1 ln²(1 − z t) / t dt."""
import sys
import mpmath as mp
MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
mp.mp.dps = 30
z3 = mp.zeta(3)
def S12(z):
    return mp.quad(lambda t: mp.log(1 - z * t) ** 2 / t, [0, 1]) / 2
fails = []
for th in (mp.mpf("0.1"), mp.mpf("0.7"), mp.mpf("1.2"), mp.pi / 2 - mp.mpf("0.05")):
    C = mp.clsin(2, mp.pi - 2 * th)
    D3 = mp.clcos(3, mp.pi - 2 * th) + 3 * z3 / 4
    P12 = mp.re(S12(-mp.exp(2j * th)))
    G = th * C + P12 - (D3 / 2 if MUT != "d3_full" else D3)
    d = abs(G - z3 / 8)
    ok = d <= mp.mpf("1e-20")
    print(f"theta {mp.nstr(th, 6)}: G = {mp.nstr(G, 25)}, zeta(3)/8 = {mp.nstr(z3 / 8, 25)}, |difference| {mp.nstr(d, 3)}: {'pass' if ok else 'FAIL'}")
    fails += [] if ok else [float(th)]
print(f"failed {fails}; mutation {MUT}")
sys.exit(1 if fails else 0)
