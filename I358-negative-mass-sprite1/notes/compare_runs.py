#!/usr/bin/env python3
"""Compare two labelled runs of the crates' drivers (run_crates.sh): the per-check logs of LABEL_A against LABEL_B.

    compare_runs.py RAWDIR A B [--out=FILE]

Rules (NOTE.md 1.7, amended in 1.11): timing fields are masked; every other number token is compared. Equal as a string:
identical. Otherwise r = |a - b| / max(|a|, |b|) is recorded. A change is *roundoff* if r <= 1e3 u, u by the printed
digits of the shorter token (<= 17 digits: 2^-52; <= 34: 2^-104; more: 2^-208), or if both tokens are at most 1e3 u in
modulus and |a - b| <= 1e3 u (two error estimates at the noise floor). A changed line text, a changed PASS/FAIL verdict
or a changed exit code is a structural difference. Exit 1 when any structural or non-roundoff difference exists.
"""
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 200
NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
MASKS = [re.compile(p) for p in (
    r'"wall":[\d.eE+-]+', r"\(\d+ s\)", r"\b\d+(\.\d+)? s\b", r"\b\d+(\.\d+)?s\b", r"\bload [\d.]+[^;]*", r"start \d{4}-\d\d-\d\d \d\d:\d\d:\d\d", r"load average [\d.]+", r"\bin [\d.]+ s\b", r"exit \d+ \d+ s", r'"t_[a-z_]+":[\d.eE+-]+',
    r"\d+ passed, \d+ failed[^\n]*; \d+ s", r'"secs?":[\d.eE+-]+', r'"time[a-z_]*":[\d.eE+-]+', r'"elapsed[a-z_]*":[\d.eE+-]+',
)]
U = {17: 2.0 ** -52, 34: 2.0 ** -104, 10 ** 9: 2.0 ** -208}


def digits(tok):
    m = re.sub(r"[eE].*", "", tok).lstrip("+-").replace(".", "").lstrip("0")
    return len(m)


def unit(a, b):
    d = min(digits(a), digits(b))
    for k in sorted(U):
        if d <= k:
            return U[k]


def mask(line):
    for m in MASKS:
        line = m.sub("#", line)
    return line


def compare(la, lb):
    """differences between two lists of lines: (kind, line number, detail...)"""
    out = []
    ident = 0
    if len(la) != len(lb):
        out.append(("structure", 0, f"{len(la)} lines against {len(lb)}"))
    for i, (a, b) in enumerate(zip(la, lb), 1):
        a, b = mask(a), mask(b)
        ta, tb = NUM.findall(a), NUM.findall(b)
        sa, sb = NUM.sub("N", a), NUM.sub("N", b)
        if sa != sb or len(ta) != len(tb):
            out.append(("structure", i, f"{sa[:100]!r} / {sb[:100]!r}"))
            continue
        for x, y in zip(ta, tb):
            if x == y:
                ident += 1
                continue
            if re.fullmatch(r"[-+]?\d+", x) and re.fullmatch(r"[-+]?\d+", y):
                out.append(("count", i, x, y, abs(int(x) - int(y)) / max(abs(int(x)), abs(int(y))), 0.0))
                continue
            fx, fy = Decimal(x), Decimal(y)
            den = max(abs(fx), abs(fy))
            r = float(abs(fx - fy) / den) if den else 0.0
            u = unit(x, y)
            noise = float(max(abs(fx), abs(fy))) <= 1e3 * u and float(abs(fx - fy)) <= 1e3 * u
            kind = "roundoff" if (r <= 1e3 * u or noise) else "not-roundoff"
            out.append((kind, i, x, y, r, u))
    return out, ident


def main():
    raw, a, b = sys.argv[1:4]
    outf = next((s.split("=", 1)[1] for s in sys.argv[4:] if s.startswith("--out=")), None)
    names = sorted(f[len(f"crate_{a}_"):-4] for f in os.listdir(raw) if f.startswith(f"crate_{a}_") and f.endswith(".log"))
    rows, bad, total_ident, total_round = [], 0, 0, 0
    for n in names:
        fa, fb = os.path.join(raw, f"crate_{a}_{n}.log"), os.path.join(raw, f"crate_{b}_{n}.log")
        if not os.path.exists(fb):
            rows.append(f"{n}\tMISSING in {b}")
            bad += 1
            continue
        la, lb = open(fa).read().splitlines(), open(fb).read().splitlines()
        ea, eb = la[-1].split()[:2], lb[-1].split()[:2]
        la, lb = la[:-1], lb[:-1]
        d, ident = compare(la, lb)
        total_ident += ident
        verdict_a = [l.split(":")[0] + l.split(":")[1].split()[0] for l in la if l.startswith("CHECK") and ":" in l]
        verdict_b = [l.split(":")[0] + l.split(":")[1].split()[0] for l in lb if l.startswith("CHECK") and ":" in l]
        nr = sum(1 for x in d if x[0] == "roundoff")
        nn = sum(1 for x in d if x[0] == "not-roundoff")
        ns = sum(1 for x in d if x[0] == "structure")
        nc = sum(1 for x in d if x[0] == "count")
        total_round += nr
        flag = "OK"
        if ea != eb or verdict_a != verdict_b or nn or ns:
            flag = "DIFF"
            bad += 1
        rows.append(f"{n}\t{flag}\texit {ea[1]}/{eb[1]}\tverdicts {'equal' if verdict_a == verdict_b else 'DIFFER'}\tidentical {ident}\troundoff {nr}\tcount-changes {nc}\tnot-roundoff {nn}\tstructure {ns}")
        for x in d:
            if x[0] == "roundoff":
                rows.append(f"    roundoff line {x[1]}: {x[2]} -> {x[3]}  r={x[4]:.2e} (1e3u={1e3 * x[5]:.1e})")
            elif x[0] == "count":
                rows.append(f"    count line {x[1]}: {x[2]} -> {x[3]}  r={x[4]:.2e}")
            elif x[0] == "not-roundoff":
                rows.append(f"    NOT-ROUNDOFF line {x[1]}: {x[2]} -> {x[3]}  r={x[4]:.2e} (1e3u={1e3 * x[5]:.1e})")
            else:
                rows.append(f"    STRUCTURE line {x[1]}: {x[2]}")
    rows.append(f"TOTAL logs {len(names)}, number tokens identical {total_ident}, roundoff {total_round}, logs with a difference {bad}")
    text = "\n".join(rows)
    print(text)
    if outf:
        open(outf, "w").write(text + "\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
