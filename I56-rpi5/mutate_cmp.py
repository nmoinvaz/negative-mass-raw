#!/usr/bin/env python3
"""Second control for cmp_scans.py (the first is its --selftest, which drops a root).

    python mutate_cmp.py STORED RERUN [OUTDIR]

Writes two copies of RERUN into OUTDIR (default ./mutate): one with the lowest root of the first row that has one
scaled by 1 + 1e-4 (5x the comparer's rtol of 2e-5, so a value change must fire), one with that root flagged '?'
(json: ok false). Runs cmp_scans.py STORED on RERUN and on both copies. Exit 0 only if both copies fail the
comparison (cmp_scans exit 1). The real pair's own exit code is printed, not required.
"""
import json, os, re, subprocess, sys

PY = sys.executable
HERE = os.path.dirname(os.path.abspath(__file__))
CMP = os.environ.get("CMP", os.path.expanduser("~/Source/negative-mass-i56/phase2/radial/cmp_scans.py"))
SCALE = 1 + 1e-4


def fmt_like(tok, v):
    mant = tok.lower().partition("e")[0]
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return f"{v:.{dec}e}" if "e" in tok.lower() else f"{v:.{dec}f}"


def mutate_text(text, mode):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.search(r"sigma2=\[('([^']*)')", line)
        if m:
            tok = m.group(2)
            new = tok.rstrip("?") + "?" if mode == "flag" else fmt_like(tok.rstrip("?"), float(tok.rstrip("?")) * SCALE) + ("?" if tok.endswith("?") else "")
            lines[i] = line[:m.start(1)] + "'" + new + "'" + line[m.end(1):]
            return "\n".join(lines) + "\n"
        m = re.match(r"^(\d\.\d+ [+-]\d\.\d+ \d\.\d+ )([+-]\d\.\d+e[+-]\d+)\s*$", line)
        if m:
            if mode == "flag":
                continue  # crossing.py rows carry no flag; the scale mutation covers them
            lines[i] = m.group(1) + fmt_like(m.group(2), float(m.group(2)) * SCALE)
            return "\n".join(lines) + "\n"
    return None


def mutate_json(text, mode):
    rows = json.loads(text)
    for r in rows:
        if r["roots"]:
            x, ok = r["roots"][0]
            r["roots"][0] = [x * SCALE, ok] if mode == "scale" else [x, False]
            return json.dumps(rows, indent=1)
    return None


def run(stored, rerun):
    p = subprocess.run([PY, CMP, stored, rerun], capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    stored, rerun = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "mutate")
    os.makedirs(out, exist_ok=True)
    text = open(rerun, encoding="utf-8", errors="replace").read()
    base = os.path.basename(rerun)
    rc0, _ = run(stored, rerun)
    print(f"real pair {os.path.basename(stored)} vs {base}: exit {rc0}")
    ok = True
    for mode in ("scale", "flag"):
        new = (mutate_json if text.lstrip().startswith("[") else mutate_text)(text, mode)
        if new is None:
            print(f"  {mode}: not applicable to this format or no root")
            continue
        path = os.path.join(out, f"{mode}_{base}")
        open(path, "w").write(new)
        rc, so = run(stored, path)
        fired = rc == 1
        ok &= fired
        print(f"  {mode}: {'FIRED' if fired else 'DID NOT FIRE'} (exit {rc}): {so.splitlines()[0]}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
