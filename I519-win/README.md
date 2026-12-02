# I519-win: narrower phantom pulses, toward the null-dust limit (#519)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/519. Code: main ddae501 or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i519`. Thresholds
p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis.

## Why

#515 found that no phantom pulse down to width w3 = 0.05 removes the hole's horizon. At E = −1.2 the least radius of the horizon it
leaves scales with the width: r_min/w3 = 0.19, 0.19, 0.19, 0.20 at w3 = 0.4, 0.2, 0.1, 0.05. If the scaling holds, a horizon survives at
every finite width and vanishes only at zero width, where Hayward & Koyama's phantom null dust opens a wormhole. Development runs on the
Mac at w3 = 0.025 and 0.0125 (E = −1.2, rcut 0.005) read the escaping rays' least r at the cut itself (0.005000). That fits a floor below
0.005 or no horizon; the lower cuts here decide.

## What runs

| lane | steps |
|---|---|
| 0 | `planted`; w3 = 0.025 at h = 0.00015625: C = 0, E = −0.6, −1.2, −2.4, normal +0.6; at h = 0.000078125: C = 0 and the three phantom; the mutations `hm_coarse`, `row_off`, `cls_flip` (each expected to exit 1) |
| 1 | w3 = 0.025, h = 0.000078125: the normal control; E = −1.2 at rcut 0.005, 0.0025, 0.00125; E = −0.6 at rcut 0.005 |
| 2 | w3 = 0.025, h = 0.000078125: E = −2.4 at rcut 0.005, 0.0025, 0.00125; E = −0.6 at rcut 0.0025, 0.00125 |
| 3 | w3 = 0.0125, h = 0.000078125: C = 0, E = −1.2, −2.4 at rcut 0.02; E = −1.2 at rcut 0.0025, 0.00125, 0.000625 |

C from E ∝ C²/w3, calibrated on the Mac (`energy`, h = 0.000078125): E = −2.3416 at C = 0.1, w3 = 0.025 and −4.6831 at C = 0.1, w3 = 0.0125.
w3 = 0.025: C = 0.0506, 0.0716, 0.1012 for E = −0.6, −1.2, −2.4, normal C = 0.0506. w3 = 0.0125: C = 0.0506, 0.0716 for E = −1.2, −2.4.
Laptop times from I514/I515: about 8.5 min at h = 0.00015625 and 34 min at 0.000078125. Each lane should end within about 3.5 h. Cap 3 h
per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

Analysis, w3 = 0.025 (gated):

    python3 bh_phantom_endstate.py analyze515 --raw=<this folder> --width=0.025 --cuts=0.02,0.005,0.0025,0.00125 --targets=-0.6,-1.2,-2.4 --pred=0.025,-1.2,0.0038,0.0058

- **PRED**: at w3 = 0.025, E = −1.2, the final class is S (a small horizon) and its floor r_min is in [0.0038, 0.0058] (0.19 w3 ± 20 %).
  The final class is E (no horizon) if the least r sits at the cut each time down to 0.00125; then the width scaling has ended and the
  horizon is gone at this width.
- PL, CTL, NRM, ENERGY (each E within 10 % of its target), CONV (class at rcut 0.02 the same at the two h; r_min within 2 % where H),
  RCUT-H and RULE, as in #515 (`final_class` with these cuts: S needs the two smallest cuts to agree within 5 % and r_min ≥ 0.0025).
- Mutations: `--mutate=rmin_scale` fails CONV where a pair is H; `--pred=0.025,-1.2,0.006,0.008` (a band that excludes 0.19 w3) fails PRED
  if the floor is where it is predicted.

Analysis, w3 = 0.0125 (reported, not gated: one h, no normal control):

    python3 bh_phantom_endstate.py analyze515 --raw=<this folder> --width=0.0125 --cuts=0.02,0.0025,0.00125,0.000625 --targets=-1.2,-2.4

The prediction there is a floor near 0.0024; at h = 0.000078125 that is 31 cells per radius, so it is read, not gated.

The runner reports numbers only.

## Run history

### Launch

Launch 2026-12-01 18:20:47 (machine local time), by `launch/launch519.ps1` (WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>`).
Code worktree `C:\Users\nathan\Source\negative-mass-i519`, detached at main ddae501. Python `negative-mass-venv314`.

| lane | steps | queue powershell pid | keepawake powershell pid |
|---|---|---|---|
| 0 | 13 | 14540 | 11276 |
| 1 | 5 | 25672 | 10688 |
| 2 | 5 | 14996 | 26408 |
| 3 | 6 | 7056 | 18076 |

`memsample.ps1`: powershell pid 26456 (conhost 21452). Launch log: `launch/launch519.log`. Step lists: `I519_LIST=1 run_lane.ps1 -Lane N`.

(The step table, the `planted` PL lines, the `mut_*` last lines and each run's last line are added when the lanes end.)
