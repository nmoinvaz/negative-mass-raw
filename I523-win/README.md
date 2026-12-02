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
