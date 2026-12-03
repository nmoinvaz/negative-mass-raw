#!/usr/bin/env python3
"""Tables of the l = 3 diagnostics D6a, D6b, D6c (README Addendum 4) from logs/ell3/*.log.

usage: python3 scripts/table_d6.py   (from the folder I528-rpi5; prints markdown)
Reference zeros are those of Addendum 2 (#6's solver). A start with Im < 0.137 is matched to s_3a, otherwise to s_3b.
The D6a spread is the largest distance between the converged zeros of the starts of one cell.
The scan step is the distance between the zeros of successive cells of one scan, for the same start.
"""
import glob, os, re, sys

REF = {"3a": complex(-1.062289865e-07, 0.133217383804), "3b": complex(-8.968263267e-08, 0.138146034155)}
PAT = re.compile(r"NEWTON (\S+) .*? N=(\d+) L=([\d.]+) .*? start=(\S+)\s*converged=(\w+) its=(\d+) "
                 r"s = (\S+) (\S+)i \|ds\|=(\S+)")


def rows(prefix):
    out = []
    for f in sorted(glob.glob(os.path.join("logs", "ell3", prefix + "*.log"))):
        for ln in open(f):
            m = PAT.search(ln)
            if not m:
                continue
            tag, N, L, st, conv, its, re_, im_, ds = m.groups()
            s = complex(float(re_), float(im_))
            st_im = complex(st.replace("i", "j")).imag
            out.append(dict(tag=tag, N=int(N), L=float(L), start=st, conv=conv, its=int(its), s=s, ds=ds,
                            which="3a" if st_im < 0.137 else "3b"))
    return out


def fmt(r):
    d = r["s"] - REF[r["which"]]
    return (f"| {r['tag']} | {r['L']:g} | {r['N']} | {r['which']} | {r['start']} | {r['conv']} ({r['its']}) | "
            f"{r['s'].real:+.6e} | {r['s'].imag:.9f} | {abs(d):.2e} | {d.real:+.1e} | {d.imag:+.1e} |")


head = ("| tag | L | N | ref | start | converged (its) | Re s | Im s | dist ref | dRe | dIm |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|")

print("## D6a: spread over starts (largest distance between converged zeros of one cell)")
a = rows("D6a")
for tag in sorted({r["tag"] for r in a}):
    g = [r for r in a if r["tag"] == tag and r["conv"] == "yes"]
    n = len([r for r in a if r["tag"] == tag])
    sp = max((abs(x["s"] - y["s"]) for x in g for y in g), default=float("nan"))
    print(f"* {tag}: {len(g)} of {n} starts converged, spread {sp:.2e}")
print()
print(head)
for r in a:
    print(fmt(r))

for title, prefix, key, extra in (("D6b: N scan at L = 50", "D6b", "N", "D1_"), ("D6c: L scan at N = 541", "D6c", "L", "D1_")):
    print(f"\n## {title} (plus the D1 and D1b cells of Addendum 4)")
    rs = rows(prefix) + rows("D1_3a_L50_N441") + rows("D1b_3b_L50_N441") + rows("D1_3a_L60_N541") + rows("D1b_3b_L60_N541")
    # restrict the D1 cells to the scan (L = 50 for the N scan, N = 541 for the L scan)
    rs = [r for r in rs if (r["L"] == 50 if key == "N" else r["N"] == 541)]
    print(head)
    for w in ("3a", "3b"):
        g = sorted([r for r in rs if r["which"] == w], key=lambda r: r[key])
        prev = None
        for r in g:
            print(fmt(r) + (f"  step {abs(r['s'] - prev['s']):.2e}" if prev else ""))
            prev = r

print("\n## D7: L ladder at N = 9 L + 1 (four starts per cell; 3a and 3b by start)")
print(head)
for r in rows("D7"):
    print(fmt(r))
sys.exit(0)
