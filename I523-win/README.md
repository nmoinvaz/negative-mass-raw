# I523-win: does the horizon's floor keep an offset as the phantom pulse narrows? (#523)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/523. Code: main 18719ef or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (code 1, unchanged since #519), worktree `C:\Users\nathan\Source\negative-mass-i523`.
Thresholds p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis.

## Why

At E = −1.2 the least horizon radius a phantom pulse of width w3 leaves follows r_min = 0.190 w3 + 0.0003 from w3 = 0.4 to 0.0125
(`bh_phantom_width_scaling.py`, #519); r_min carries code 1's 1 to 4 % scatter over h (#516). If the offset is real, a horizon of radius
about 0.0003 survives a zero-width pulse; if it is a resolution artifact, the horizon shrinks to zero only at zero width, where Hayward &
Koyama's phantom null dust opens a wormhole. At w3 = 0.00625 the two predictions are 0.00119 (no offset) and 0.00151 (the line), 25 %
apart.

## What runs

All at h = 0.0000390625, E = −1.2, box x+ ≤ 14, x− ≤ 3, R = 16, 6 levels, #513's data. C from `energy` at that h: −9.3661 at C = 0.1,
w3 = 0.00625 (C = 0.0358 for E = −1.2); −4.6831 at C = 0.1, w3 = 0.0125 (C = 0.0506).

| lane | steps |
|---|---|
| 0 | `planted`; w3 = 0.00625: C = 0 and C = 0.0358 at rcut 0.02 |
| 1 | w3 = 0.00625, C = 0.0358 at rcut 0.000625 and 0.0003125 |
| 2 | w3 = 0.0125: C = 0 and C = 0.0506 at rcut 0.02 |
| 3 | w3 = 0.0125, C = 0.0506 at rcut 0.00125 and 0.000625 |

Each run takes about 2.3 h on the laptop (I516-win: 8280 to 8520 s at this h); each lane about 4.6 h. Cap 5 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

Analysis:

    python3 bh_phantom_endstate.py analyze515 --raw=<this folder> --width=0.00625 --cuts=0.02,0.000625,0.0003125 --targets=-1.2
    python3 bh_phantom_endstate.py analyze515 --raw=<this folder> --width=0.0125 --cuts=0.02,0.00125,0.000625 --targets=-1.2
    python3 bh_phantom_width_scaling.py --raw=$RAW

- PL: `planted` exits 0.
- CTL: C = 0 is H at both widths. ENERGY: each pulse's E within 10 % of −1.2. RULE passes. (NRM and CONV of `analyze515` do not apply:
  no normal control, one h; their lines are reported, not gated.)
- S523: each pulse's final class (`final_class` with the cuts above) is S, a small horizon whose least r is the same at the two smallest
  cuts within 5 %; or E, the least r at the cut each time (no horizon at that width). U is reported as undecided.
- CONV12: at w3 = 0.0125 the floor at this h is within 4 % of #519's 0.00293 (h = 0.000078125).
- **DECISION** (declared now, not a pass or fail): at w3 = 0.00625, a floor below 0.00135 favors no offset (r_min ∝ w3 down to this width,
  prediction 0.00119); a floor at or above 0.00135 favors the offset line (prediction 0.00151). A final class E at w3 = 0.00625 means no
  horizon at that width, which also rules out the offset.

The runner reports numbers only.

## Run history

### Launch

Runner: negative-mass-win-i523-me2 (claude-me2 account), surface-laptop-4. Launch 2026-12-02 03:04:50 (laptop local time) by
`launch\launch523.ps1` (copy of #519's launcher, folder renamed): each lane, keepawake and sampler through WMI `Win32_Process.Create`
of `conhost.exe --headless cmd.exe /c <file>`. Code worktree `C:\Users\nathan\Source\negative-mass-i523`, detached at main 18719ef.
Python `C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe`. Four lanes, one thread each, below-normal priority.

| process | conhost | powershell pid | note |
|---|---|---|---|
| lane 0 (`run_lane.ps1 -Lane 0`) | 25060 | 19676 | keepawake 0: powershell 1844 |
| lane 1 | 19956 | 26140 | keepawake 1: powershell 21072 |
| lane 2 | 24984 | 23908 | keepawake 2: powershell 13352 |
| lane 3 | 25024 | 20388 | keepawake 3: powershell 23424 |
| `memsample.ps1` | 23688 | 19764 | `memlog.csv`, every 10 s |

Launch record: `launch\launch523.log`. At 03:05, `planted` had exited rc 0 (5 s) and all four lanes had a run going.

### Steps, as read from the logs (2026-12-02)

All 9 steps (`planted` and 8 runs) exited rc 0; none was stopped; every `logs\*.err` is empty. The four `laneN_done` files read `done`.
Each lane's last step ended at 07:45:32 (lane 0), 07:49:34 (lane 1), 07:48:05 (lane 2) and 07:51:48 (lane 3). Each keepawake logged its
end in `queue.log` when its lane's powershell exited. The sampler stopped at 07:51:46. The table and lines below are the output of
`python -I -X utf8 launch\hist523.py <this folder>`, saved as `launch\hist523_out.md`; nothing in them is interpreted. Peak GiB is the
largest PeakWorkingSet64 the 10 s sampler saw for the step's python process (`memlog.csv`). The analysis commands above were not run.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-02T03:04:51 | 2026-12-02T03:04:56 | 0 | 5 | 0.11 | 2 |
| 0 | w0.00625_h0.0000390625_C0_e-1_rc0.02 | 2026-12-02T03:04:56 | 2026-12-02T05:22:39 | 0 | 8263 | 0.26 | 1626 |
| 0 | w0.00625_h0.0000390625_C0.0358_e-1_rc0.02 | 2026-12-02T05:22:39 | 2026-12-02T07:45:32 | 0 | 8573 | 0.26 | 1688 |
| 1 | w0.00625_h0.0000390625_C0.0358_e-1_rc0.000625 | 2026-12-02T03:04:51 | 2026-12-02T05:27:54 | 0 | 8583 | 0.26 | 1690 |
| 1 | w0.00625_h0.0000390625_C0.0358_e-1_rc0.0003125 | 2026-12-02T05:27:54 | 2026-12-02T07:49:34 | 0 | 8500 | 0.26 | 1672 |
| 2 | w0.0125_h0.0000390625_C0_e-1_rc0.02 | 2026-12-02T03:04:51 | 2026-12-02T05:21:27 | 0 | 8196 | 0.26 | 1614 |
| 2 | w0.0125_h0.0000390625_C0.0506_e-1_rc0.02 | 2026-12-02T05:21:27 | 2026-12-02T07:48:05 | 0 | 8798 | 0.26 | 1732 |
| 3 | w0.0125_h0.0000390625_C0.0506_e-1_rc0.00125 | 2026-12-02T03:04:52 | 2026-12-02T05:30:18 | 0 | 8726 | 0.26 | 1718 |
| 3 | w0.0125_h0.0000390625_C0.0506_e-1_rc0.000625 | 2026-12-02T05:30:18 | 2026-12-02T07:51:48 | 0 | 8490 | 0.26 | 1672 |

`planted` PL lines (`logs\planted.log`):

```
  PL1 PASS: the boundary converges to the exact horizon x- = xh at first order: x_c - xh = -2.722e-05 (h 0.005), -1.485e-05 (h 0.0025); ratio 1.83 (bars: |.| <= 0.01 h, ratio >= 1.6)
  PL2 PASS: the escaping rays' min r tends to the horizon radius lam: last ESC rmin 0.600000, lam 0.6 (bar 2e-4)
  PL3 PASS: T = a - b ln(x- - x_c) over the zoom levels with b = 1/kp: b 0.5080 vs 1/kp = 0.5000 (bar 2 %), n 18, rms 5.36e-03, -ln d in [7.354269486192589, 13.459981633252841]
  PL4 PASS: the declared rule classifies a synthetic horizon H, a synthetic finite endpoint E, and planted Schwarzschild H: H, E, H
planted: PASS
```

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469032476714; ESC rmin 0.9935085116201573; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 8263 s
  class E (b_near = 0.0000 <= 0.005, last T [5.5014453125000005, 5.5014453125000005, 5.5014453125000005]); x_c 2.3088821185392; ESC rmin 0.02000000052534006; T [5.4974609375000005, 5.5004296875000005, 5.5013671875000005, 5.5014062500000005, 5.5014453125000005, 5.5014453125000005, 5.5014453125000005]; b 0.0003 (n 58, rms 8.37e-04); 8572 s
  class E (b_near = 0.0001 <= 0.005, last T [5.502890625, 5.5031640625, 5.5033203125000005]); x_c 2.3088936757611; ESC rmin 0.0017560000958297389; T [5.4995703125, 5.50171875, 5.5019140625, 5.502265625, 5.502890625, 5.5031640625, 5.5033203125000005]; b 0.0003 (n 37, rms 5.14e-04); 8582 s
  class E (b_near = 0.0001 <= 0.005, last T [5.5029296875, 5.503203125, 5.5033203125000005]); x_c 2.3088936757611; ESC rmin 0.0017560000958297389; T [5.4995703125, 5.50171875, 5.501953125, 5.5023046875, 5.5029296875, 5.503203125, 5.5033203125000005]; b 0.0003 (n 37, rms 5.14e-04); 8499 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469032476714; ESC rmin 0.9935085116201573; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 8194 s
  class E (b_near = 0.0000 <= 0.005, last T [5.5036328125, 5.5036328125, 5.5036328125]); x_c 2.3094297683204; ESC rmin 0.020000000311520813; T [5.499140625, 5.50265625, 5.50359375, 5.5036328125, 5.5036328125, 5.5036328125, 5.5036328125]; b 0.0004 (n 36, rms 1.09e-03); 8798 s
  class E (b_near = 0.0003 <= 0.005, last T [5.5065625, 5.5068359375, 5.5080859375]); x_c 2.3094389956479; ESC rmin 0.0029970613623915197; T [5.5008984375, 5.5030078125, 5.5043359375000005, 5.5051953125, 5.5065625, 5.5068359375, 5.5080859375]; b 0.0004 (n 60, rms 5.94e-04); 8726 s
  class E (b_near = 0.0003 <= 0.005, last T [5.506640625, 5.506875, 5.508125]); x_c 2.3094389956479; ESC rmin 0.0029970613623915197; T [5.5009375, 5.5030078125, 5.5043750000000005, 5.505234375, 5.506640625, 5.506875, 5.508125]; b 0.0004 (n 60, rms 5.98e-04); 8489 s
```

memlog.csv: 1695 samples, 2026-12-02T03:04:52 to 2026-12-02T07:51:46, minimum free memory 19.69 GiB, largest sampler gap 11 s.
