import sympy as sp
xi, tau, nu = sp.symbols("xi tau nu", positive=True)
# background (y, sigma, c) with slaved eta; test field (u, s) = (p-m, sqrt(n)(p+m)) of a second field, linear
y = sp.Function("y")(xi, tau); sg = sp.Function("sigma")(xi, tau); c = sp.Function("c")(xi, tau)
u = sp.Function("u")(xi, tau); s = sp.Function("s")(xi, tau)
n = nu**-2; x = xi/nu
E = y**2/2; Psi = sg**2/2 - xi*y*sp.diff(y, xi)
eta = E + nu**2*(E + Psi)          # slaved eta (FIRST_ORDER sec 1)
b = 1 + eta*nu**2
G = (n-1)*c*(b-1)
dx = lambda f: sp.diff(f, xi)*nu
p = (u + nu*s)/2; m = (nu*s - u)/2
E_p = x*(x-c)*dx(p) + x*sp.diff(p, tau) - G*p + c*p - n/2*c*(p+m)
E_m = x*(x+c)*dx(m) + x*sp.diff(m, tau) + G*m - c*m + n/2*c*(p+m)
Ey = sp.expand(nu*(E_p - E_m)); Es = sp.expand(E_p + E_m)
L = lambda f: xi**2*sp.diff(f, xi) + xi*sp.diff(f, tau)
# claimed: L u = c s - nu^2 c (s - xi s_xi - E s);  L s = c xi u_xi + (c E + nu^2 c Psi) u - c u
cl_u = L(u) - (c*s - nu**2*c*(s - xi*sp.diff(s, xi) - E*s))
cl_s = L(s) - (c*xi*sp.diff(u, xi) + (c*E + nu**2*c*Psi)*u - c*u)
for name, ex, cl in (("u", Ey, cl_u), ("s", Es, cl_s)):
    e = sp.expand(ex)
    tr = sum(e.coeff(nu, k)*nu**k for k in range(0, 3))
    d1 = sp.simplify(sp.expand(tr - cl)); d2 = sp.simplify(sp.expand(tr + cl))
    print(name, "equal" if d1 == 0 else ("equal up to sign" if d2 == 0 else f"DIFFERENT: {d1}"),
          "odd powers:", [k for k in (1, 3) if sp.simplify(e.coeff(nu, k)) != 0])
