"""assemble order8_masters_output.txt of the repository from the runs of record: python3 assemble_output.py OUTFILE"""
import os
import subprocess
import sys

raw = os.path.dirname(os.path.abspath(__file__))
out = open(sys.argv[1], "w")


def sect(title, path):
    out.write(f"\n===== {title} =====\n")
    out.write(open(os.path.join(raw, path)).read())
    rc = path.replace(".log", ".rc")
    if os.path.exists(os.path.join(raw, rc)):
        out.write(f"exit status: {open(os.path.join(raw, rc)).read().strip()}\n")


out.write("order8_masters.py: runs of record (raw folder negative-mass-raw/I377-mac). run_01 and run_02 are earlier nominal runs kept for the record; run_03 and the controls are at commit 2bacd42.\n")
sect("run_01_nominal (commit 3d6dc14): F numeric part marked FAIL by a precision bug in the check, the exact part held", "run_01_nominal.log")
sect("run_02_nominal (commit d3f4a16, 18 checks)", "run_02_nominal.log")
sect("run_03_nominal (commit 2bacd42, 19 checks): the nominal run of record", "run_03_nominal.log")
out.write("\n===== controls of record (commit 2bacd42): set of checks that fired against the declared set (declared_sets.json, README A2) =====\n")
out.write(subprocess.run([sys.executable, os.path.join(raw, "ctl_summary.py"), "ctl", os.path.join(raw, "declared_sets.json")], capture_output=True, text=True).stdout)
out.close()
