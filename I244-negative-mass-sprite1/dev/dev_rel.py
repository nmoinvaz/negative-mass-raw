import sys, numpy as np, math
sys.path.insert(0,'/home/sprite/w244/notes/black_universe')
import evolve_mads as em, evolve as ev, evolve_potential as ep
g=em.Geom(0.5,-6,255,rho_c=-3)
mem=g.mem
for rho in (-6.0,-3.0,-1.0,0.7):
    A=float(mem.A(rho)); R=math.sqrt(rho*rho+1); Rp=rho/R; phil=math.sqrt(2)/(R*R)*A  # phi_l = phi0' A
    rl=Rp*A; a=rl/math.sqrt(2); fl=-float(mem.Ap(rho))   # f=-ln A, f_l = -A'(rho)  (d/dl = A d/drho)
    phi=math.sqrt(2)*math.atan(rho); V,Vp=ep.pot(phi,mem.c,mem.K)
    pp=phil/math.sqrt(2); pm=-pp
    lhs=a*(math.sqrt(2)*fl)
    rhs=(R/2)*(pp**2+pm**2)+2*(a*a-A/2)/R+V*R*A
    print(rho,lhs,rhs)
