"""List one winding2 continuity box at the star where a track was lost: the box encloses the last accepted root and the linear extrapolation
of the last two accepted roots to the lost alpha_0, built by #502's `boxes` rule (T.boxes) on a synthetic star record.
Usage: lost_probe_list.py TRACK.json LOST_ALPHA OUT.txt   (diagnostic of #505, not of record; the result is a count in a box, not a root)"""
import json, sys
av = sys.argv[1:]
sys.argv = sys.argv[:1]
import compact_polar_onset505 as O
tr = json.load(open(av[0]))
al = float(av[1])
acc = sorted((s for s in tr["stars"] if s.get("ok")), key=lambda s: s["alpha"])
if tr["dir"] == "down":
    acc = sorted((s for s in tr["stars"] if s.get("ok")), key=lambda s: s["alpha"])[:2]    # the two lowest accepted: last = lowest
    last, before = acc[0], acc[1]
else:
    acc = sorted((s for s in tr["stars"] if s.get("ok")), key=lambda s: s["alpha"])[-2:][::-1]
    last, before = acc[0], acc[1]
k = (al - last["alpha"]) / (last["alpha"] - before["alpha"])
x = [last["s"][i] + k * (last["s"][i] - before["s"][i]) for i in (0, 1)]
rec = {"zero": "s1", "stars": [{"ok": True, "alpha": al, "spec": f"a{al:.4f}", "s": x, "prev": last["s"]}], "bracket": None}
print(f"last accepted {last['alpha']}, before {before['alpha']}; extrapolated s({al}) = {x[0]:+.6e} {x[1]:+.9f}i")
txt = "".join(f"{n}|{c}\n" for n, c in O.box_jobs(rec, False, "diag_lost_"))
open(av[2], "w").write(txt)
print(txt, end="")
