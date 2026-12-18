#!/usr/bin/env python3
"""Five-line status for the hourly issue posts of I45-rpi5, from the logs and the process table only.

    python3 status_I45.py
"""
import glob
import json
import os
import subprocess

RAW = os.path.dirname(os.path.abspath(__file__))
WT = os.path.expanduser("~/Source/negative-mass-i45")
H = {"2e-4": 0.58, "1e-4": 1.31, "5e-5": 2.62}   # CPU hours of one family at that dx (pilot projection)


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()


def jsonl_state(path):
    recs = [json.loads(x) for x in open(path) if x.strip()]
    ev = [r for r in recs if r.get("kind") == "eval"]
    done = any(r.get("kind") == "result" for r in recs)
    return len(ev), sum(r["wall"] for r in ev), done


jobs = [l.split("|")[0] for l in open(os.path.join(RAW, "jobs.txt")) if l.strip()]
finished = [j for j in jobs if os.path.exists(os.path.join(RAW, "d4", "done", j + ".rc"))]
bad = [j for j in finished if open(os.path.join(RAW, "d4", "done", j + ".rc")).read().strip() != "0"]
running = sh("ps -eo args | grep -E '^/.*python (-u )?(admix_bisect|check_admix)\\.py' | grep -v grep")
run_lines = []
for line in running.splitlines():
    kind = "check_admix " + line.split("check_admix.py ")[1].split()[0] if "check_admix.py" in line else None
    if kind is None:
        name = [t for t in line.split() if t.startswith("--out=")]
        kind = os.path.basename(name[0][6:]).replace(".jsonl", "") if name else "admix_bisect"
    run_lines.append(kind)
pend = [j for j in jobs if j not in finished and j.split("_dx")[0] and not any(j in r for r in run_lines)]
cpu_left = sum(H[j.split("_dx")[1]] for j in pend)
planted = ""
pl = os.path.join(RAW, "planted", "planted.log")
if os.path.exists(pl):
    rows = [l for l in open(pl) if l.startswith(("PASS planted", "FAIL planted"))]
    planted = f"planted points {sum(l.startswith('PASS') for l in rows)} PASS {sum(l.startswith('FAIL') for l in rows)} FAIL (of 6)"
rss = sh("ps -eo rss,args | grep -E 'python (-u )?(admix_bisect|check_admix)\\.py' | grep -v grep | awk '{s+=$1} END {print s/1024}'")
mem = sh("free -m | awk '/Mem:/ {print $7}'")
load = open("/proc/loadavg").read().split()[:3]
print(f"state: running {', '.join(run_lines) or 'none'}; finished {len(finished)} of {len(jobs)} D = 4 jobs"
      f"{' (nonzero rc: ' + ', '.join(bad) + ')' if bad else ''}; {planted or 'planted not started'}")
print(f"ETA: {cpu_left:.1f} CPU h of D = 4 jobs not yet started, plus the running ones")
print(f"cpu {', '.join(load)} (1, 5, 15 min load); memory: my processes {float(rss or 0):.0f} MB rss, {mem} MB available")
print(f"newest commits: repo {sh('git -C ' + WT + ' log --oneline -1')}; raw {sh('git -C ' + RAW + ' log --oneline -1')}")
