# I524-win: an energy scan at pulse width 0.0125 (#524)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/524. Code: main 7cf8805 or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (code 1, unchanged since #519), worktree `C:\Users\nathan\Source\negative-mass-i524`.
Thresholds p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis.

## Why

No phantom pulse tested removes the hole's horizon (#513 to #523). At widths 0.2, 0.1 and 0.025 the surviving horizon's least radius is
smallest at E = −1.2 (about twice the hole's mass) of the three energies tried, and larger for the stronger pulse. At width 0.0125 only
E = −1.2 was run: floor 0.00293 at h = 0.000078125 (#519), 0.00300 at half that h (#523). This scan runs four more energies there, up to
E = −9.6 (16 times the hole's mass).

## What runs

All at w3 = 0.0125, h = 0.000078125, box x+ ≤ 14, x− ≤ 3, R = 16, 6 levels, #513's data. C from `energy` (−4.6831 at C = 0.1):
E = −0.6, −2.4, −4.8, −9.6 at C = 0.0358, 0.0716, 0.1012, 0.1432; each at rcut 0.02, 0.00125 and 0.000625; and C = 0.

| lane | steps |
|---|---|
| 0 | `planted`; C = 0; E = −0.6 at rcut 0.02 and 0.00125 |
| 1 | E = −0.6 at rcut 0.000625; E = −2.4 at rcut 0.02 and 0.00125 |
| 2 | E = −2.4 at rcut 0.000625; E = −4.8 at rcut 0.02 and 0.00125 |
| 3 | E = −4.8 at rcut 0.000625; E = −9.6 at rcut 0.02, 0.00125 and 0.000625 |

About 34 min per run (I519-win); about 2.3 h per lane. Cap 3 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

Analysis:

    python3 bh_phantom_endstate.py analyze515 --raw=<this folder> --width=0.0125 --cuts=0.02,0.00125,0.000625 --targets=-0.6,-2.4,-4.8,-9.6

- PL: `planted` exits 0. CTL, ENERGY (each E within 10 % of its target) and RULE pass. (NRM and CONV do not apply: no normal control,
  one h; reported, not gated.)
- Each pulse's final class is S (a small horizon) or E (no horizon at that energy); U is reported as undecided.
- PRED-MIN: the floor at E = −1.2 (#519's 0.00293, same w3 and h) is smaller than each of the four floors here. A class E at any energy
  means the horizon is gone there, and PRED-MIN is then read on the S floors only.
- Reported: the floors against E, and whether any energy reads E.

The runner reports numbers only.

## Run history

### Launch

Launched 2026-12-02 07:59:44 (local time) on surface-laptop-4 by `launch\launch524.ps1` (log `launch\launch524.log`): WMI `Win32_Process.Create` of
`conhost.exe --headless cmd.exe /c <file>`, one `.cmd` per lane, keepawake and sampler. Code worktree `C:\Users\nathan\Source\negative-mass-i524`,
detached at main 7cf8805. Python `negative-mass-venv314`, one thread per process, below-normal priority. Runner session claude-me2.

| lane | steps | lane powershell pid | keepawake powershell pid |
|---|---|---|---|
| 0 | 4 | 18668 | 2556 |
| 1 | 3 | 22648 | 23404 |
| 2 | 3 | 11052 | 19820 |
| 3 | 4 | 25260 | 24476 |

memsample.ps1 powershell pid 22672.

### Steps

All 14 steps ended rc 0; none stopped; every `logs\*.log.err` is empty. Lane ends (`lane<L>_done`, all read `done`): lane 0 09:46:20,
lane 1 09:46:48, lane 2 09:47:37, lane 3 10:11:12. Tables copied by `launch\hist524.py` (output `launch\hist524_out.md`). Peak GiB is the
largest peak working set the sampler saw for the step's python child; wall is the step's end minus its start in `queue_lane<L>.log`.
Run outputs are `runs\*.json`, logs `logs\*.log`, memory `memlog.csv`.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-02T07:59:44 | 2026-12-02T07:59:49 | 0 | 5 | 0.11 | 2 |
| 0 | w0.0125_h0.000078125_C0_e-1_rc0.02 | 2026-12-02T07:59:49 | 2026-12-02T08:34:29 | 0 | 2080 | 0.18 | 408 |
| 0 | w0.0125_h0.000078125_C0.0358_e-1_rc0.02 | 2026-12-02T08:34:29 | 2026-12-02T09:10:21 | 0 | 2152 | 0.18 | 424 |
| 0 | w0.0125_h0.000078125_C0.0358_e-1_rc0.00125 | 2026-12-02T09:10:21 | 2026-12-02T09:46:20 | 0 | 2159 | 0.19 | 426 |
| 1 | w0.0125_h0.000078125_C0.0358_e-1_rc0.000625 | 2026-12-02T07:59:45 | 2026-12-02T08:35:15 | 0 | 2130 | 0.19 | 420 |
| 1 | w0.0125_h0.000078125_C0.0716_e-1_rc0.02 | 2026-12-02T08:35:15 | 2026-12-02T09:10:51 | 0 | 2136 | 0.18 | 420 |
| 1 | w0.0125_h0.000078125_C0.0716_e-1_rc0.00125 | 2026-12-02T09:10:51 | 2026-12-02T09:46:48 | 0 | 2157 | 0.18 | 424 |
| 2 | w0.0125_h0.000078125_C0.0716_e-1_rc0.000625 | 2026-12-02T07:59:45 | 2026-12-02T08:36:18 | 0 | 2193 | 0.18 | 432 |
| 2 | w0.0125_h0.000078125_C0.1012_e-1_rc0.02 | 2026-12-02T08:36:18 | 2026-12-02T09:12:05 | 0 | 2147 | 0.18 | 422 |
| 2 | w0.0125_h0.000078125_C0.1012_e-1_rc0.00125 | 2026-12-02T09:12:05 | 2026-12-02T09:47:37 | 0 | 2132 | 0.18 | 420 |
| 3 | w0.0125_h0.000078125_C0.1012_e-1_rc0.000625 | 2026-12-02T07:59:46 | 2026-12-02T08:35:38 | 0 | 2152 | 0.18 | 424 |
| 3 | w0.0125_h0.000078125_C0.1432_e-1_rc0.02 | 2026-12-02T08:35:38 | 2026-12-02T09:11:30 | 0 | 2152 | 0.18 | 424 |
| 3 | w0.0125_h0.000078125_C0.1432_e-1_rc0.00125 | 2026-12-02T09:11:30 | 2026-12-02T09:47:13 | 0 | 2143 | 0.19 | 422 |
| 3 | w0.0125_h0.000078125_C0.1432_e-1_rc0.000625 | 2026-12-02T09:47:13 | 2026-12-02T10:11:12 | 0 | 1439 | 0.19 | 284 |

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
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469032276864; ESC rmin 0.9935113557875188; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 2079 s
  class E (b_near = 0.0000 <= 0.005, last T [5.514375, 5.514375, 5.514375]); x_c 2.3084897613409; ESC rmin 0.02000000090011485; T [5.510390625, 5.51328125, 5.51390625, 5.514375, 5.514375, 5.514375, 5.514375]; b 0.0004 (n 36, rms 9.27e-04); 2151 s
  class E (b_near = 0.0041 <= 0.005, last T [5.54125, 5.573046875, 5.583203125]); x_c 2.3085025251587; ESC rmin 0.007023602829088199; T [5.51484375, 5.516796875, 5.523203125, 5.531171875, 5.54125, 5.573046875, 5.583203125]; b 0.0031 (n 68, rms 1.33e-03); 2158 s
  class E (b_near = 0.0041 <= 0.005, last T [5.541328125, 5.573203125, 5.583359375]); x_c 2.3085025251587; ESC rmin 0.007023602829088199; T [5.514921875, 5.516796875, 5.52328125, 5.53125, 5.541328125, 5.573203125, 5.583359375]; b 0.0031 (n 68, rms 1.34e-03); 2129 s
  class E (b_near = 0.0000 <= 0.005, last T [5.4946093750000005, 5.4946093750000005, 5.4946093750000005]); x_c 2.3098813025723; ESC rmin 0.020000009282873415; T [5.488828125, 5.491796875, 5.493203125, 5.4945312500000005, 5.4946093750000005, 5.4946093750000005, 5.4946093750000005]; b 0.0004 (n 62, rms 9.16e-04); 2135 s
  class E (b_near = 0.0008 <= 0.005, last T [5.50109375, 5.503203125, 5.50484375]); x_c 2.3098817960476; ESC rmin 0.008982793749113012; T [5.490078125, 5.49484375, 5.497109375, 5.499609375, 5.50109375, 5.503203125, 5.50484375]; b 0.0010 (n 49, rms 5.22e-04); 2157 s
  class E (b_near = 0.0008 <= 0.005, last T [5.50109375, 5.503203125, 5.50484375]); x_c 2.3098817960476; ESC rmin 0.008982793749113012; T [5.490078125, 5.49484375, 5.497109375, 5.499609375, 5.50109375, 5.503203125, 5.50484375]; b 0.0010 (n 49, rms 5.19e-04); 2192 s
  class E (b_near = 0.0000 <= 0.005, last T [5.4878125, 5.4878125, 5.4878125]); x_c 2.3101616113517; ESC rmin 0.020000001539418888; T [5.48515625, 5.487109375, 5.4877343750000005, 5.4878125, 5.4878125, 5.4878125, 5.4878125]; b 0.0002 (n 72, rms 5.17e-04); 2146 s
  class E (b_near = 0.0007 <= 0.005, last T [5.49484375, 5.5, 5.499140625]); x_c 2.3101670780056; ESC rmin 0.012475571504247992; T [5.4859375, 5.488984375, 5.49140625, 5.493671875, 5.49484375, 5.5, 5.499140625]; b 0.0008 (n 64, rms 3.33e-04); 2131 s
  class E (b_near = 0.0007 <= 0.005, last T [5.49484375, 5.500078125, 5.499140625]); x_c 2.3101670780056; ESC rmin 0.012475571504247992; T [5.4859375, 5.488984375, 5.49140625, 5.493671875, 5.49484375, 5.500078125, 5.499140625]; b 0.0008 (n 64, rms 3.34e-04); 2152 s
  class E (b_near = 0.0000 <= 0.005, last T [5.4853125, 5.4853125, 5.4853125]); x_c 2.3103888096730; ESC rmin 0.020000000318155686; T [5.485078125, 5.484921875, 5.48515625, 5.4853125, 5.4853125, 5.4853125, 5.4853125]; b 0.0001 (n 58, rms 1.76e-04); 2151 s
  class E (b_near = 0.0005 <= 0.005, last T [5.490546875, 5.492421875, 5.493125]); x_c 2.3104000726924; ESC rmin 0.011161846322783052; T [5.48359375, 5.48765625, 5.489140625, 5.48921875, 5.490546875, 5.492421875, 5.493125]; b 0.0006 (n 51, rms 3.10e-04); 2142 s
  class E (b_near = 0.0005 <= 0.005, last T [5.490546875, 5.492421875, 5.493125]); x_c 2.3104000726924; ESC rmin 0.011161846322783052; T [5.48359375, 5.4877343750000005, 5.489140625, 5.48921875, 5.490546875, 5.492421875, 5.493125]; b 0.0006 (n 51, rms 3.11e-04); 1438 s
```

memlog.csv: 777 samples, 2026-12-02T07:59:46 to 2026-12-02T10:11:08, minimum free memory 20.21 GiB, largest sampler gap 11 s.
