#!/usr/bin/env python3
"""dev scaffold 4 (#428): the b1 = 0 branch of the even family: F = 1 + a4 eta^4 + ...; where does N see a4?"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__file__))
from d1 import *
A4, A6 = cci.kfe("C"), cci.kfe("B")
# F = 1 + C eta^4 + B eta^6 (symbols), N through order 9
S = nt({0: kf(1), 4: A4, 6: A6}, 10)
print("prec", S.prec)
for (n, j), v in sorted(S.c.items()):
    print("order", n, sp.factor(v.as_expr()))
# with a_odd allowed? F = 1 + a3 eta^3 ... not asked
