"""
Stage D job files of #544 from the logs of the ladder, by the fallback rule of the README:
  eq    jobs_D1.txt: every ladder cell with a failed start (not converged, or not near), the same cell with --equil,
                     the failed starts only.
  quad  jobs_D2.txt: every snapshot / yukawa cell whose start is still failed after the --equil run (or whose --equil
                     run is missing), binary128 (indep_moment532_quad.py --nref 4 --bgext yukawa); plus the Q run
                     (q_L50_N451) and its qsign mutation (qm_qsign_L50_N451) at (50, 451), both starts.
Usage: python3 make_jobs_d.py eq|quad
"""
import os, re, sys

D = os.path.expanduser("~/Source/negative-mass-raw/I544-rpi5")
OWN = os.path.expanduser("~/Source/negative-mass-raw/I533-rpi5/data/real/own130.npz")
STARTS = {"lo": "4.2e-5+0.0397j", "up": "1.4e-6+0.2587j"}
FLOAT = r"[-+]?\d+\.\d+(?:e[-+]?\d+)?"
LINE = re.compile(r"start=(?P<a>" + FLOAT + r")(?P<b>[-+]" + FLOAT + r")i.*?converged=(?P<c>yes|no).*?near=(?P<n>yes|no)")


def failed_starts(path):
    """The zeros ('lo', 'up') of a log whose start did not give a converged, near result; None if no log."""
    if not os.path.exists(path):
        return None
    out, seen = [], set()
    for line in open(path):
        if not line.startswith("CELL"):
            continue
        m = LINE.search(line)
        z = "lo" if float(m["b"]) < 0.1 else "up"
        seen.add(z)
        if not (m["c"] == "yes" and m["n"] == "yes"):
            out.append(z)
    return out + [z for z in ("lo", "up") if z not in seen]      # a start with no CELL line (timeout) failed


def cells():
    for L in (30, 40, 50, 60, 70):
        for k in (9, 12):
            for bg in ("snap", "own"):
                for tl in ("y", "t"):
                    yield L, k * L + 1, bg, tl, f"{bg}_{tl}_L{L}_N{k * L + 1}"


mode = sys.argv[1]
lines = []
for L, N, bg, tl, tag in cells():
    zs = failed_starts(f"{D}/logs/c/{tag}.log")
    if zs is None:
        print(f"missing ladder log {tag}", file=sys.stderr)
        sys.exit(1)
    if not zs:
        continue
    extra = (f" --bgfile {OWN}" if bg == "own" else "") + (" --tail true1" if tl == "t" else "")
    if mode == "eq":
        st = ";".join(STARTS[z] for z in zs)
        lines.append(f"d|eq_{tag}|indep_ell3_544.py|--ell 3 --L {L} --N {N} --starts {st} --tag d{extra} --equil")
    elif bg == "snap" and tl == "y":
        eq = failed_starts(f"{D}/logs/d/eq_{tag}.log")
        zq = [z for z in zs if eq is None or z in eq]
        if zq:
            st = ";".join(STARTS[z] for z in zq)
            lines.append(f"d|q_{tag}|indep_moment532_quad.py|--case t10 --ell 3 --N {N} --L {L} --bgext yukawa --nref 4 "
                         f"--newton {st} --tag d")
if mode == "quad":
    st = ";".join(STARTS[z] for z in ("lo", "up"))
    lines.append(f"d|q_L50_N451|indep_moment532_quad.py|--case t10 --ell 3 --N 451 --L 50 --bgext yukawa --nref 4 --newton {st} --tag d")
    lines.append(f"d|qm_qsign_L50_N451|indep_moment532_quad.py|--case t10 --ell 3 --N 451 --L 50 --bgext yukawa --nref 4 "
                 f"--newton {st} --mutate qsign --tag d")
out = f"{D}/scripts/jobs_D{1 if mode == 'eq' else 2}.txt"
if os.path.exists(out):
    sys.exit(f"{out} exists, not overwriting")
open(out, "w").write("".join(l + "\n" for l in lines))
print(f"{out}: {len(lines)} jobs")
