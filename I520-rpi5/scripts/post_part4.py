#!/usr/bin/env python3
"""#520: the progress post of part 4 (the noise finding), numbers read from runs/proj_probe.txt, runs/x1mut_readings.txt, runs/real_track_report.txt."""
import re
import sys

T = open("runs/proj_probe.txt").read()
rows = {m.group(1): m.group(2) for m in re.finditer(r"^Im (0\.\d+)\s+unproj: (\S+)", T, re.M)}
mut = open("runs/x1mut_readings.txt").read()
live = re.search(r"(\d+) of (\d+) readings live", mut)
rep = re.search(r"(\d+) of (\d+) checks pass", open("runs/real_track_report.txt").read())
print(f"Part 4 declared (raw README, commit RAWCOMMIT). The θ = 0.6 ray D is noise once the scalar rate falls below ~0.09 (QR leaks ~1e-16 into the "
      f"Zerilli rows; unprojected vs projected D at α₀ = 1.0131, Re s = 6.92e-4: {float(rows['0.3200000']):.2e} at Im 0.3200, {float(rows['0.3208000']):.2e} at 0.3208). "
      f"It reaches the CB 1.0131 box and F7 there (spread 6.2e-6, FAIL); no box count was printed, both stopped workers' logs are kept, not read.")
print(f"Cure: zero rows 0:2 after each vacuum QR (new files ray2/proj/winding_proj, hashes in the README); projected |D| smooth to 1.6%, 2 of 4 probe sub-criteria "
      f"failed as written and are recorded. Run-time mutation readings of X1: {live.group(1)} of {live.group(2)} live; track report {rep.group(1)} of {rep.group(2)} (F7 at 1.0131, NP-scan).")
print("Running now (2 slots, nice 10): re-solve of the 8 stars with the projected D (control noproj + mutation), refinement 1.0131 → 1.0118 in steps of 0.0003, then the boxes "
      "with the projected D (CB 1.0100 .. 1.0150, B2, W) under a 4 h limit each. ETA unreliable: refinement 2-4 h, boxes into the evening.")
