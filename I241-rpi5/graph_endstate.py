#!/usr/bin/env python3
"""M along the late ingoing rays of #241 against the static member, from cols/*.npz. Writes graph_endstate.svg.

Run from I241-rpi5: python3 graph_endstate.py (needs numpy to read the columns).
"""

import math
import os

import numpy as np

import data_graphs as g

HERE = os.path.dirname(os.path.abspath(__file__))
SLICES = (40.0, 80.0, 119.5)
RUNS = ((-1.5, 0.005), (-1.0, 0.0025))
DA = 1e-4
TOL = 1e-3


def member_M(r, side, c):
    """M of the static member at area radius r; side +1 is rho > 0 (asymptotically flat), -1 is rho < 0."""
    K = -2.0 * c / math.pi
    rho = side * np.sqrt(np.maximum(r * r - 1.0, 0.0))
    with np.errstate(divide="ignore"):
        flat = 1.0 + K * (rho - (rho * rho + 1.0) * np.arctan(1.0 / rho))
    other = 1.0 + c * (rho * rho + 1.0) + K * (rho + (rho * rho + 1.0) * np.arctan(rho))
    A = np.where(rho > 0, flat, other)
    return 0.5 * r * (1.0 - A * rho * rho / (r * r))


def slices(c, h):
    z = np.load(os.path.join(HERE, "cols", f"c{c:g}_h{h:g}_dA{DA:g}_deg3.npz"))
    by = {round(float(w), 4): n for n, w in enumerate(z["want"])}
    out = []
    for want in SLICES:
        r, f, _, rp, rm = (z["cols"][by[want], q] for q in range(5))
        bad = np.where(~np.isfinite(r))[0]
        m = int(bad[0]) if len(bad) else len(r)
        r, f, rp, rm = r[:m], f[:m], rp[:m], rm[:m]
        xm = (np.arange(m) + 0.5) * h
        M = 0.5 * r * (1.0 + 2.0 * np.exp(f) * rp * rm)
        j = int(np.argmin(r))
        side = np.where(np.arange(m) < j, 1.0, -1.0)
        out.append((want, xm, r, M, member_M(r, side, c), j))
    return out


def path(svg, xs, ys, color, width=2.0, dash=None):
    pts = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f} {y:.1f}" for i, (x, y) in enumerate(zip(xs, ys)))
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    svg.add(f'<path d="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def thin(n, k=360):
    return np.unique(np.linspace(0, n - 1, k).astype(int))


def decade(v):
    return "1" if v == 0 else f"1e{int(round(v))}"


def lg(v):
    return np.log10(np.maximum(v, 0.1))


def main():
    W = 900
    svg = g.Svg(W)
    svg.text(16, 24, "Not the static member: M leaves it at x⁻ = 4 to 7, then grows as r³", size=14, fill=g.INK,
             weight="bold")
    svg.text(16, 42, f"Misner–Sharp mass along the ingoing rays x⁺ = 40, 80, 119.5 of the runs of record with A − A* = {DA:g}. "
             "Numerical evidence.", size=11)
    colors = (g.SERIES[0], g.SERIES[1], g.SERIES[2])
    gray = g.SERIES[-1]
    g.legend(svg, W - 20, 64, [("x⁺ = 40", colors[0]), ("x⁺ = 80", colors[1]), ("x⁺ = 119.5", colors[2]),
                               ("static member (dashed)", gray)])
    y0, PH = 112, 300
    print("c     x+      x- leaves member by 1e-3   r there    min r    M at x- = 2   member there")
    for p, (c, h) in enumerate(RUNS):
        top = y0 + p * (PH + 100)
        data = slices(c, h)
        g.caption(svg, 16, top - 28, f"c = {c:g}, h = {h:g}",
                  "M (mass units) against x⁻ along the ray; the member switches branch at the ray's minimum of r")
        x, w = 80, W - 80 - 30
        xmap, ymap = g.axes(svg, x, top + 8, w, PH - 8, (0.0, 25.0), (-1.0, 16.0),
                            "x⁻ (coordinate along the ingoing ray)", "Misner–Sharp mass M (log scale)", xfmt=lambda v: f"{v:g}", yfmt=decade)
        for n, (want, xm, r, M, Mm, j) in enumerate(data):
            i = thin(len(xm))
            path(svg, [xmap(v) for v in xm[i]], [ymap(v) for v in lg(M[i])], colors[n])
            rel = np.abs(M / Mm - 1.0)
            out = np.where((rel > TOL) & (xm > 1.0))[0]
            k = int(out[0]) if len(out) else len(xm) - 1
            k2 = int(2.0 / h)
            print(f"{c:<5g} {want:<7g} {xm[k]:<24.3f} {r[k]:<10.2f} {r[j]:<8.2f} {M[k2]:<13.6g} {Mm[k2]:.6g}")
        want, xm, r, M, Mm, j = data[1]
        for part in (np.arange(j), np.arange(j, len(xm))):
            i = part[thin(len(part), 200)]
            path(svg, [xmap(v) for v in xm[i]], [ymap(v) for v in lg(Mm[i])], gray, width=2.0, dash="6 4")
        rel = np.abs(M / Mm - 1.0)
        k = int(np.where((rel > TOL) & (xm > 1.0))[0][0])
        g.callout(svg, xmap(xm[k]), ymap(lg(M[k])), f"x⁺ = 80 is 1e-3 off the member at x⁻ = {xm[k]:.1f} (r = {r[k]:.0f})",
                  dx=24, dy=-110)
        k = len(xm) - 1
        g.callout(svg, xmap(xm[k - int(1.5 / h)]), ymap(lg(M[k - int(1.5 / h)])), "de Sitter: M → (V/3) r³/2", dx=-70, dy=-34)
    bottom = y0 + 2 * PH + 100 + 46
    height = g.footnote(svg, ["evolve_endstate.py (negative-mass b66c19a, script 3a41f16454b7)", "columns: I241-rpi5/cols"],
                        "Raspberry Pi 5, 8 GB, 1 core",
                        ["R1 (residual order at low x⁻) not met; post hoc, two summation orders differ in M by ≤ 1.7e-5"],
                        bottom, repo_url="https://github.com/nmoinvaz/negative-mass-raw")
    out = os.path.join(HERE, "graph_endstate.svg")
    with open(out, "w") as fh:
        fh.write(svg.finish(height))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
