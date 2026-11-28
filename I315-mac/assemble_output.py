"""assemble_output.py OUT [CODEHASH]: order9_output.txt of the code repository from the logs of the runs of record, in order, and the summaries of the control runs"""
import os
import re
import subprocess
import sys

d = os.path.dirname(os.path.abspath(__file__))
runs = [r for r in ("run_01_sym_struct_cache_zv_table", "run_02_evals_G1", "run_03_evals_G2", "run_04_evals_B", "run_05_values_remainder", "run_06a_pslq_F", "run_06b_pslq_X1",
                    "run_06c_pslq_X2", "run_06d_pslq_X3", "run_06e_pslq_XF_planted_only", "run_07_closed7") if os.path.exists(f"{d}/{r}.rc")]
code = sys.argv[2] if len(sys.argv) > 2 else "CODEHASH"
out = ["# Output of order9.py of record: negative-mass-raw/I315-mac/" + " ".join(runs) + ", concatenated in this order, then the summaries of the control runs. "
       "See omega7.md and the raw README.",
       f"# Code: order9.py of wip/i315-omega7 (see the raw README, Results of record); {code}.", ""]
npass = nfail = 0
failed = []
for r in runs:
    rc = open(f"{d}/{r}.rc").read().strip()
    t = open(f"{d}/{r}.time").read()
    wall = float(re.search(r"([\d.]+)\s+real", t).group(1))
    rss = int(re.search(r"(\d+)\s+maximum resident set size", t).group(1)) // 1024
    env = open(f"{d}/{r}.env").read().split("\n")
    h, m, s = int(wall // 3600), int(wall % 3600 // 60), wall % 60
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
for pre, decl in (("ctl_chk", "declared_chk.json"), ("ctl_zvc", "declared_zvc.json"), ("ctl_t1", "declared_t1.json"), ("ctl_t2", "declared_t2.json"), ("ctl_t2b", "declared_t2b.json"),
                  ("ctl_st", "declared_st.json")):
    if os.path.exists(f"{d}/{decl}"):
        s = subprocess.run([sys.executable, f"{d}/ctl_summary.py", pre, "--declared", f"{d}/{decl}"], capture_output=True, text=True).stdout
        out.append(f"=== control runs {pre}_* against {decl}")
        out.extend(s.rstrip("\n").split("\n"))
        out.append("")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
print(len(out), "lines;", npass, "PASS", nfail, "FAIL")
