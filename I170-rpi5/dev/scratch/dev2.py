import sys, time
sys.path.insert(0, '.')
from core import *

def build(eps, al=1.0, be=1.0, w=1.0, d=1.5, D=6.0, g2=None):
    tH = [("step", eps*al, 0, w, 0), ("step", -eps*al, d, w, 0), ("step", -eps*al, D, w, 0), ("step", eps*al, D+d, w, 0)]
    tJ = [("step", eps*be, 0, w, 0), ("step", eps*be, D, w, 0)]
    return Prof(tH), Prof(tJ)

