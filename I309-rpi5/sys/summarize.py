#!/usr/bin/env python3
"""summarize.py   from the folder above: compares every new_* job with its baseline and writes cmp_<job>.txt and
compare_summary.md. Exit 1 when a feature-off (`off`) comparison differs, apart from walkdump's two planted walks."""
import filecmp, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(here))
PLANTED = {"flip_side a fi=1 c=0", "n-drift a fi=1 c=0"}


def text(path):
    return open(path).read() if os.path.exists(path) else None


def rc(job):
    t = text(f"{job}.rc")
    return "-" if t is None else t.strip()


def cpu(job):
    t = text(f"{job}.log")
    if t is None or rc(job) == "-":
        return None
    u = re.search(r"User time \(seconds\): ([\d.]+)", t)
    s = re.search(r"System time \(seconds\): ([\d.]+)", t)
    return float(u[1]) + float(s[1]) if u and s else None


def checks(job):
    t = text(f"{job}.log") or ""
    m = re.search(r"^checks: (\d+) passed, (\d+) failed (\[.*?\])", t, re.M)
    if not m:
        return "-"
    s = f"{m[1]} of {int(m[1]) + int(m[2])}" + (f", fails {m[3]}" if int(m[2]) else "")
    fired = len(re.findall(r"^\[FIRED\]", t, re.M))
    other = len(re.findall(r"^\[(?:SILENT|EXTRA)\]", t, re.M))
    return s + (f"; controls {fired} of {fired + other}" if fired + other else "")


def run(args, out):
    p = subprocess.run(args, capture_output=True, text=True)
    with open(out, "a") as fh:
        fh.write(f"$ {' '.join(os.path.relpath(a) if a.startswith('/') else a for a in args)}\n{p.stdout}{p.stderr}exit {p.returncode}\n")
    return p.returncode, p.stdout


def compare(arm, what):
    base, new = f"base_{arm}_{what}", f"new_{arm}_{what}"
    if rc(new) == "-":
        return "not run"
    out = f"cmp_{new}.txt"
    open(out, "w").close()
    py = [sys.executable, "-I"]
    if what == "walkdump":
        _, so = run(py + ["sys/compare_walkdump.py", f"{base}.log", f"{new}.log"], out)
        names = set(re.findall(r"^  (.+?): steps ", so, re.M))
        head = so.splitlines()[0]
        same_kind = re.search(r"differ (\d+) \(outcome kind unchanged in (\d+)\)", head)
        ok = names <= PLANTED and same_kind[1] == same_kind[2]
        return head + ("" if not names else ("; only the two planted walks" if ok else ""))
    if what == "bin":
        files = sorted(f for f in os.listdir(f"bin_base_{arm}") if f.endswith(".out"))
        bad = [f for f in files if not filecmp.cmp(f"bin_base_{arm}/{f}", f"bin_new_{arm}/{f}", shallow=False)]
        with open(out, "a") as fh:
            fh.write(f"files {len(files)}, differ {bad}\n")
        return f"{len(files)} files, {len(files) - len(bad)} byte-identical" + (f"; differ: {', '.join(bad)}" if bad else "")
    dumps = [f"dump_{base}", f"dump_{new}"] if what == "offgrid" else []
    r1, so = run(py + ["sys/compare_run.py", f"{base}.log", f"{new}.log"] + dumps, out)
    n = re.search(r"log lines compared: (\d+); gated differences: (\d+)", so)
    s = f"{n[2]} gated differences in {n[1]} lines"
    d = re.search(r"dump: (\d+) files, (\d+) records.*?files missing in the run: (\d+); eta\* differing in the 10 printed digits: (\d+), "
                  r"largest relative difference of any eta\* (\S+?);", so)
    if d:
        s += f"; dump {d[2]} records, {d[3]} files missing, {d[4]} eta* differ, largest rel. {d[5]}"
    s += f"; exit {r1}"
    if what != "offgrid":
        _, so = run(["bash", "sys/compare_ctl_dirs.sh", f"ctl_{base}", f"ctl_{new}"], out)
        s += "; " + so.strip().splitlines()[-1]
    return s


rows, failed = [], []
for arm in ["off", "on"]:
    for what in ["walkdump", "bin", "offgrid", "global", "loglog"]:
        new = f"new_{arm}_{what}"
        base = f"cost_base_{arm}_{what}" if what == "walkdump" else f"base_{arm}_{what}"
        cmp = compare(arm, what)
        a, b = cpu(base), cpu(new)
        cost = f"{100 * (b - a) / a:+.1f}% ({a:.0f} s to {b:.0f} s)" if a and b else "-"
        rows.append(f"| {arm} | {what} | {rc(f'base_{arm}_{what}')} / {rc(new)} | {checks(f'base_{arm}_{what}')} | {checks(new)} | {cmp} | {cost} |")
        if arm == "off" and cmp != "not run":
            ok = (("only the two planted walks" in cmp or "walks that differ 0 " in cmp) if what == "walkdump" else
                  ("differ:" not in cmp) if what == "bin" else
                  (" 0 gated differences" in " " + cmp and "exit 0" in cmp and (what == "offgrid" or ("missing: 0;" in cmp and "codes that differ: 0" in cmp))))
            if not ok:
                failed.append(new)
md = ["| arm | job | exit, base / new | checks, base | checks, new | comparison | CPU time, new against base |", "|---|---|---|---|---|---|---|"] + rows
open("compare_summary.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))
print("feature-off comparisons that differ:", failed or "none")
sys.exit(1 if failed else 0)
