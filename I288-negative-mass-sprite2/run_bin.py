#!/usr/bin/env python3
"""run_bin.py BINARY [args of taylor_polar.py]: taylor_polar.py's main() with its crate binary replaced by BINARY (a module global).
#288: the same check sequence on two binaries at once, without swapping target/release."""
import os
import sys

sys.path.insert(0, os.environ["TP_NONRADIAL"])
import taylor_polar as tp  # noqa: E402

tp.BIN = sys.argv[1]
sys.argv = ["taylor_polar.py"] + sys.argv[2:]
tp.main()
