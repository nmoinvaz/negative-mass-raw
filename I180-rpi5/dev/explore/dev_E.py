import sympy as sp
a,k,M,c,om,e,s,b,y,g = sp.symbols("a kappa M c omega e sigma b y g")
# x = (1-e)/(2a); P(-x) = 2 a k x^3 - M x^2 - 4 a c x + c^2 - om^2
x = (1-e)/(2*a)
Pm = 2*a*k*x**3 - M*x**2 - 4*a*c*x + c**2 - om**2
lhs = sp.expand(Pm*4*a**2)
rhs = (1-e)**2*(k*(1-e)-M) - 4*a**2*(2*c*(1-e) - c**2 + om**2)
print("fixed-point identity:", sp.simplify(lhs-rhs))
# kappa e = (kappa-M) - 4a^2 Q/(1-e)^2 with Q = om^2+2c(1-e)-c^2
# E := e + 2 sigma + (b-sigma) om ; claim E = [4a^2(1-Q/(1-e)^2) - (b-sigma)^2 om]/kappa with a^2=b sigma
kap = 1-b+s; mu = 1+3*s-b+2*s**2-6*b*s; cc = 1+2*s; Mm = mu+(b-s)*om
Q = om**2+2*cc*(1-e)-cc**2
e_fp = ((kap-Mm) - 4*b*s*Q/(1-e)**2)/kap   # right side of fixed point (a^2=b s)
E_claim = (4*b*s*(1-Q/(1-e)**2) - (b-s)**2*om)/kap
print("E identity:", sp.simplify(sp.expand(e_fp + 2*s + (b-s)*om - E_claim)))
