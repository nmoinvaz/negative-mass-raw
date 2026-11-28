import math
W = None
import sys; sys.path.insert(0,'/home/nathan/Source/negative-mass-i231/notes/wormhole_evolution')
import checks
W = checks.W_EXACT[3] if isinstance(checks.W_EXACT, dict) else None
print("W", W)
tinf = 3.9218
for h, tev, tdep in ((0, 3.80612, 4.68317), (1, 3.88653, 5.48563)):
    for WW in (W, 1.8):
        pred = tinf - math.log(1 + math.exp(-WW*(tdep - tinf)))/WW
        print(h, "W", WW, "pred", pred, "obs", tev, "shift pred", tinf-pred, "obs", tinf-tev)
