#!/usr/bin/env python3
"""jhash_compare.py BIN [BIN ...] [--mutate=NAME] [--cases=l,l,...] [--out=FILE]: the bits of J's table of several taylor_polar binaries.

Written for #288 (criterion C1b, DESIGN.md) before any run of record. For each case of s3_steps.py (l = 2 to 6 on [5e-4, 34.7], l = 2 on
[1.5e-3, 24.6]) every binary runs `jtablehash` (FNV-1a 64 over x0, x1 and the hi and lo word of every coefficient of J0 and J1, one hash per
step and one per table). Equal when the head (steps, pattern, linear_defect, table hash) and every per-step hash are equal.
`--mutate=NAME` passes mutate=NAME to the last binary only (a control: it must differ). `--cases=2,6` runs the cases with those l (the first
range of each). The hash is checked first against a planted truth: `jtablehash selftest=1` must print the published FNV-1a 64 of "a" and "foobar",
which this script also computes by its own code.
Exit 0: every case equal and the selftest right. Exit 1 otherwise. Exit 2: usage.
"""
import json
import os
import subprocess
import sys

HERE = os.environ["TP_NONRADIAL"]
sys.path.insert(0, HERE)
import taylor_polar as tp  # noqa: E402

CASES = [(l, 5e-4, 34.7) for l in (2, 3, 4, 5, 6)] + [(2, 1.5e-3, 24.6)]


def fnv(b):
    h = 0xcbf29ce484222325
    for x in b:
        h = ((h ^ x) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return f"{h:016x}"


def run(binpath, mutate=None, **kw):
    args = [binpath, "jtablehash"] + [f"{k}={v}" for k, v in kw.items()]
    if mutate:
        args.append(f"mutate={mutate}")
    p = subprocess.run(["nice", "-n", "10"] + args, capture_output=True, text=True, env=dict(os.environ, RAYON_NUM_THREADS="2"), cwd=HERE)
    if p.returncode:
        raise RuntimeError(f"{' '.join(args)[:200]} exited {p.returncode}: {p.stderr[-400:]}")
    recs = [json.loads(x) for x in p.stdout.splitlines() if x.startswith("{")]
    return recs[0], recs[1:]


def main(argv):
    mutate, cases, out, bins = None, CASES, None, []
    for a in argv[1:]:
        if a.startswith("--mutate="):
            mutate = a.split("=", 1)[1]
        elif a.startswith("--cases="):
            ls = [int(x) for x in a.split("=", 1)[1].split(",")]
            cases = [c for c in CASES if c[0] in ls and c[1] == 5e-4]
        elif a.startswith("--out="):
            out = a.split("=", 1)[1]
        else:
            bins.append(a)
    if len(bins) < 2:
        print(__doc__)
        return 2
    ok_all = True
    want = {"a": fnv(b"a"), "foobar": fnv(b"foobar")}
    assert want == {"a": "af63dc4c8601ec8c", "foobar": "85944171f73967e8"}, want
    for b in bins:
        p = subprocess.run([b, "jtablehash", "selftest=1"], capture_output=True, text=True, cwd=HERE)
        got = json.loads([x for x in p.stdout.splitlines() if x.startswith("{")][0])
        good = got["a"] == want["a"] and got["foobar"] == want["foobar"]
        ok_all &= good
        print(f"selftest {os.path.basename(b)}: a {got['a']} foobar {got['foobar']} (published {want['a']}, {want['foobar']}) -> {'ok' if good else 'FAIL'}", flush=True)
    p = subprocess.run(["nice", "-n", "10", bins[0], "star"] + [f"{k}={v}" for k, v in tp.MODEL.items()], capture_output=True, text=True, cwd=HERE)
    st = json.loads([x for x in p.stdout.splitlines() if x.startswith("{")][0])
    star = dict(tp.MODEL, pc=st["pc"], zc=st["zc"])
    lines = []
    for l, rmin, rmax in cases:
        res = []
        for i, b in enumerate(bins):
            res.append(run(b, mutate=mutate if i == len(bins) - 1 else None, l=l, rmin=rmin, rmax=rmax, **star))
        h0, r0 = res[0]
        same_head = [all(h[k] == h0[k] for k in ("l", "nb", "steps", "pattern", "linear_defect", "hash")) for h, _ in res]
        same_steps = [len(r) == len(r0) and sum(1 for p_, q_ in zip(r, r0) if p_ == q_) for _, r in res]
        ok = all(same_head) and all(s == len(r0) for s in same_steps)
        ok_all &= ok
        msg = (f"l = {l} [{rmin}, {rmax}]: steps {[h['steps'] for h, _ in res]}; table hash {[h['hash'] for h, _ in res]}; "
               f"steps with equal x0, x1 and hash against the first binary {[s if s is not False else 0 for s in same_steps]} of {len(r0)} -> {'equal' if ok else 'DIFFER'}")
        print(msg, flush=True)
        lines.append(msg)
    print(f"SUMMARY: {'every case equal' if ok_all else 'some case differs'}; binaries {[os.path.basename(b) for b in bins]}, mutate (last binary) = {mutate}")
    if out:
        open(out, "w").write("\n".join(lines) + "\n")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
