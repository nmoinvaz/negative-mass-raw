#!/usr/bin/env python3
"""dev (#477): every number the note quotes from the run must occur in logs/run_01.log. usage: check_note_numbers.py"""
import os, sys
RAW = os.path.expanduser("~/Source/negative-mass-raw/I477-rpi5")
NOTE = os.path.expanduser("~/Source/negative-mass-i477/notes/warp/conical_closure_eta0_ind3.md")
log = open(f"{RAW}/logs/run_01.log").read()
note = open(NOTE).read()
# (string in the note, string(s) in the log)
need = [
    ("order of O+ = 4, of O- = 1", ["order of O+ = 4, of O- = 1"]),
    ("24 g (f²−1)/f · (T₄ − a₄)", ["24 g (f^2-1)/f (T_4 - a_4)"]),
    ("valuation of O+ at m = 1, 2", ["valuation of O+ at m = 1, 2: 2, 2"]),
    ("slope 36", ["slope 36 x"]), ("slope -12", ["slope -12 x"]), ("slope -32", ["slope -32 x"]),
    ("slope -128", ["slope -128 x"]), ("slope 126/5", ["slope 126/5 x"]),
    ("(-10/3, -24)", ["(-10/3, -24)"]), ("(10/81, 2)", ["(10/81, 2)"]), ("(-5/16, -32)", ["(-5/16, -32)"]),
    ("(20, 128)", ["(20, 128)"]), ("(-28126/243, -21/2)", ["(-28126/243, -21/2)"]),
    ("84 coefficients", ["84 coefficients"]),
    ("K = 4", ["O+ eta^3 from K = 4"]), ("K = 2", ["O- eta^-1 from K = 2"]),
    ("measured O+ 4 <= 6", ["measured O+ 4 <= 6, O- 1 <= 3: sharper by 2 and 2"]),
    ("ratio 0.000999", ["ratio 0.000999 < 3e-3"]), ("26/3", ["26/3 = 8.666666667"]), ("-10/3 = -3.333333333", ["-10/3 = -3.333333333"]),
    ("14 passed", ["checks: 14 passed, 0 failed"]),
]
bad = 0
for key, logs in need:
    in_note = key.replace("-", "−") in note or key in note or key.replace("O+", "O₊").replace("O-", "O₋") in note
    in_log = all(s in log for s in logs)
    if not in_log:
        bad += 1
    print(("ok  " if in_log else "MISSING IN LOG ") + key + ("" if in_note else "   (not in note as written)"))
sys.exit(1 if bad else 0)
