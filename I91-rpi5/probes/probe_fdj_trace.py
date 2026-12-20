import importlib.util, sys, numpy as np
path = "/home/nathan/Source/negative-mass-i91/notes/warp/irrotational.py"
def load(mut):
    sys.argv = [path, "--part=none"] + ([f"--mutate={mut}"] if mut else [])
    spec = importlib.util.spec_from_file_location("irr", path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m
for mut in ("", "fdj"):
    m = load(mut)
    NAT = m.NAT
    sym_n = NAT.get_sym()
    rng = np.random.default_rng(91)
    for sig, v in ((4.0, 0.7), (16.0, 1.3)):
        f = NAT.tanh_profile(sig)
        def Kn(P, f=f, v=v):
            r_ = np.sqrt(np.sum(P**2, axis=0)); F = f(r_)
            return NAT.ev(sym_n["K_f"], P, r_, F[1]/2, F[2]/2, F[3]/2, v)
        Rr = 1 + rng.uniform(-3, 3, size=(1, 60)) / sig
        U = rng.uniform(-0.95, 0.95, size=(1, 60))
        P = np.stack([Rr*U, Rr*np.sqrt(1-U**2), np.zeros_like(Rr)])
        Jfd, dKmax = m.fd_J(Kn, P, 1e-3/sig)
        mu_c, Jx, Jp = NAT.fields_nat(f, v, Rr, U)
        ref_ = np.stack([Jx, Jp, np.zeros_like(Jx)])
        K = Kn(P)
        trK = K[0,0]+K[1,1]+K[2,2]
        print(f"mut={mut!r:6} sig={sig:4} v={v}: worst rel J diff {np.max(np.abs(Jfd-ref_))/np.max(np.abs(ref_)):.2e}  "
              f"max|trK| {np.max(np.abs(trK)):.2e}  max|K| {np.max(np.abs(K)):.2e}  max|J| {np.max(np.abs(ref_)):.2e}")
