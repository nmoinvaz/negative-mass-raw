"""Runs taylor_polar.py with the adapted binaries (library start plane): python run_polar.py [--complex] --only=... [--mutate=...]"""
import os, sys
HERE = os.path.expanduser("~/w357/phase2/nonradial")
sys.path.insert(0, HERE)
import taylor_polar as tp
tp.BIN = os.path.expanduser("~/out357/tgt_polar/release/taylor_polar")
tp.CBIN = os.path.expanduser("~/out357/tgt_polar_cx/release/taylor_polar")
if os.environ.get("POLAR_BIN"):
    tp.BIN = os.environ["POLAR_BIN"]
sys.argv = ["taylor_polar.py"] + sys.argv[1:]
tp.main()
