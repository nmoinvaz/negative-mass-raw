"""assemble_output.py OUT [CODEHASH]: order10_output.txt of the code repository from the logs of the runs of record, in order, and the summaries of the control runs"""
import glob
import os
import re
import subprocess
import sys

d = os.path.dirname(os.path.abspath(__file__))
names = ["run_01_sym_struct_cache_ckpt_zv_table", "run_02_evals_G1", "run_03_evals_G2", "run_04_evals_B", "run_05_values_remainder", "run_06a_pslq_F", "run_06b_pslq_X1", "run_06c_pslq_X2", "run_06d_pslq_X3",
         "dev_13_planted_pslq_F_X1", "run_06x_planted_X2", "run_06x_planted_X3", "run_07_closed8"]
runs = [r for r in names if os.path.exists(f"{d}/{r}.rc")]
code = sys.argv[2] if len(sys.argv) > 2 else "CODEHASH"
out = ["# Output of order10.py of record: negative-mass-raw/I440-dh610/" + " ".join(runs) + ", concatenated in this order, then the summaries of the control runs. "
       "See omega8.md and the raw README. dev_13 is the run of record of PX1 (README, A1); its PF1 .. PF8m lines repeat run_06a's planted checks and are counted twice in the totals.",
       f"# Code: order10.py of wip/i440-omega8 (see the raw README, Results of record); {code}.", ""]
npass = nfail = 0
failed = []


def wall(t):
    m = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): ([\d:.]+)", t).group(1)
    parts = [float(x) for x in m.split(":")]
    s = 0.0
    for x in parts:
        s = s * 60 + x
    return s


for r in runs:
    rc = open(f"{d}/{r}.rc").read().strip()
    t = open(f"{d}/{r}.time").read()
    w = wall(t)
    rss = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", t).group(1))
    env = open(f"{d}/{r}.env").read().split("\n")
    h, m, s = int(w // 3600), int(w % 3600 // 60), w % 60
    out.append(f"=== {r}: exit {rc}, wall {h}:{m:02d}:{s:05.2f}, peak RSS {rss} kB, started {env[0]}")
    log = open(f"{d}/{r}.log").read().rstrip("\n").split("\n")
    out.extend(log)
    out.append("")
    for line in log:
        mm = re.match(r"(PASS|FAIL)    (\S+):", line)
        if mm:
            npass += mm.group(1) == "PASS"
            nfail += mm.group(1) == "FAIL"
            if mm.group(1) == "FAIL":
                failed.append(mm.group(2))
out.append(f"=== totals of the runs of record: {npass} PASS, {nfail} FAIL of {npass + nfail} checks; FAIL: {' '.join(failed) or 'none'}")
out.append("")
for pre, decl in (("ctl_chk", "declared_chk.json"), ("ctl_zvc", "declared_zvc.json"), ("ctl_t1", "declared_t1.json"), ("ctl_t2", "declared_t2.json"), ("ctl_t2b", "declared_t2b.json"), ("ctl_t2c", "declared_t2c.json"),
                  ("ctl_st", "declared_st.json")):
    if os.path.exists(f"{d}/{decl}"):
        s = subprocess.run([sys.executable, f"{d}/ctl_summary.py", pre, "--declared", f"{d}/{decl}"], capture_output=True, text=True).stdout
        out.append(f"=== control runs {pre}_* against {decl}")
        out.extend(s.rstrip("\n").split("\n"))
        out.append("")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
print(len(out), "lines;", npass, "PASS", nfail, "FAIL")
