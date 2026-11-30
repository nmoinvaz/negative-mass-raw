# Chooses the offset of the K6 search box (amendment A2): maximizes the distance of the planted zeros and poles of the flat
# D = 5, l = 1..3 problem from the quadtree split lines (Re to depth 4, Im to depth 3).
import numpy as np
om = 1.8236169217553693
def lines(a, b, depth):
    return np.array(sorted({a + (b - a) * k / 2 ** m for m in range(depth + 1) for k in range(2 ** m + 1)}))
best = None
for dre in np.linspace(-0.2, 0.2, 161):
    for dim in np.linspace(-0.15, 0.15, 61):
        wr = wi = np.inf
        for ell in (1, 2, 3):
            re0, re1 = -ell - 2.5 + dre, 0.1 + dre
            im0, im1 = om - 0.3 + dim, om + 0.3 + dim
            Lr, Li = lines(re0, re1, 4), lines(im0, im1, 3)
            for x in [-ell - j for j in range(3)] + [-(ell + j) - 0.5 for j in range(-1, 3)]:
                if re0 < x < re1:
                    wr = min(wr, np.abs(Lr - x).min())
            wi = min(wi, np.abs(Li - om).min())
        worst = min(wr, wi)
        if best is None or worst > best[0]:
            best = (worst, wr, wi, dre, dim)
print("min dist %.4f (Re %.4f, Im %.4f) at dRe %.4f dIm %.4f" % best)
