#!/usr/bin/env python3
"""run_control.py NAME CHECK[,CHECK...] [args of taylor_polar.py]: taylor_polar.py's main() with the control NAME registered for those checks.
For a control of the crate that taylor_polar.py does not list (#288: drop_lo_in, drop_lo_out), without editing taylor_polar.py.
Extra, not a criterion of DESIGN.md."""
import os
import sys

sys.path.insert(0, os.environ["TP_NONRADIAL"])
import taylor_polar as tp  # noqa: E402

name, checks = sys.argv[1], sys.argv[2].split(",")
tp.CONTROLS[name] = checks
sys.argv = ["taylor_polar.py", f"--mutate={name}"] + sys.argv[3:]
tp.main()
