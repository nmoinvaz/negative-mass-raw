#!/usr/bin/env python3
"""Progress post of I527-rpi5 from the logs: at most 5 lines (state, ETA, cpu and memory, newest commits).
usage: status527.py [--note="one line of state"]"""
import os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.expanduser("~/Source/negative-mass-i527")
RAW = os.path.dirname(HERE)


def sh(cmd, cwd=None):
    return subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True).stdout.strip()


def queue():
    started, ended = {}, {}
    for ln in open(os.path.join(HERE, "queue.log")):
        m = re.match(r"(\S+) (start|end) (\S+)(?: rc=(\d+))?", ln)
        if not m:
            continue
        t, what, name, rc = m.groups()
        (started if what == "start" else ended)[name] = (t, rc)
    return started, ended


def main():
    note = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--note=")), "")
    started, ended = queue()
    run = [n for n in started if n not in ended and not n.startswith(("dev", "plant"))]
    done = [f"{n} rc {ended[n][1]}" for n in ended if not n.startswith(("dev", "plant"))]
    lines = [f"State: {note or 'running'}; running: {', '.join(run) or 'none'}; finished: {', '.join(done) or 'none'}."]
    eta = []
    for n in run:
        t0 = time.mktime(time.strptime(started[n][0][:19], "%Y-%m-%dT%H:%M:%S"))
        eta.append(f"{n} {int((time.time() - t0) / 60)} min in")
    lines.append("ETA: " + ("; ".join(eta) if eta else "none pending") + " (no estimate before a job's first edge is logged).")
    ps = sh("ps -eo pcpu,rss,args --sort=-pcpu | grep 'compact_polar_\\|winding' | grep -v grep | head -4")
    cpu = sum(float(x.split()[0]) for x in ps.splitlines()) if ps else 0.0
    rss = sum(int(x.split()[1]) for x in ps.splitlines()) / 1024 if ps else 0.0
    free = sh("free -m | awk '/Mem:/ {print $3\"/\"$2}'")
    lines.append(f"CPU {cpu:.0f}% and RSS {rss:.0f} MB in my jobs; machine memory {free} MB, load {open('/proc/loadavg').read().split()[0]}.")
    lines.append(f"Newest commits: {sh('git log -1 --format=%h', REPO)} (branch wip/i527-crossing), raw {sh('git log -1 --format=%h -- I527-rpi5', RAW)} (I527-rpi5).")
    print("\n".join(lines))


main()
