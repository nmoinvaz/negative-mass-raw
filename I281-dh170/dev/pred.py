import math
def f(n):
    return math.pi/2*math.sqrt(n/(n-1))
def A_of(n,bR,bL): return (2/math.pi)*f(n)+(bR+bL)/math.pi
def kc(n,A):
    d=n*A*A-n-1
    return (2/d if d>0 else float("nan")), n*n*A*A/2
M={4:[(0.2,0.2),(0.4,0),(0,0.4),(0.3,0.1),(0.5,-0.1),(0.2,0),(0.2,-0.2),(0.05,-0.15)],
   5:[(0.4,0),(0.3,0.1),(0.3,-0.05)],6:[(0.3,0),(0.2,0.1),(0.3,-0.05)]}
for D,L in M.items():
    n=D-2
    print(f"D={D} n={n} phi_inf={f(n):.6f} A_Ellis={(2/math.pi)*f(n):.5f}")
    for bR,bL in L:
        A=A_of(n,bR,bL); k,c=kc(n,A)
        AR=(2/math.pi)*(f(n)+bR); kR,cR=kc(n,AR)
        AL=(2/math.pi)*(f(n)+bL); kL,cL=kc(n,AL)
        Am=(2/math.pi)*(f(n)+bR)  # mirror: bL:=bR gives A=(2/pi)phi+2bR/pi
        Amir=(2/math.pi)*f(n)+2*bR/math.pi; km,cm=kc(n,Amir)
        print(f" ({bR:+.2f},{bL:+.2f}) tot {(bR+bL):+.2f} off {(bR-bL)/2:+.3f} A {A:.5f} k {k:.5f} c0 {c:.5f} | R-only A {AR:.5f} k {kR:.5f} dk {kR/k-1:+.3f} dc {cR/c-1:+.3f} | L-only k {kL:.5f} dk {kL/k-1:+.3f} | mirror(bL:=bR) A {Amir:.5f} k {km:.5f} dk {km/k-1:+.3f} dc {cm/c-1:+.3f}")
