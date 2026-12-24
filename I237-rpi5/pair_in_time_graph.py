"""The throat observable of S at m = 0.3 against time, from the runs of record; usage: python pair_in_time_graph.py"""
import array
import ast
import math
import os
import zipfile

from data_graphs import GRID, INK, INK_SOFT, SERIES, SURFACE, Svg, axes, callout, caption, footnote, host_specs, legend

HERE = os.path.dirname(os.path.abspath(__file__))
W = complex(0.3983976, 0.3872015)          # #223's pair
W_ELLIS = 1.18197
WINDOW = (12.0, 46.0)


def load(name, keys=("t0", "Y0")):
    out = []
    with zipfile.ZipFile(os.path.join(HERE, "record", "runs", name)) as z:
        for key in keys:
            raw = z.read(key + ".npy")
            n = int.from_bytes(raw[8:10], "little")
            assert ast.literal_eval(raw[10:10 + n].decode())["descr"] == "<f8"
            out.append(array.array("d", raw[10 + n:]))
    return out


def fit(t, v, w):
    """a, b of v = a cos(wt) + b sin(wt), least squares over the window"""
    cc = ss = cs = cv = sv = 0.0
    for x, y in zip(t, v):
        if WINDOW[0] <= x <= WINDOW[1]:
            c, s = math.cos(w * x), math.sin(w * x)
            cc, ss, cs, cv, sv = cc + c * c, ss + s * s, cs + c * s, cv + c * y, sv + s * y
    det = cc * ss - cs * cs
    return (cv * ss - sv * cs) / det, (sv * cc - cv * cs) / det


def polyline(svg, pts, color, width=1.6, dash=None):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    svg.add(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


t, Y = load("S_h0.005_Ap1e-11.npz")
keep = [i for i, x in enumerate(t) if x <= WINDOW[1]]
t, Y = [t[i] for i in keep], [Y[i] for i in keep]
comp = [y * math.exp(-W.real * x) for x, y in zip(t, Y)]
a, b = fit(t, comp, W.imag)
amp = math.hypot(a, b)
model = [(a * math.cos(W.imag * x) + b * math.sin(W.imag * x)) / amp for x in t]
resid = max(abs(c / amp - m) for x, c, m in zip(t, comp, model) if x >= WINDOW[0])

te, Ye = load("ellis_h0.005_Ap1e-12.npz")
ce = [(x, y * math.exp(-W_ELLIS * x)) for x, y in zip(te, Ye) if x <= 18.0]
level = sum(c for x, c in ce if x >= 8.0) / sum(1 for x, c in ce if x >= 8.0)

svg = Svg(900)
X, WID, H = 80, 790, 230


def shade(xm, y):
    svg.add(f'<rect x="{xm(WINDOW[0]):.1f}" y="{y}" width="{xm(WINDOW[1]) - xm(WINDOW[0]):.1f}" height="{H}" '
            f'fill="{GRID}" opacity="0.45"/>')


top = caption(svg, 16, 24, "S at m = 0.3: |Y| at the throat",
              "Y = δr − (ρR/√2) δφ, the departure from the static member; h = 0.005. The shaded span is the fit window.")
xm, ym = axes(svg, X, top, WID, H, (0, 46), (-13, -4), "Killing time t (a = 1)", "|Y| (units of a)",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"1e{v:.0f}")
shade(xm, top)
polyline(svg, [(xm(x), ym(math.log10(min(max(abs(y), 1e-13), 1e-4)))) for x, y in zip(t, Y)], SERIES[0])
envelope = [(x, math.log10(amp) + W.real * x / math.log(10)) for x in t]
polyline(svg, [(xm(x), ym(e)) for x, e in envelope if -13 <= e <= -4], SERIES[1], dash="6 4")
legend(svg, X + WID, top - 8, [("evolution", SERIES[0]), ("envelope e^(0.3984 t)", SERIES[1])])

top2 = caption(svg, 16, top + H + 66, "The growth divided out: Y e^(−Re W t)",
               "Each curve in units of its own amplitude. A real mode goes flat; a complex pair keeps oscillating.")
xm, ym = axes(svg, X, top2, WID, H, (0, 46), (-1.6, 1.6), "Killing time t (a = 1)", "Y e^(−Re W t) (amplitudes)",
              xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
shade(xm, top2)
polyline(svg, [(xm(x), ym(min(max(c / amp, -1.6), 1.6))) for x, c in zip(t, comp)], SERIES[0], width=2.4)
polyline(svg, [(xm(x), ym(m)) for x, m in zip(t, model) if x >= WINDOW[0]], SERIES[1], width=1.6, dash="6 4")
polyline(svg, [(xm(x), ym(min(max(c / level, -1.6), 1.6))) for x, c in ce], SERIES[-1], width=2.0)
legend(svg, X + WID, top2 - 8, [("S evolution", SERIES[0]), ("#223's W, amplitude and phase fitted", SERIES[1]),
                                ("Ellis (m = 0), W = 1.18197", SERIES[-1])])
peaks = [i for i in range(1, len(t) - 1) if t[i] > WINDOW[0] and model[i] >= model[i - 1] and model[i] > model[i + 1]]
if len(peaks) >= 2:
    p, q = peaks[0], peaks[1]
    y0 = ym(1.28)
    for x in (t[p], t[q]):
        svg.line(xm(x), ym(1.05), xm(x), y0 - 6, INK)
    svg.line(xm(t[p]), y0, xm(t[q]), y0, INK)
    svg.text((xm(t[p]) + xm(t[q])) / 2, y0 - 5, f"period {t[q] - t[p]:.2f} = 2π / 0.3872", size=11, fill=INK,
             anchor="middle", weight="bold")
callout(svg, xm(5.0), ym(comp[min(range(len(t)), key=lambda i: abs(t[i] - 5.0))] / amp), "the pulse arrives", dx=14, dy=34)

machine = host_specs() or "Raspberry Pi 5, 8 GB, Linux"
height = footnote(svg, ["bounce_evolve.py at 6121a35: S h = 0.005, A_p = 1e-11; Ellis h = 0.005, A_p = 1e-12"], machine, [],
                  top2 + H + 34, repo_url="https://github.com/nmoinvaz/negative-mass")
with open(os.path.join(HERE, "pair_in_time.svg"), "w") as f:
    f.write(svg.finish(height))

print(f"| quantity | value |\n|---|---|\n| fitted amplitude C of Y e^(-Re W t) | {amp:.4e} |")
print(f"| largest |Y e^(-Re W t)/C - #223's mode| in [12, 46] | {resid:.2e} |")
print(f"| largest |Y| in [0, 46] | {max(map(abs, Y)):.3e} |")
print(f"| Ellis: spread of Y e^(-1.18197 t)/level in [8, 18] | {max(abs(c / level - 1) for x, c in ce if x >= 8):.2e} |")
