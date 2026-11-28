#!/usr/bin/env python
"""#6: non-radial (polar) stability of compact phantom stars. Driver; the note is compact_polar.md.

Commands (each prints one JSON line per result, or a report; every check exits 1 when it fails):
    stars   --out DIR [--targets 1.10,1.20,1.30]   follow the phantom family in the central lapse alpha_0 (phantom_follow.py's
                                                   own path and steps) and snapshot the stars at the targets
    pilot   --snap DIR [--alpha 1.30]              verify_polar's residual check and one l = 2 point in each evaluator

The stars are the BVP stars of ../radial/phantom_follow.py (R = r_s + 30/k). D(gamma) comes from the Rust crate
(taylor_polar/) where it covers the background and from polar_solver.PolarProblem (scipy) where stated; every number
printed says which. Nothing here re-derives J, the background or the matching: it imports them.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import time
import types

import numpy as np

HERE = '/Users/nathan/Source/negative-mass-i6/phase2/nonradial'
RADIAL = os.path.join(HERE, "..", "radial")
sys.path.insert(0, HERE)
sys.path.append(RADIAL)           # after HERE: `background` is the nonradial copy, identical in code to radial's
import background as B            # noqa: E402
import phantom_follow as PF       # noqa: E402  (its `import background as B` finds the module above)

CRATE = os.path.join(HERE, "taylor_polar")
BIN = os.path.join(CRATE, "target", "release", "taylor_polar")
EPS = -1
LAM, MU = 10240.0, 10240.0 ** 2 / 4.8
MODEL = dict(eps=EPS, lam=LAM, mu=repr(MU))
WEAK = dict(omega=0.7603)
MUTATE = [None]


def rust(cmd, **kw):
    """one call of the crate: the JSON lines it prints"""
    args = [BIN, cmd] + [f"{k}={v}" for k, v in kw.items()]
    env = dict(os.environ, RAYON_NUM_THREADS="1")
    p = subprocess.run(["nice", "-n", "10"] + args, capture_output=True, text=True, env=env, cwd=HERE)
    if p.returncode:
        raise RuntimeError(f"{' '.join(args)} exited {p.returncode}: {p.stderr[-600:]}")
    return [json.loads(x) for x in p.stdout.splitlines() if x.startswith("{")]


# ---------------------------------------------------------------------------------------------------------------
# the stars
# ---------------------------------------------------------------------------------------------------------------
def snap_path(snapdir, alpha0):
    return os.path.join(snapdir, f"star_a{alpha0:.4f}.npz")


def cmd_stars(a):
    """phantom_follow.follow on the same steps as #10's run (h0 = hmax = 0.01), stopping at the last target."""
    targets = sorted(float(x) for x in a.targets.split(","))
    os.makedirs(a.out, exist_ok=True)
    ns = types.SimpleNamespace(resume=None, targets=a.targets, out=os.path.join(a.out, "follow.jsonl"), alpha_start=targets[0],
                               alpha_stop=targets[-1], hmax=0.01, h0=0.01, max_stars=10 ** 9, ckpt=10,
                               ckpt_path=os.path.join(a.out, "follow_ckpt.npz"), snap_dir=os.path.join(a.out, "snap"))
    t = time.time()
    st, ac, stop = PF.follow(ns)
    print(json.dumps(dict(cmd="stars", alpha_c=ac, w=st.w, N=st.N, M=st.M, stop=stop is not None, seconds=time.time() - t)))
    return 1 if stop else 0


def load_star(snapdir, alpha0):
    """the BVP star at alpha0 from its snapshot: one solve on the snapshot's own mesh and R, as phantom_follow does"""
    guess, ac = PF.load_checkpoint(snap_path(snapdir, alpha0))
    return PF.solve_lapse(ac, EPS, guess, guess.R), ac


def star_row(st, ac):
    return dict(alpha_c=ac, w=st.w, N=st.N, M=st.M, phic=st.phic, R=st.R, rs=PF.matching_radius(st), r_half=PF.half_radius(st),
                max2mr=float(np.max(np.abs(2 * st.sol.sol(np.linspace(st.r0, st.R, 6000))[2] / np.linspace(st.r0, st.R, 6000)))),
                nmesh=st.nmesh, max_rms=st.max_res)


def rm_of(st, l, phi_cut=1e-9):
    from polar_solver import PolarProblem
    return PolarProblem(st, l, phi_cut=phi_cut).rm


def crate_star(st, zguess=None):
    """central data (P_c, Z_c) of the crate's own star at the BVP star's omega; r_norm and r_class past the wall"""
    k = math.sqrt(1.0 - st.w ** 2)
    rs = PF.matching_radius(st)
    rnorm = rs + 25.0 / k
    rcls = rs + 40.0 / k
    kw = dict(omega=repr(st.w), **MODEL, zguess=repr(zguess if zguess is not None else 1.0 / st.alpha_c ** 2), rnorm=rnorm, rclass=rcls)
    return rust("star", **kw)[0], kw


class IVPStar:
    """A solution of background.py's equations by DOP853 (rtol 1e-13) from the BVP star's central data, with the 7th-order dense
    output. It is not the BVP star (its tail leaves the decaying solution past the wall) but it solves the same equations, which is
    all verify_polar's identity needs, and its second derivative is not limited by a cubic interpolant on a mesh of 1e-2."""

    def __init__(self, st, r_end, r0=1e-4, rtol=1e-13):
        from scipy.integrate import solve_ivp
        self.w, self.eps, self.r0, self.R = st.w, st.eps, r0, r_end
        phic = st.phic
        P = phic ** 2
        zc = 1.0 / st.alpha_c ** 2
        c = B.dV2(P) - self.w ** 2 * zc
        rho_c = 0.5 * self.w ** 2 * P * zc + B.V(P)
        y0 = [np.log(phic), r0 * c / 3.0, 4 * np.pi / 3 * self.eps * rho_c * r0 ** 3, -np.log(zc)]
        sol = solve_ivp(lambda r, y: B.odes(r, y, self.w, self.eps).ravel(), (r0, r_end), y0, method="DOP853", rtol=rtol, atol=1e-30,
                        dense_output=True)
        assert sol.status == 0, sol.message
        self.sol = sol

    def bg(self, r):
        y = self.sol.sol(np.atleast_1d(r))
        return np.exp(y[3] / 2), 1.0 / np.sqrt(1.0 - 2 * y[2] / np.atleast_1d(r)), np.exp(y[0]), y[1]


def verify_radii(row):
    rh = row["r_half"]
    return [0.3, 0.5 * rh, rh - 4.0, rh, rh + 4.0, row["rs"]]


def run_verify(st, row, ls=(2, 3), svals=(0.05, 0.7, 5.0), seed=0):
    """verify_polar.check on the star: max relative residual of the 8 equations at true y'', and the control (y'' perturbed 1%)"""
    import verify_polar as V
    rng = np.random.default_rng(seed)
    out = []
    for l in ls:
        res = V.check(st, l, list(svals), verify_radii(row), rng)
        good = np.array([x[3] for x in res if not x[2]])
        bad = np.array([x[3] for x in res if x[2]])
        out.append(dict(l=l, keys=list(V.keys), true_max=good.max(axis=0).tolist(), ctrl_min=bad.min(axis=0).tolist()))
    return out


def crate_d(st, l, gammas, rm, lane="f64", extra=None):
    """D(gamma) from the crate on its own star at st.w: (setup line, list of d lines)"""
    cs, kw = crate_star(st)
    lines = rust("d", omega=repr(st.w), **MODEL, pc=cs["pc"], zc=cs["zc"], rm=repr(rm), l=l, lane=lane,
                 gammas=",".join(repr(g) for g in gammas), rnorm=kw["rnorm"], rclass=kw["rclass"], **(extra or {}))
    return cs, lines[0], lines[1:]


