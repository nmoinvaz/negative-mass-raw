#!/usr/bin/env python3
"""#520: the tables of README part 4 and of the closing post, generated from runs/*.json.  Run from the raw folder: python3 scripts/part4_tables.py > runs/part4_tables.md"""
import json
import sys


def track():
    d = json.load(open("runs/real_track.json"))
    print("### Real track (ray D, `--variants=v8`)\n")
    print("| alpha_0 | Re s | Im s | 1 - w | Im s / (1 - w) | class | F7 spread |")
    print("|---------|------|------|-------|----------------|-------|-----------|")
    for st in d["stars"]:
        w = st["ident"]["w"]
        re, im = st["s"]
        sp = st.get("spread")
        print(f"| {st['alpha']:.4f} | {re:+.4e} | {im:.6f} | {1 - w:.4f} | {im / (1 - w):.4f} | {st.get('class', 'anchor')} | "
              f"{'' if sp is None else format(sp, '.2e')} |")
    print(f"\nbracket {d['bracket']}, reached {d['reached']}, lost_at {d['lost_at']}, given_up_at {d['given_up_at']}, reason {d['reason']}\n")


def x1():
    print("### X1: ray root against the old (theta = 0) D\n")
    print("| alpha_0 | abs(ray - old) | abs(old - s0) | abs(D_0(s0)) / abs(D_0(s0 + 1e-3)) | old secant evals | old secant seconds | old abs(D_0) at its end |")
    print("|---------|----------------|---------------|--------------------------------------|------------------|--------------------|-------------------------|")
    for p in ("runs/xcheck_1.0150.json", "runs/xcheck_1.0137_1.0131.json", "runs/xcheck_1.0118.json", "runs/xcheck_1.0112.json",
              "runs/xcheck_1.0100.json"):
        for r in json.load(open(p)):
            o, y = r["old"], r["ray"]
            s0 = complex(*r["s0"])
            ro, ol = complex(*y["s"]), complex(*o["s"])
            print(f"| {r['alpha']:.4f} | {abs(ro - ol):.2e} | {abs(ol - s0):.2e} | {o['absD_s0'] / o['absD_ref']:.2e} | {o['nD']} | {o['sec']:.0f} | {o['absD']:.1e} |")
    print()


def k1():
    print("### K1: k- on the physical branch and the rotated rates\n")
    print("| alpha_0 | Re k- | Im k- | Re(k+ e^(-i theta)) | Re(k- e^(-i theta)) | ray length T (scalar) |")
    print("|---------|-------|-------|---------------------|---------------------|-----------------------|")
    for r in json.load(open("runs/kmin_real.json")):
        print(f"| {r['alpha']:.4f} | {r['km'][0]:+.4f} | {r['km'][1]:+.4f} | {r['re_kp_e']:+.4f} | {r['re_km_e']:+.4f} | {r['Ts']:.1f} |")
    print()


if __name__ == "__main__":
    track()
    x1()
    k1()
    sys.exit(0)
