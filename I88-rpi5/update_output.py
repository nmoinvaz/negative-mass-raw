#!/usr/bin/env python3
"""Add the fns11 section and replace the controls section of notes/warp/frank_loss_output.txt (#88).

usage: update_output.py <repo-output-file> <raw run dir>
Wall time and maximum resident set size come from the /usr/bin/time -v files, in the Mac file's style.
"""
import re
import sys
from pathlib import Path

out = Path(sys.argv[1])
run = Path(sys.argv[2])
MACHINE = ("# rpi5-ubuntu (Raspberry Pi 5, aarch64, Linux 7.0.0-1024-raspi), 2026-12-19; "
           "Python 3.14.10, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0")


def timing(name):
    t = (run / f"{name}.time").read_text()
    w = re.search(r"Elapsed \(wall clock\) time.*: (?:(\d+):)?(\d+):([\d.]+)", t)
    h, m, s = int(w.group(1) or 0), int(w.group(2)), float(w.group(3))
    kb = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", t).group(1))
    return h * 3600 + m * 60 + s, kb / 1048576


def section(name, cmd):
    log = (run / f"{name}.log").read_text().rstrip("\n")
    secs, gib = timing(name)
    return (f"######## python notes/warp/frank_loss.py {cmd}\n{MACHINE}\n{log}\n"
            f"  wall time {secs:.2f} s\n  maximum resident set size {gib:.2f} GiB\n")


txt = out.read_text()
ctl = "######## python notes/warp/frank_loss.py --controls\n"
i = txt.index(ctl)
head, old_controls = txt[:i], txt[i:]
assert "--part=fns11" not in head, "fns11 section already present"
assert old_controls.count("########") == 1
head = head.replace("# notes/warp/frank_loss.py output, issue #63\n", "# notes/warp/frank_loss.py output, issues #63 and #88\n", 1)
old_line = "# mac (Apple M5), 2026-11-13; Python 3.14.7, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0\n"
assert head.count(old_line) == 1
new_lines = (
    "# Machines: every section from `--part=reduce,fl,vc,planted` through `--Ns=128 ... --L=16` came from\n"
    "#   mac (Apple M5), 2026-11-13; Python 3.14.7, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0\n"
    "# and ran under `nice -n 10 /usr/bin/time -l`. The sections `--part=fns11` and `--controls` came from\n"
    f"#   rpi5-ubuntu (Raspberry Pi 5, aarch64, Linux 7.0.0-1024-raspi), 2026-12-19; Python 3.14.10, numpy 2.5.4,\n"
    "#   scipy 1.18.1, sympy 1.14.0\n"
    "# and ran under `nice -n 10 /usr/bin/time -v` with OMP_NUM_THREADS=1 and OPENBLAS_NUM_THREADS=1; each of them\n"
    "# carries its own machine line.\n"
)
head = head.replace(old_line, new_lines, 1)
head = head.replace(
    "# Each section is one run from the repository root under `nice -n 10 /usr/bin/time -l`:\n",
    "# Each section is one run from the repository root under `nice -n 10 /usr/bin/time`:\n", 1)
head = head.replace(
    "# Of the time -l block only the wall time and the maximum resident set size are kept.\n",
    "# Of the time block only the wall time and the maximum resident set size are kept.\n", 1)
new = head + section("fns11", "--part=fns11") + "\n" + section("controls", "--controls")
out.write_text(new)
print(f"wrote {out}: {new.count(chr(10))} lines")
