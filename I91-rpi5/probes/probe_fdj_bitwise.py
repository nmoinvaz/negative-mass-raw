"""Bitwise comparison of fd_J at ecbb6fb (old) and at HEAD (new) with no mutation, on a smooth test field."""
import subprocess, numpy as np
ROOT = "/home/nathan/Source/negative-mass-i91"
def src(rev):
    txt = subprocess.run(["git", "-C", ROOT, "show", f"{rev}:notes/warp/irrotational.py"], capture_output=True, text=True, check=True).stdout
    a = txt.index("def fd_J(")
    b = txt.index("def energy_quad(")
    return txt[a:b]
def build(rev, mut):
    ns = {"np": np, "MUT": mut}
    exec(src(rev), ns)
    return ns["fd_J"]
rng = np.random.default_rng(7)
A = rng.normal(size=(3, 3, 3)); B = rng.normal(size=(3, 3))
def Kfun(P):
    s = A[0, 0, 0] * 0
    out = np.empty((3, 3) + P.shape[1:])
    for i in range(3):
        for j in range(3):
            out[i, j] = np.sin(B[i, j] + (A[i, j, 0] * P[0] + A[i, j, 1] * P[1] + A[i, j, 2] * P[2])) * (1 + 0.1 * P[0] * P[1])
    return out
P = rng.uniform(0.5, 2.0, size=(3, 40))
old, new = build("ecbb6fb", ""), build("HEAD", "")
Jo, mo = old(Kfun, P, 1e-3); Jn, mn = new(Kfun, P, 1e-3)
print("HEAD", subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip())
print("unmutated fd_J ecbb6fb vs HEAD: bitwise equal J:", bool(np.array_equal(Jo, Jn)), " max|dK| equal:", mo == mn, " max|J|", float(np.max(np.abs(Jo))))
for mut in ("fdj", "fdjtr"):
    Jm, _ = build("HEAD", mut)(Kfun, P, 1e-3)
    print(f"mut={mut}: max|J_mut - J| / max|J| = {np.max(np.abs(Jm - Jo)) / np.max(np.abs(Jo)):.3e}")
