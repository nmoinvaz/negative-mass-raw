"""Graph of C(n, s) at n = 18.5 and F = 0, from CLD's closed form (LARGE_D.md Proposition 2).

C(n,s) = G((n+1)/2) G(s+1-n/2) / (G((1+s)/2) G((2+s)/2)), G the Gamma function. The light_cone_test_field.py D1
check shows my own ODE and Frobenius chain gives the same C to 1.8e-92 relative at six (n, s) points, so the closed
form stands in for it here. Standard library only. Writes c_scan_n18p5.svg and prints the table.
"""
import math
import sys

from data_graphs import GRID, INK, SERIES, Svg, axes, callout, caption, footnote, host_specs, legend, marker

N = 18.5
LO, HI = -4.5, 2.0
REPO = "https://github.com/nmoinvaz/negative-mass-raw"


def C(s):
    return (math.gamma((N + 1) / 2) * math.gamma(s + 1 - N / 2)
            / (math.gamma((1 + s) / 2) * math.gamma((2 + s) / 2)))


def Cn(s):
    return C(s) / math.gamma((N + 1) / 2)


zeros = [s for s in (-1, -2, -3, -4) if LO <= s <= HI]
poles = [N / 2 - 1 - j for j in range(0, 20) if LO <= N / 2 - 1 - j <= HI]
singular = sorted(zeros + poles)

LOGLO, LOGHI = -18.0, 3.0
offsets = [10.0 ** e for e in (-9, -8, -7, -6, -5, -4, -3.5, -3, -2.5, -2.2)]
grid = [LO + (HI - LO) * k / 1800 for k in range(1801)]
for t in singular:
    grid += [t + d for d in offsets] + [t - d for d in offsets]
pts = sorted((s, Cn(s)) for s in set(grid) if LO <= s <= HI and min(abs(s - t) for t in singular) > 1e-12)
vals = [abs(v) for _, v in pts if abs(v) > 0]
print(f"n = {N}: |C/Gamma((n+1)/2)| ranges {min(vals):.3g} to {max(vals):.3g} on s in [{LO}, {HI}]")

W, H = 760, 420
svg = Svg(W)
top = caption(svg, 16, 22, "Connection coefficient C(n, s) at F = 0, n = 18.5",
              "zeros at s = -1, -2, -3, -4 (heat-equation set); poles at s = n/2 - 1 - j, inside the scan window")
x0, y0, pw, ph = 76, top + 10, W - 76 - 30, 270
xm, ym = axes(svg, x0, y0, pw, ph, (LO, HI), (LOGLO, LOGHI),
              "s", "log10 |C / Gamma((n+1)/2)|", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
legend(svg, x0 + pw, y0 - 26, [("C > 0", SERIES[0]), ("C < 0", SERIES[1])])


def clip(v):
    return max(LOGLO, min(LOGHI, math.log10(abs(v)) if v else LOGLO))


for sign, color in ((1, SERIES[0]), (-1, SERIES[1])):
    path, prev_ok = [], False
    for s, v in pts:
        ok = (v > 0) == (sign > 0)
        if ok:
            path.append(("L" if prev_ok else "M") + f"{xm(s):.1f},{ym(clip(v)):.1f}")
        prev_ok = ok
    svg.add(f'<path d="{" ".join(path)}" fill="none" stroke="{color}" stroke-width="1.5"/>')

for z in zeros:
    marker(svg, "circle", xm(z), ym(LOGLO), INK, f"zero of C at s = {z}")
for p in poles:
    marker(svg, "diamond", xm(p), ym(LOGHI), SERIES[9], f"pole of C at s = {p:g} (n/2 - 1 - j)")
callout(svg, xm(-1), ym(LOGLO), "zero at s = -1", dx=40, dy=-40)
callout(svg, xm(poles[0]), ym(LOGHI), "pole at s = 1.25", dx=-50, dy=44)
svg.text(x0 + 10, y0 + 40, "● zero   ◆ pole", size=11, fill=INK)

h = footnote(svg, ["Gamma closed form of LARGE_D.md Prop. 2 at f72e324", "checked against light_cone_test_field.py D1"],
             host_specs(), ["curve is the closed form, not the script's own chain; D1 agrees to 1.8e-92 at six points"],
             y0 + ph + 40, REPO)
open("c_scan_n18p5.svg", "w").write(svg.finish(h))

print(f"{'s':>8} {'kind':>6} {'C/Gamma((n+1)/2)':>20}")
for z in zeros:
    print(f"{z:8.3f} {'zero':>6} {Cn(z + 1e-9):20.3e}")
for p in poles:
    print(f"{p:8.3f} {'pole':>6} {'divergent':>20}")
