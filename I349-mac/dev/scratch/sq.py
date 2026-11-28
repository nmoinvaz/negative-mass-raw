import sys
sys.path.insert(0, "/Users/nathan/Source/negative-mass-i349/notes/warp")
_a = sys.argv; sys.argv = _a[:1]
import conical_closure_eta0 as ce
from sympy import QQ
from sympy.polys.fields import field
K, g = field("g", QQ)
Ts = ce.Ts
gen = Ts({-4: K(4), -3: K(3), -2: K(ce.R(-5, 2)), -1: K(1), 0: K(7)}, 3, K)
r2 = gen.sqrt(K(2))
sq2 = r2 * r2
print(gen.prec, r2.prec, sq2.prec, sorted(sq2.d), sorted(gen.d))
print([ (n, sq2.d.get(n, 0), gen.d.get(n, 0)) for n in range(-4, 3)])
