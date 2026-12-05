#!/usr/bin/env python3
"""Numbers for a progress post on #552, read from the raw folder and the process table: python3 scripts/post_numbers.py"""
import glob, json, os, re, subprocess
R = os.path.expanduser("~/Source/negative-mass-raw/I552-rpi5")
def last(name):
    tr = json.load(open(f"{R}/runs/{name}.json"))
    acc = [s for s in tr["stars"] if s.get("ok")]
    s = acc[-1]
    return tr, s, len(acc)
for nm in ("up_down5", "up_up"):
    if os.path.exists(f"{R}/runs/{nm}.json"):
        tr, s, n = last(nm)
        rej = [x for x in tr["attempts"] if not x.get("ok") and x.get("reason")]
        print(f"{nm}: {n} stars, newest {s['alpha']:.4f} Re s {s['s'][0]:+.4e} Im s {s['s'][1]:.7f}; {len(rej)} rejected attempts, lost {tr.get('lost_at')}, reached {tr.get('reached')}")
used = subprocess.run(["python3", f"{R}/scripts/compute_used.py"], capture_output=True, text=True).stdout.strip().splitlines()[-1]
print(used)
ps = subprocess.run("ps -eo pcpu,rss,cmd | grep compact_polar_upper552 | grep -v grep", shell=True, capture_output=True, text=True).stdout.splitlines()
print(f"{len(ps)} processes of mine, cpu {', '.join(l.split()[0] for l in ps)} %, rss {', '.join(str(int(l.split()[1]) // 1024) for l in ps)} MB; 15-min load {open('/proc/loadavg').read().split()[2]}")
