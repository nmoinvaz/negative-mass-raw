#!/usr/bin/env python3
"""Assemble order8_reduce_output.txt: the run of record (run_05_nominal), the 78 identified masters, the control summary against the declared targets."""
import os
import subprocess
raw = os.path.dirname(os.path.abspath(__file__))
out = ["# order8_reduce_output.txt (issue #316): the runs of record. Raw folder negative-mass-raw/I316-mac; commands in omega6_reduction.md.\n"]
out.append("## run_05_nominal: python3 order8_reduce.py (nominal grid N = 40, w = 1/2, V = 18, 100 digits), exit status " + open(f"{raw}/run_05_nominal.rc").read().strip() + "\n")
out.append(open(f"{raw}/run_05_nominal.log").read())
out.append("\n## masters_119_ident.txt\n")
out.append(open(f"{raw}/masters_119_ident.txt").read())
out.append("\n## controls of record (ctl_*, --cgrid): checks that fire, against declared_targets.json (README amendment A1)\n")
out.append(subprocess.run([f"{raw}/ctl_summary.py", "ctl", "--declared", f"{raw}/declared_targets.json"], capture_output=True, text=True).stdout)
open(os.path.join(raw, "order8_reduce_output.txt"), "w").write("".join(out))
print("written", sum(len(x) for x in out), "characters")
