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

### End

Lanes ended 2026-12-01: lane 1 21:14:49, lane 2 21:19:13, lane 0 21:25:10, lane 3 21:44:15 (machine local time). 29 steps: 26 rc 0
(`planted` and the 25 runs), `mut_hm_coarse`, `mut_row_off`, `mut_cls_flip` rc 1 as expected, none stopped, all `.err` files empty.
`lane0_done`: `done; mut_hm_coarse rc 1, mut_row_off rc 1, mut_cls_flip rc 1`; `lane1_done` to `lane3_done`: `done`.
Keepawake and the sampler ended with the lanes; nothing of this run is left running. The tables below are copied from
`queue_lane*.log`, `memlog.csv` and `logs\*.log` by `launch/hist519.py` (output in `launch/hist519_out.md`), not interpreted.
Peak GiB: the largest peak working set the 10 s sampler saw for the step's python process; `-` where no sample fell inside the step.
Class, ESC r_min, x_c and b of the 25 runs (each run's last log line, rounded to 5 significant digits): `launch/classes519.md`, from `launch/tab519.py`. The class there is the driver's class of one run, not the final class of `analyze515`.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-01T18:20:48 | 2026-12-01T18:20:53 | 0 | 5 | 0.11 | 2 |
| 0 | w0.025_h0.00015625_C0_e-1_rc0.02 | 2026-12-01T18:20:53 | 2026-12-01T18:29:41 | 0 | 528 | 0.16 | 104 |
| 0 | w0.025_h0.00015625_C0.0506_e-1_rc0.02 | 2026-12-01T18:29:41 | 2026-12-01T18:38:37 | 0 | 536 | 0.16 | 106 |
| 0 | w0.025_h0.00015625_C0.0716_e-1_rc0.02 | 2026-12-01T18:38:37 | 2026-12-01T18:47:35 | 0 | 538 | 0.15 | 104 |
| 0 | w0.025_h0.00015625_C0.1012_e-1_rc0.02 | 2026-12-01T18:47:35 | 2026-12-01T18:56:37 | 0 | 542 | 0.15 | 108 |
| 0 | w0.025_h0.00015625_C0.0506_e1_rc0.02 | 2026-12-01T18:56:37 | 2026-12-01T19:04:28 | 0 | 471 | 0.15 | 92 |
| 0 | w0.025_h0.000078125_C0_e-1_rc0.02 | 2026-12-01T19:04:28 | 2026-12-01T19:38:41 | 0 | 2053 | 0.19 | 404 |
| 0 | w0.025_h0.000078125_C0.0506_e-1_rc0.02 | 2026-12-01T19:38:41 | 2026-12-01T20:14:17 | 0 | 2136 | 0.18 | 420 |
| 0 | w0.025_h0.000078125_C0.0716_e-1_rc0.02 | 2026-12-01T20:14:17 | 2026-12-01T20:49:59 | 0 | 2142 | 0.18 | 422 |
| 0 | w0.025_h0.000078125_C0.1012_e-1_rc0.02 | 2026-12-01T20:49:59 | 2026-12-01T21:25:02 | 0 | 2103 | 0.18 | 414 |
| 0 | mut_hm_coarse | 2026-12-01T21:25:02 | 2026-12-01T21:25:05 | 1 | 3 | - | 0 |
| 0 | mut_row_off | 2026-12-01T21:25:05 | 2026-12-01T21:25:07 | 1 | 2 | 0.08 | 2 |
| 0 | mut_cls_flip | 2026-12-01T21:25:07 | 2026-12-01T21:25:10 | 1 | 3 | - | 0 |
| 1 | w0.025_h0.000078125_C0.0506_e1_rc0.02 | 2026-12-01T18:20:48 | 2026-12-01T18:51:34 | 0 | 1846 | 0.19 | 364 |
| 1 | w0.025_h0.000078125_C0.0716_e-1_rc0.005 | 2026-12-01T18:51:34 | 2026-12-01T19:27:29 | 0 | 2155 | 0.18 | 424 |
| 1 | w0.025_h0.000078125_C0.0716_e-1_rc0.0025 | 2026-12-01T19:27:29 | 2026-12-01T20:03:03 | 0 | 2134 | 0.19 | 420 |
| 1 | w0.025_h0.000078125_C0.0716_e-1_rc0.00125 | 2026-12-01T20:03:03 | 2026-12-01T20:39:04 | 0 | 2161 | 0.19 | 426 |
| 1 | w0.025_h0.000078125_C0.0506_e-1_rc0.005 | 2026-12-01T20:39:04 | 2026-12-01T21:14:49 | 0 | 2145 | 0.19 | 422 |
| 2 | w0.025_h0.000078125_C0.1012_e-1_rc0.005 | 2026-12-01T18:20:49 | 2026-12-01T18:56:49 | 0 | 2160 | 0.19 | 426 |
| 2 | w0.025_h0.000078125_C0.1012_e-1_rc0.0025 | 2026-12-01T18:56:49 | 2026-12-01T19:32:35 | 0 | 2146 | 0.18 | 422 |
| 2 | w0.025_h0.000078125_C0.1012_e-1_rc0.00125 | 2026-12-01T19:32:35 | 2026-12-01T20:08:05 | 0 | 2130 | 0.19 | 420 |
| 2 | w0.025_h0.000078125_C0.0506_e-1_rc0.0025 | 2026-12-01T20:08:05 | 2026-12-01T20:43:55 | 0 | 2150 | 0.18 | 422 |
| 2 | w0.025_h0.000078125_C0.0506_e-1_rc0.00125 | 2026-12-01T20:43:55 | 2026-12-01T21:19:13 | 0 | 2118 | 0.19 | 418 |
| 3 | w0.0125_h0.000078125_C0_e-1_rc0.02 | 2026-12-01T18:20:49 | 2026-12-01T18:55:13 | 0 | 2064 | 0.19 | 408 |
| 3 | w0.0125_h0.000078125_C0.0506_e-1_rc0.02 | 2026-12-01T18:55:13 | 2026-12-01T19:30:41 | 0 | 2128 | 0.19 | 418 |
| 3 | w0.0125_h0.000078125_C0.0716_e-1_rc0.02 | 2026-12-01T19:30:41 | 2026-12-01T20:06:26 | 0 | 2145 | 0.19 | 422 |
| 3 | w0.0125_h0.000078125_C0.0506_e-1_rc0.0025 | 2026-12-01T20:06:26 | 2026-12-01T20:42:18 | 0 | 2152 | 0.19 | 424 |
| 3 | w0.0125_h0.000078125_C0.0506_e-1_rc0.00125 | 2026-12-01T20:42:18 | 2026-12-01T21:18:49 | 0 | 2191 | 0.18 | 430 |
| 3 | w0.0125_h0.000078125_C0.0506_e-1_rc0.000625 | 2026-12-01T21:18:49 | 2026-12-01T21:44:15 | 0 | 1526 | 0.18 | 302 |

`planted` PL lines (`logs\planted.log`):

```
  PL1 PASS: the boundary converges to the exact horizon x- = xh at first order: x_c - xh = -2.722e-05 (h 0.005), -1.485e-05 (h 0.0025); ratio 1.83 (bars: |.| <= 0.01 h, ratio >= 1.6)
  PL2 PASS: the escaping rays' min r tends to the horizon radius lam: last ESC rmin 0.600000, lam 0.6 (bar 2e-4)
  PL3 PASS: T = a - b ln(x- - x_c) over the zoom levels with b = 1/kp: b 0.5080 vs 1/kp = 0.5000 (bar 2 %), n 18, rms 5.36e-03, -ln d in [7.354269486192589, 13.459981633252841]
  PL4 PASS: the declared rule classifies a synthetic horizon H, a synthetic finite endpoint E, and planted Schwarzschild H: H, E, H
planted: PASS
```

Last line of each `mut_*` log:

```
mut_hm_coarse (rc 1): planted: FAIL (mutation hm_coarse)
mut_row_off (rc 1): planted: FAIL (mutation row_off)
mut_cls_flip (rc 1): planted: FAIL (mutation cls_flip)
```

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469031474879; ESC rmin 0.9935229127277708; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 528 s
  class E (b_near = 0.0006 <= 0.005, last T [5.545625, 5.54609375, 5.54609375]); x_c 2.3086961151613; ESC rmin 0.02000003093422404; T [5.52125, 5.52859375, 5.54109375, 5.5443750000000005, 5.545625, 5.54609375, 5.54609375]; b 0.0023 (n 55, rms 2.66e-03); 535 s
  class E (b_near = 0.0000 <= 0.005, last T [5.5084375, 5.5084375, 5.5084375]); x_c 2.3105035958113; ESC rmin 0.020000007100975332; T [5.494375, 5.5059375, 5.5075, 5.5082812500000005, 5.5084375, 5.5084375, 5.5084375]; b 0.0009 (n 70, rms 3.06e-03); 537 s
  class E (b_near = 0.0004 <= 0.005, last T [5.49734375, 5.49765625, 5.49765625]); x_c 2.3114198385132; ESC rmin 0.020000063416130528; T [5.47765625, 5.48796875, 5.4934375, 5.49625, 5.49734375, 5.49765625, 5.49765625]; b 0.0016 (n 70, rms 2.51e-03); 541 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3454293972766; ESC rmin 1.0000000264971607; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 471 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469032276864; ESC rmin 0.9935113557875188; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 2052 s
  class E (b_near = 0.0005 <= 0.005, last T [5.54609375, 5.54640625, 5.54640625]); x_c 2.3086950772931; ESC rmin 0.020000014324235538; T [5.520859375, 5.534453125, 5.539921875, 5.545078125, 5.54609375, 5.54640625, 5.54640625]; b 0.0022 (n 60, rms 3.35e-03); 2136 s
  class E (b_near = 0.0000 <= 0.005, last T [5.508359375, 5.508359375, 5.508359375]); x_c 2.3105017056712; ESC rmin 0.020000003010506417; T [5.50015625, 5.50703125, 5.508359375, 5.508359375, 5.508359375, 5.508359375, 5.508359375]; b 0.0006 (n 44, rms 1.73e-03); 2141 s
  class E (b_near = 0.0002 <= 0.005, last T [5.49796875, 5.498125, 5.498203125]); x_c 2.3114166850899; ESC rmin 0.020000051953576986; T [5.4803125, 5.488828125, 5.494375, 5.496875, 5.49796875, 5.498125, 5.498203125]; b 0.0013 (n 77, rms 2.48e-03); 2103 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3454293972324; ESC rmin 1.0000000263358537; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 1845 s
  class E (b_near = 0.0007 <= 0.005, last T [5.5121093750000005, 5.51515625, 5.5178125]); x_c 2.3105089129950; ESC rmin 0.005259672473705888; T [5.5015625, 5.506640625, 5.5092187500000005, 5.510859375, 5.5121093750000005, 5.51515625, 5.5178125]; b 0.0009 (n 58, rms 1.25e-03); 2154 s
  class E (b_near = 0.0008 <= 0.005, last T [5.5134375, 5.516328125, 5.51859375]); x_c 2.3105089129950; ESC rmin 0.005259672473705888; T [5.50171875, 5.506875, 5.51, 5.5121875000000005, 5.5134375, 5.516328125, 5.51859375]; b 0.0010 (n 58, rms 1.20e-03); 2132 s
  class E (b_near = 0.0008 <= 0.005, last T [5.51359375, 5.516484375, 5.51875]); x_c 2.3105089129950; ESC rmin 0.005259672473705888; T [5.50171875, 5.506953125, 5.510078125, 5.51234375, 5.51359375, 5.516484375, 5.51875]; b 0.0010 (n 58, rms 1.20e-03); 2161 s
  class U (b = 0.0065 (far 0.0058, near 0.0077), n 51, T [5.596015625, 5.6409375, 5.660703125]); x_c 2.3086958401580; ESC rmin 0.011376819236464485; T [5.52328125, 5.55109375, 5.557421875, 5.574375, 5.596015625, 5.6409375, 5.660703125]; b 0.0065 (n 51, rms 2.16e-03); 2144 s
  class E (b_near = 0.0015 <= 0.005, last T [5.507890625, 5.51, 5.513828125]); x_c 2.3114167402242; ESC rmin 0.013314759980971409; T [5.481328125, 5.490078125, 5.4971875, 5.5063281250000005, 5.507890625, 5.51, 5.513828125]; b 0.0020 (n 57, rms 1.57e-03); 2159 s
  class E (b_near = 0.0015 <= 0.005, last T [5.508046875, 5.5101562500000005, 5.51390625]); x_c 2.3114167402242; ESC rmin 0.013314759980971409; T [5.48140625, 5.49015625, 5.497265625, 5.506484375, 5.508046875, 5.5101562500000005, 5.51390625]; b 0.0021 (n 57, rms 1.57e-03); 2145 s
  class E (b_near = 0.0015 <= 0.005, last T [5.508125, 5.5101562500000005, 5.513984375]); x_c 2.3114167402242; ESC rmin 0.013314759980971409; T [5.481484375, 5.49015625, 5.49734375, 5.5065625, 5.508125, 5.5101562500000005, 5.513984375]; b 0.0021 (n 57, rms 1.57e-03); 2130 s
  class U (b = 0.0066 (far 0.0059, near 0.0078), n 51, T [5.5971875, 5.64234375, 5.6621875]); x_c 2.3086958401580; ESC rmin 0.011376819236464485; T [5.523515625, 5.55171875, 5.558125, 5.5753125, 5.5971875, 5.64234375, 5.6621875]; b 0.0066 (n 51, rms 2.14e-03); 2149 s
  class U (b = 0.0066 (far 0.0059, near 0.0078), n 51, T [5.5975, 5.642734375, 5.6625781250000005]); x_c 2.3086958401580; ESC rmin 0.011376819236464485; T [5.52359375, 5.551953125, 5.558359375, 5.5756250000000005, 5.5975, 5.642734375, 5.6625781250000005]; b 0.0066 (n 51, rms 2.15e-03); 2117 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469032276864; ESC rmin 0.9935113557875188; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 2063 s
  class E (b_near = 0.0000 <= 0.005, last T [5.503671875, 5.503671875, 5.503671875]); x_c 2.3094302737270; ESC rmin 0.020000000612578832; T [5.499296875, 5.502109375, 5.503203125, 5.503671875, 5.503671875, 5.503671875, 5.503671875]; b 0.0003 (n 48, rms 1.16e-03); 2127 s
  class E (b_near = 0.0000 <= 0.005, last T [5.4946093750000005, 5.4946093750000005, 5.4946093750000005]); x_c 2.3098813025723; ESC rmin 0.020000009282873415; T [5.488828125, 5.491796875, 5.493203125, 5.4945312500000005, 5.4946093750000005, 5.4946093750000005, 5.4946093750000005]; b 0.0004 (n 62, rms 9.16e-04); 2144 s
  class E (b_near = 0.0003 <= 0.005, last T [5.50578125, 5.506484375, 5.507578125]); x_c 2.3094395812950; ESC rmin 0.002932404626734986; T [5.501328125, 5.5024218750000005, 5.504140625, 5.5053125000000005, 5.50578125, 5.506484375, 5.507578125]; b 0.0004 (n 43, rms 7.41e-04); 2151 s
  class E (b_near = 0.0003 <= 0.005, last T [5.50609375, 5.506796875, 5.5078125]); x_c 2.3094395812950; ESC rmin 0.002932404626734986; T [5.5014062500000005, 5.5025, 5.5042968750000005, 5.505625, 5.50609375, 5.506796875, 5.5078125]; b 0.0005 (n 43, rms 7.32e-04); 2190 s
  class E (b_near = 0.0003 <= 0.005, last T [5.50609375, 5.506796875, 5.507890625]); x_c 2.3094395812950; ESC rmin 0.002932404626734986; T [5.5014062500000005, 5.5025, 5.5043750000000005, 5.505625, 5.50609375, 5.506796875, 5.507890625]; b 0.0005 (n 43, rms 7.40e-04); 1526 s
```

memlog.csv: 1202 samples, 2026-12-01T18:20:49 to 2026-12-01T21:44:10, minimum free memory 20.39 GiB.

