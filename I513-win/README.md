# I513-win: what a phantom pulse leaves of a black hole, by zooming on its escape boundary (#513)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/513. Code: main cc92c3f or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i513`. Thresholds
p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_phantom_endstate.py analyze --raw=<this folder>`).

## The setup

The black hole and the pulses are #508's (`I508-win`): family G at D = 4 collapses (A = 0.95 p*_h at #40's h = 0.01, B = 0.3), and a third
field carries a Gaussian of amplitude C at x+ = 5.5, width 0.4: a ghost (eps3 = −1, the phantom pulse) or a normal field (eps3 = +1).
#508's reader lost the apparent horizon after a phantom pulse with C ≥ 0.15; its correction (main 8497c96) traced that to the frozen
excision edge, not to the solution.

Here each outgoing ray x− = const is read whole. It is ESC (alive at x+ = 14 with r_+ > 0), TRAP (alive and r_+ ≤ 0) or CRASH (r < rcut on
it or in its past before x+ = 14; T = the x+ where it dies). Six boxes, each 16× finer in x− only, zoom on the boundary between the last ESC
ray and the first non-ESC ray, down to a gap of h/16⁶. A horizon makes the crash time diverge at the boundary, T = a − b ln(x− − x_c), and
the escaping rays' least r tends to the event horizon's least radius r_min (where r_+ = 0, so M = r_min/2 there). A singularity seen from
outside makes T finite at the boundary.

## What runs

| lane | steps |
|---|---|
| 0 | `planted`; h = 0.000625: C = 0, the phantom scan, the normal controls (19 runs, rcut 0.02); rcut 0.01 at C = 0, 0.15, 0.2, 0.3, 0.5 phantom; the planted mutations `hm_coarse`, `row_off`, `cls_flip` (each expected to exit 1) |
| 1 | h = 0.0003125: the same 19 runs |
| 2 | h = 0.00015625: C = 0, phantom 0.15, 0.2, 0.3, 0.5, normal 0.2 |

Phantom scan: C = 0.10, 0.12, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.20, 0.22, 0.25, 0.30, 0.35, 0.40, 0.50. Normal controls: C = 0.15,
0.20, 0.30. On the Mac a run takes 6 s (h = 0.000625), 30 s (0.0003125) and about 2 min (0.00015625); memory is small (the march keeps two
rows). Cap 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-01)

The class of a run (`classify` in the driver): **H** (a horizon remains) if the deepest level's first non-ESC ray is TRAP, or if the log fit
of T over ≥ 10 CRASH rays of levels ≥ 1 spanning ≥ 5 in −ln d has b ≥ 0.02 with its near half (smaller d) keeping b_near ≥ 0.02 and
b_near ≥ 0.5 b_far; **E** (no horizon: the boundary rays see r → small at finite x+) if b_near ≤ 0.005 and the last three levels' T agree
within 0.05; **U** otherwise.

- PL: `planted` exits 0: exact Schwarzschild (horizon x− = 2, radius 0.6, b = 1/kp = 0.5) through the same march and zoom; PL1 the boundary
  converges to x− = 2 at first order (|x_c − 2| ≤ 0.01 h at h = 0.0025, ratio ≥ 1.6 from h = 0.005), PL2 the escaping rays' least r is 0.6
  within 2e-4, PL3 b within 2 % of 0.5, PL4 the rule reads a synthetic horizon H, a synthetic finite endpoint E and planted Schwarzschild H.
  Each of `mut_hm_coarse`, `mut_row_off`, `mut_cls_flip` exits 1.
- CTL: C = 0 is H at every h with r_min ≥ 0.9.
- NRM: each normal control is H at every h with r_min ≥ r_min(C = 0) − 0.01.
- CONV: for each (C, sign), the class is the same at consecutive h, and where H, r_min agrees within 2 %.
- RCUT: the rcut 0.01 runs have the class and r_min (within 2 %) of the rcut 0.02 run.
- Reported, not gated: the class over C at h = 0.0003125, r_min(C) and the x+ where it is reached, b, b_far, b_near, the crash times per
  level, the Misner–Sharp mass at x+ = 14 per ray. If some phantom C reads E at the two finest h, the coordinator files a bisection to
  bracket the C where the horizon first goes to 0.01 (#513's last criterion); if every phantom C reads H, that criterion does not apply and
  the result is that no C ≤ 0.5 removes the horizon.
- Analysis mutation: `analyze --mutate=rmin_scale` (the finer h's r_min × 1.05) makes CONV fail.

Found while writing the driver, before any run of record, and reported here rather than fixed:
- PL1 was first a fixed bar of 2e-5 at h = 0.005 and failed (x_c − 2 = −2.72e-5): the discrete horizon is offset at first order in h
  (−2.72e-5, −1.49e-5, −7.7e-6 at h = 0.005, 0.0025, 0.00125), not second. PL1 became the convergence check above.
- PL3's b is 1.6 % above 1/kp at all three h (0.5087, 0.5080, 0.5082), so it is not a discretization error; cause open. b is used here
  only to tell a horizon (b > 0) from none (b ≈ 0), not as 1/κ.
- Development runs on the Mac (h = 0.000625, scratch only): C = 0 H, r_min 0.9936; phantom C = 0.15 H (TRAP at depth), r_min 0.4111;
  C = 0.2 H, b = 0.144, r_min 0.1241; C = 0.3 H, b = 0.034 (b_near 0.040), r_min 0.0716; normal C = 0.2 H, r_min 1.000.

Prior work: Hayward & Koyama 2004 (PRD 70, 101502) turn a Schwarzschild hole into a wormhole with impulsive phantom null dust; see
`notes/bh_to_wormhole.md`. The runner reports numbers only.

## Run history

Launch 2026-12-01 13:16:56 (local time of the laptop) by `launch\launch513.ps1`: WMI `Win32_Process.Create` of `conhost.exe --headless
cmd.exe /c <file>.cmd` per lane, keep-awake and sampler. Code: worktree `negative-mass-i513` detached at main cc92c3f. Kit `I513-win` at
cf5176b1. Python is the venv314 python the kit sets. Memory is only reported, nothing was stopped or relaunched.

| process | pid |
|---|---|
| lane 0 powershell (`run_lane.ps1 -Lane 0`) | 12812 |
| lane 1 powershell | 17516 |
| lane 2 powershell | 18400 |
| keep-awake of lane 0, 1, 2 | 26064, 25804, 8324 |
| memsample | 24856 |

End: lane 0's last step ended 13:29:44 (`lane0_done`: `done; mut_hm_coarse rc 1, mut_row_off rc 1, mut_cls_flip rc 1`), lane 1's 13:56:50
(`done`), lane 2's 14:03:49 (`done`). The keep-awakes ended 13:29:57, 13:56:58 and 14:03:58; the sampler ended itself when the three
`lane*_done` files existed.

53 steps: 50 rc 0 and the three expected `mut_*` rc 1. None stopped at 2 h, none relaunched, all 53 `.err` files empty. Data: 49 run files
in `runs\`, 53 logs in `logs\`. `mut\` is empty (the lane creates it).

Differences from the text above, reported and not fixed:
- The normal control C = 0.3 reads `class U (no boundary)` at h = 0.000625 and h = 0.0003125 (`level 0: no ESC to non-ESC boundary` in
  `logs\hA_C0.3_e1_rc0.02.log` and `logs\hB_C0.3_e1_rc0.02.log`). NRM says each normal control is H at every h. The kit runs only the
  normal C = 0.2 at h = 0.00015625, so there is no third h for C = 0.3.
- Wall per run on this laptop: 31 s (h = 0.000625), 2 min (0.0003125), 8 min (0.00015625), against the Mac's 6 s, 30 s and about 2 min
  above. The lanes ended after 13, 40 and 47 min, against the 10, 15 and 20 min expected.
- The peak column is the largest working-set peak the 10 s sampler saw for the step's python child; `-` where no sample fell inside the
  step (`mut_hm_coarse`, `mut_cls_flip`).

`launch\hist513.py` makes the tables below from `queue_lane*.log`, `memlog.csv` and `logs\`; the tables are copied, not interpreted.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-01T13:16:56 | 2026-12-01T13:17:01 | 0 | 5 | 0.10 | 2 |
| 0 | hA_C0_e-1_rc0.02 | 2026-12-01T13:17:01 | 2026-12-01T13:17:32 | 0 | 31 | 0.13 | 6 |
| 0 | hA_C0.1_e-1_rc0.02 | 2026-12-01T13:17:32 | 2026-12-01T13:18:05 | 0 | 33 | 0.13 | 6 |
| 0 | hA_C0.12_e-1_rc0.02 | 2026-12-01T13:18:05 | 2026-12-01T13:18:36 | 0 | 31 | 0.13 | 6 |
| 0 | hA_C0.14_e-1_rc0.02 | 2026-12-01T13:18:36 | 2026-12-01T13:19:08 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.15_e-1_rc0.02 | 2026-12-01T13:19:08 | 2026-12-01T13:19:40 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.16_e-1_rc0.02 | 2026-12-01T13:19:40 | 2026-12-01T13:20:12 | 0 | 32 | 0.13 | 8 |
| 0 | hA_C0.17_e-1_rc0.02 | 2026-12-01T13:20:12 | 2026-12-01T13:20:44 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.18_e-1_rc0.02 | 2026-12-01T13:20:44 | 2026-12-01T13:21:15 | 0 | 31 | 0.13 | 6 |
| 0 | hA_C0.19_e-1_rc0.02 | 2026-12-01T13:21:15 | 2026-12-01T13:21:47 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.2_e-1_rc0.02 | 2026-12-01T13:21:47 | 2026-12-01T13:22:19 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.22_e-1_rc0.02 | 2026-12-01T13:22:19 | 2026-12-01T13:22:52 | 0 | 33 | 0.13 | 6 |
| 0 | hA_C0.25_e-1_rc0.02 | 2026-12-01T13:22:52 | 2026-12-01T13:23:24 | 0 | 32 | 0.13 | 8 |
| 0 | hA_C0.3_e-1_rc0.02 | 2026-12-01T13:23:24 | 2026-12-01T13:23:55 | 0 | 31 | 0.13 | 6 |
| 0 | hA_C0.35_e-1_rc0.02 | 2026-12-01T13:23:55 | 2026-12-01T13:24:28 | 0 | 33 | 0.13 | 6 |
| 0 | hA_C0.4_e-1_rc0.02 | 2026-12-01T13:24:28 | 2026-12-01T13:25:02 | 0 | 34 | 0.13 | 6 |
| 0 | hA_C0.5_e-1_rc0.02 | 2026-12-01T13:25:02 | 2026-12-01T13:25:34 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.15_e1_rc0.02 | 2026-12-01T13:25:34 | 2026-12-01T13:26:04 | 0 | 30 | 0.13 | 6 |
| 0 | hA_C0.2_e1_rc0.02 | 2026-12-01T13:26:04 | 2026-12-01T13:26:32 | 0 | 28 | 0.13 | 6 |
| 0 | hA_C0.3_e1_rc0.02 | 2026-12-01T13:26:32 | 2026-12-01T13:26:55 | 0 | 23 | 0.13 | 4 |
| 0 | hA_C0_e-1_rc0.01 | 2026-12-01T13:26:55 | 2026-12-01T13:27:27 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.15_e-1_rc0.01 | 2026-12-01T13:27:27 | 2026-12-01T13:27:59 | 0 | 32 | 0.13 | 8 |
| 0 | hA_C0.2_e-1_rc0.01 | 2026-12-01T13:27:59 | 2026-12-01T13:28:31 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.3_e-1_rc0.01 | 2026-12-01T13:28:31 | 2026-12-01T13:29:03 | 0 | 32 | 0.13 | 6 |
| 0 | hA_C0.5_e-1_rc0.01 | 2026-12-01T13:29:03 | 2026-12-01T13:29:36 | 0 | 33 | 0.13 | 6 |
| 0 | mut_hm_coarse | 2026-12-01T13:29:36 | 2026-12-01T13:29:39 | 1 | 3 | - | 0 |
| 0 | mut_row_off | 2026-12-01T13:29:39 | 2026-12-01T13:29:41 | 1 | 2 | 0.06 | 2 |
| 0 | mut_cls_flip | 2026-12-01T13:29:41 | 2026-12-01T13:29:44 | 1 | 3 | - | 0 |
| 1 | hB_C0_e-1_rc0.02 | 2026-12-01T13:16:57 | 2026-12-01T13:18:55 | 0 | 118 | 0.16 | 24 |
| 1 | hB_C0.1_e-1_rc0.02 | 2026-12-01T13:18:55 | 2026-12-01T13:20:57 | 0 | 122 | 0.14 | 24 |
| 1 | hB_C0.12_e-1_rc0.02 | 2026-12-01T13:20:57 | 2026-12-01T13:23:01 | 0 | 124 | 0.14 | 24 |
| 1 | hB_C0.14_e-1_rc0.02 | 2026-12-01T13:23:01 | 2026-12-01T13:25:09 | 0 | 128 | 0.14 | 26 |
| 1 | hB_C0.15_e-1_rc0.02 | 2026-12-01T13:25:09 | 2026-12-01T13:27:13 | 0 | 124 | 0.14 | 24 |
| 1 | hB_C0.16_e-1_rc0.02 | 2026-12-01T13:27:13 | 2026-12-01T13:29:16 | 0 | 123 | 0.14 | 24 |
| 1 | hB_C0.17_e-1_rc0.02 | 2026-12-01T13:29:16 | 2026-12-01T13:31:27 | 0 | 131 | 0.14 | 26 |
| 1 | hB_C0.18_e-1_rc0.02 | 2026-12-01T13:31:27 | 2026-12-01T13:33:41 | 0 | 134 | 0.14 | 26 |
| 1 | hB_C0.19_e-1_rc0.02 | 2026-12-01T13:33:41 | 2026-12-01T13:35:49 | 0 | 128 | 0.14 | 26 |
| 1 | hB_C0.2_e-1_rc0.02 | 2026-12-01T13:35:49 | 2026-12-01T13:38:05 | 0 | 136 | 0.14 | 26 |
| 1 | hB_C0.22_e-1_rc0.02 | 2026-12-01T13:38:05 | 2026-12-01T13:40:13 | 0 | 128 | 0.14 | 26 |
| 1 | hB_C0.25_e-1_rc0.02 | 2026-12-01T13:40:13 | 2026-12-01T13:42:28 | 0 | 135 | 0.14 | 26 |
| 1 | hB_C0.3_e-1_rc0.02 | 2026-12-01T13:42:28 | 2026-12-01T13:44:37 | 0 | 129 | 0.14 | 26 |
| 1 | hB_C0.35_e-1_rc0.02 | 2026-12-01T13:44:37 | 2026-12-01T13:46:57 | 0 | 140 | 0.14 | 28 |
| 1 | hB_C0.4_e-1_rc0.02 | 2026-12-01T13:46:57 | 2026-12-01T13:49:13 | 0 | 136 | 0.14 | 26 |
| 1 | hB_C0.5_e-1_rc0.02 | 2026-12-01T13:49:13 | 2026-12-01T13:51:25 | 0 | 132 | 0.14 | 26 |
| 1 | hB_C0.15_e1_rc0.02 | 2026-12-01T13:51:25 | 2026-12-01T13:53:23 | 0 | 118 | 0.14 | 24 |
| 1 | hB_C0.2_e1_rc0.02 | 2026-12-01T13:53:23 | 2026-12-01T13:55:16 | 0 | 113 | 0.14 | 22 |
| 1 | hB_C0.3_e1_rc0.02 | 2026-12-01T13:55:16 | 2026-12-01T13:56:50 | 0 | 94 | 0.13 | 18 |
| 2 | hC_C0_e-1_rc0.02 | 2026-12-01T13:16:57 | 2026-12-01T13:24:48 | 0 | 471 | 0.16 | 94 |
| 2 | hC_C0.15_e-1_rc0.02 | 2026-12-01T13:24:48 | 2026-12-01T13:33:11 | 0 | 503 | 0.15 | 98 |
| 2 | hC_C0.2_e-1_rc0.02 | 2026-12-01T13:33:11 | 2026-12-01T13:41:41 | 0 | 510 | 0.16 | 102 |
| 2 | hC_C0.3_e-1_rc0.02 | 2026-12-01T13:41:41 | 2026-12-01T13:50:28 | 0 | 527 | 0.15 | 104 |
| 2 | hC_C0.5_e-1_rc0.02 | 2026-12-01T13:50:28 | 2026-12-01T13:58:37 | 0 | 489 | 0.15 | 96 |
| 2 | hC_C0.2_e1_rc0.02 | 2026-12-01T13:58:37 | 2026-12-01T14:03:49 | 0 | 312 | 0.15 | 62 |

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
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469013410993; ESC rmin 0.9936469155965394; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 31 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2310623358376; ESC rmin 0.7295020574236513; T [12.81, None, None, None, None, None, None]; b 1.3306 (n 7, rms 1.87e-03); 32 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2564238214307; ESC rmin 0.6158825542682705; T [10.131875, 13.499375, None, None, None, None, None]; b 1.1049 (n 22, rms 9.59e-03); 30 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2787520975806; ESC rmin 0.48263448855497465; T [11.093125, None, None, None, None, None, None]; b 0.8132 (n 7, rms 7.87e-03); 31 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2881334489770; ESC rmin 0.41112477552745064; T [10.106250000000001, 9.5975, 11.85, 13.807500000000001, None, None, None]; b 0.7239 (n 35, rms 3.07e-02); 31 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2961585373618; ESC rmin 0.3376088272471119; T [7.95, 8.999375, 10.350625, 11.983125000000001, 13.410625, None, None]; b 0.5572 (n 42, rms 3.47e-02); 31 s
  class H (b = 0.4337 (far 0.3966, near 0.4513) over 40 rays); x_c 2.3028614394553; ESC rmin 0.2677937868850665; T [6.81375, 7.673125, 10.994375, 10.535, 11.71, 13.128125, 13.826875000000001]; b 0.4337 (n 40, rms 4.25e-02); 31 s
  class H (b = 0.3014 (far 0.2802, near 0.3238) over 40 rays); x_c 2.3084359356575; ESC rmin 0.20385746550458833; T [6.331875, 7.675, 7.80625, 8.965, 10.353125, 10.534375, 11.47]; b 0.3014 (n 40, rms 5.57e-02); 31 s
  class H (b = 0.4074 (far 0.3127, near 0.4777) over 61 rays); x_c 2.3131386807375; ESC rmin 0.185942998259296; T [5.99125, 6.696875, 8.075, 9.445, 10.61875, 11.91, 13.17125]; b 0.4074 (n 61, rms 2.25e-01); 31 s
  class H (b = 0.1446 (far 0.1249, near 0.1630) over 48 rays); x_c 2.3173176342435; ESC rmin 0.12409178003720177; T [6.0175, 6.24375, 6.59375, 7.246875, 7.546250000000001, 9.060625, 8.849375]; b 0.1446 (n 48, rms 3.79e-02); 32 s
  class H (b = 0.0898 (far 0.0745, near 0.1132) over 63 rays); x_c 2.3245144041814; ESC rmin 0.0988040102581191; T [5.78125, 6.02375, 6.176875, 6.5, 6.805625, 7.10125, 7.59375]; b 0.0898 (n 63, rms 4.18e-02); 32 s
  class H (b = 0.0468 (far 0.0443, near 0.0535) over 36 rays); x_c 2.3335397914611; ESC rmin 0.07914432856557327; T [5.725625, 5.836875, 6.015625, 6.06625, 6.455625, 6.393125, 6.545625]; b 0.0468 (n 36, rms 8.85e-03); 32 s
  class H (b = 0.0341 (far 0.0347, near 0.0402) over 54 rays); x_c 2.3452804648690; ESC rmin 0.07156969050619706; T [5.590625, 5.675, 5.8168750000000005, 5.843125, 6.04125, 6.2250000000000005, 6.243125]; b 0.0341 (n 54, rms 9.35e-03); 30 s
  class H (b = 0.0299 (far 0.0333, near 0.0287) over 54 rays); x_c 2.3539757045917; ESC rmin 0.07023101755143392; T [5.494375, 5.635, 5.6825, 5.745, 5.87, 5.91875, 5.996875]; b 0.0299 (n 54, rms 9.44e-03); 32 s
  class H (b = 0.0275 (far 0.0311, near 0.0262) over 43 rays); x_c 2.3606134881638; ESC rmin 0.07785573916517527; T [5.57125, 5.568125, 5.61875, 5.705, 5.8125, 5.840625, 5.9225]; b 0.0275 (n 43, rms 6.33e-03); 33 s
  class H (b = 0.0322 (far 0.0420, near 0.0255) over 38 rays); x_c 2.3703074628301; ESC rmin 0.09271314529796444; T [5.309375, 5.49875, 5.596875, 5.685625, 5.714375, 5.743125, 5.86875]; b 0.0322 (n 38, rms 2.02e-02); 32 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.7997894748487; ESC rmin 1.00000744733412; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 29 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3854719474353; ESC rmin 1.000000043217996; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 27 s
  class U (no boundary); x_c nan; ESC rmin None; T None; b nan (n None, rms nan); 23 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469013410993; ESC rmin 0.9936469155965394; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 31 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2881334489770; ESC rmin 0.41112477552745064; T [10.11125, 9.60125, 11.853125, 13.811250000000001, None, None, None]; b 0.7239 (n 35, rms 3.08e-02); 32 s
  class H (b = 0.1447 (far 0.1251, near 0.1629) over 48 rays); x_c 2.3173176342435; ESC rmin 0.12409178003720177; T [6.019375, 6.24625, 6.596875, 7.25125, 7.55, 9.065625, 8.854375000000001]; b 0.1447 (n 48, rms 3.78e-02); 31 s
  class H (b = 0.0341 (far 0.0348, near 0.0402) over 54 rays); x_c 2.3452804648690; ESC rmin 0.07156969050619706; T [5.5925, 5.6762500000000005, 5.8187500000000005, 5.844375, 6.043125, 6.2275, 6.245]; b 0.0341 (n 54, rms 9.37e-03); 32 s
  class H (b = 0.0322 (far 0.0421, near 0.0254) over 38 rays); x_c 2.3703074628301; ESC rmin 0.09271314529796444; T [5.310625, 5.5, 5.5981250000000005, 5.68625, 5.715625, 5.74375, 5.869375]; b 0.0322 (n 38, rms 2.03e-02); 32 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469028092641; ESC rmin 0.9935648795082284; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 118 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2310641714465; ESC rmin 0.7293828629908934; T [12.8203125, None, None, None, None, None, None]; b 1.3325 (n 10, rms 1.66e-03); 122 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2564324146230; ESC rmin 0.6151389015973725; T [11.435625, 13.940625, None, None, None, None, None]; b 1.0820 (n 15, rms 3.04e-03); 123 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2787537819427; ESC rmin 0.48239272722190285; T [11.8490625, 11.2403125, 13.5309375, None, None, None, None]; b 0.8549 (n 28, rms 1.96e-02); 127 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2881359780300; ESC rmin 0.4103751454014541; T [11.0775, 10.4446875, None, None, None, None, None]; b 0.6873 (n 15, rms 1.40e-02); 124 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2961601957213; ESC rmin 0.3374923631231601; T [7.9834375, 9.0721875, 10.645625, 13.273125, None, None, None]; b 0.5639 (n 38, rms 3.80e-02); 122 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.3028586889338; ESC rmin 0.2711388555489363; T [6.8090625000000005, 8.105625, 10.03625, 10.7725, 12.2575, 13.518125, None]; b 0.4730 (n 61, rms 6.54e-02); 130 s
  class H (b = 0.4018 (far 0.3407, near 0.4358) over 58 rays); x_c 2.3084389282111; ESC rmin 0.20393892269504338; T [7.3046875, 7.0809375, 8.039375, 9.6484375, 10.6225, 11.6640625, 12.926875]; b 0.4018 (n 58, rms 9.40e-02); 133 s
  class H (b = 0.2278 (far 0.2041, near 0.2581) over 46 rays); x_c 2.3131613393966; ESC rmin 0.16520544976649007; T [6.1109375, 7.0184375, 7.5675, 7.984375, 9.24375, 9.7803125, 10.5765625]; b 0.2278 (n 46, rms 5.45e-02); 127 s
  class H (b = 0.1423 (far 0.1255, near 0.1600) over 45 rays); x_c 2.3173161968682; ESC rmin 0.12348021243258539; T [6.0134375, 6.3903125, 6.7171875000000005, 7.3481250000000005, 7.6909375, 8.614062500000001, 8.485625]; b 0.1423 (n 45, rms 3.83e-02); 135 s
  class H (b = 0.0900 (far 0.0761, near 0.1078) over 58 rays); x_c 2.3245140384044; ESC rmin 0.1002287061699713; T [5.8515625, 6.0153125, 6.4153125, 6.520625, 6.82375, 7.148125, 7.51375]; b 0.0900 (n 58, rms 3.09e-02); 128 s
  class H (b = 0.0540 (far 0.0475, near 0.0623) over 53 rays); x_c 2.3335370390583; ESC rmin 0.08889611935009797; T [5.7215625, 5.83125, 6.0053125000000005, 6.1871875, 6.4159375, 6.5628125, 6.8153125]; b 0.0540 (n 53, rms 1.49e-02); 134 s
  class H (b = 0.0321 (far 0.0307, near 0.0340) over 42 rays); x_c 2.3452777036373; ESC rmin 0.0717542210667012; T [5.68, 5.696875, 5.7943750000000005, 5.938125, 5.993125, 6.1103125, 6.179375]; b 0.0321 (n 42, rms 2.96e-03); 129 s
  class H (b = 0.0271 (far 0.0300, near 0.0265) over 36 rays); x_c 2.3539745216537; ESC rmin 0.07081962848818675; T [5.5665625, 5.63, 5.7478125, 5.8053125, 5.855, 5.9378125, 6.0259375]; b 0.0271 (n 36, rms 4.36e-03); 139 s
  class H (b = 0.0269 (far 0.0291, near 0.0259) over 47 rays); x_c 2.3606135283876; ESC rmin 0.07759283224088434; T [5.57375, 5.56625, 5.6525, 5.7265625, 5.7784375, 5.8771875, 5.970625]; b 0.0269 (n 47, rms 3.95e-03); 136 s
  class H (b = 0.0289 (far 0.0346, near 0.0252) over 32 rays); x_c 2.3703092856798; ESC rmin 0.09376927200397484; T [5.4815625, 5.5115625, 5.5540625, 5.6709375, 5.7471875, 5.7796875000000005, 5.8890625000000005]; b 0.0289 (n 32, rms 1.03e-02); 131 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.7997895779368; ESC rmin 1.0000074478384315; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 118 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3854719805066; ESC rmin 1.0000000503056345; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 113 s
  class U (no boundary); x_c nan; ESC rmin None; T None; b nan (n None, rms nan); 93 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469031474879; ESC rmin 0.9935229127277708; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 470 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2881281430321; ESC rmin 0.4129198481905845; T [8.55015625, 11.32765625, None, None, None, None, None]; b 0.9460 (n 31, rms 1.35e-01); 502 s
  class H (b = 0.1518 (far 0.1319, near 0.1746) over 41 rays); x_c 2.3173175055301; ESC rmin 0.12274241766501937; T [6.239375, 6.4037500000000005, 7.2515625, 7.7748437500000005, 7.6468750000000005, 8.15921875, 8.90421875]; b 0.1518 (n 41, rms 3.25e-02); 510 s
  class H (b = 0.0323 (far 0.0300, near 0.0348) over 51 rays); x_c 2.3452772435592; ESC rmin 0.07135341534938865; T [5.6746875, 5.7240625000000005, 5.8, 5.93, 5.9934375, 6.229843750000001, 6.19953125]; b 0.0323 (n 51, rms 4.41e-03); 526 s
  class H (b = 0.0304 (far 0.0329, near 0.0300) over 52 rays); x_c 2.3703095293278; ESC rmin 0.09661001492097528; T [5.49875, 5.51328125, 5.565, 5.645625, 5.83375, 5.81328125, 5.96203125]; b 0.0304 (n 52, rms 3.91e-03); 488 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3854719873657; ESC rmin 1.000000046145549; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 312 s
```

memlog.csv: 278 samples, 2026-12-01T13:16:57 to 2026-12-01T14:03:46, minimum free memory 21.43 GiB.
