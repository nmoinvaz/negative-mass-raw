# I515-win: phantom pulses narrower than the hole (#515)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/515. Code: main 8a1a7d7 or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i515`. Thresholds
p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_phantom_endstate.py analyze515 --raw=<this folder>`).

## Why

#513 found that no phantom pulse of width 0.4 up to C = 0.5 (E = −3.95 against a hole of mass 0.59) removes the horizon; a strong pulse is
mostly not absorbed, and the hole's least radius stays at 0.07 to 0.10. Hayward & Koyama 2004 open a wormhole with impulsive phantom null
dust of zero width. This kit narrows the pulse: w3 = 0.2, 0.1, 0.05, each at four phantom energies E = −0.3, −0.6, −1.2, −2.4 and one
normal control E = +0.6.

## What runs

| width w3 | phantom C (E = −0.3, −0.6, −1.2, −2.4) | normal C (E = +0.6) | h | rcut 0.01, 0.005 repeats |
|---|---|---|---|---|
| 0.2 | 0.101, 0.143, 0.202, 0.286 | 0.143 | 0.000625, 0.0003125 | C = 0.202, 0.286 at h = 0.0003125 |
| 0.1 | 0.072, 0.101, 0.143, 0.202 | 0.101 | 0.000625, 0.0003125 | C = 0.143, 0.202 at h = 0.0003125 |
| 0.05 | 0.051, 0.072, 0.101, 0.143 | 0.072 | 0.0003125, 0.00015625 | C = 0.101, 0.143 at h = 0.00015625 |

Plus C = 0 at each (w3, h), whose jump of M across the pulse window is subtracted to give each pulse's E. C was chosen from E ∝ C²/w3,
calibrated on the Mac (`energy`: E = −0.1469, −0.2930, −0.5855, −1.1709 at C = 0.1 for w3 = 0.4, 0.2, 0.1, 0.05; −0.1469 equals #508's).
Lane 0: `planted`, the w3 = 0.2 and 0.1 runs, the mutations `hm_coarse`, `row_off`, `cls_flip` (each expected to exit 1). Lanes 1 and 2:
the w3 = 0.05 runs. Laptop times from I513-win: about 0.5 min at h = 0.000625, 2.5 min at 0.0003125, 8 to 10 min at 0.00015625. Each lane
should end within about 70 min. Cap 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-01)

Each run's class at rcut 0.02 is #513's (H, E or U). The final class (`final_class`) adds the cut test where that class is not H, since a
horizon too small for the log slope (b < 0.02) reads like no horizon: **H** if H at rcut 0.02; **E** (no horizon: the escaping rays come
as close to r = 0 as the cut allows) if the escaping rays' least r sits at the cut each time (rcut ≤ r_min ≤ 1.5 rcut for rcut = 0.02,
0.01, 0.005); **S** (a small horizon) if r_min at rcut 0.01 and 0.005 agree within 5 % and r_min ≥ 0.01; **U** otherwise, including a run
without the rcut repeats.

- PL: `planted` exits 0 and each `mut_*` exits 1.
- CTL: C = 0 is H at every (w3, h) with r_min ≥ 0.9.
- NRM: each normal control is H with r_min ≥ r_min(C = 0) − 0.01.
- ENERGY: each pulse's measured E is within 10 % of its target.
- CONV: the class at rcut 0.02 is the same at the two h, and where H, r_min agrees within 2 %.
- RCUT-H: where rcut 0.02 reads H, rcut 0.01 and 0.005 read H with r_min within 2 %.
- RULE: `final_class` reads synthetic inputs as E, S, U and H (a check of the rule's code).
- Reported, not gated: per width, the final class against E; r_min, x+ at r_min, b; for non-H runs, r_min against rcut. If a width
  reads E at some energy, the coordinator files a bisection in E at that width; if every run is H or S, the result is that no pulse down
  to w3 = 0.05 removes the horizon at these energies.
- Analysis mutation: `analyze515 --mutate=rmin_scale` fails CONV.

Development run on the Mac (h = 0.000625, scratch only): w3 = 0.05, C = 0.143 (E = −2.40) reads E at rcut 0.02 (b_near 0.0014, crash
x+ flat at 5.51), but its least r is 0.0200, 0.0193, 0.0193 at rcut 0.02, 0.01, 0.005, so the final class is S: a horizon of least radius
about 0.019 survives. w3 = 0.1, C = 0.202 (E = −2.42) reads U at rcut 0.02 (b 0.008, least r 0.029).

Prior work: Hayward & Koyama 2004 (PRD 70, 101502), `notes/bh_to_wormhole.md`. The runner reports numbers only.

## Run history

### Launch (runner: surface-laptop-4, Windows, 4 cores; claude-me2 session)

Code: worktree `C:\Users\nathan\Source\negative-mass-i515`, detached at main 25dea29. Python: `C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe`.
Launched 2026-12-01 16:45:40 (local) by `launch\launch515.ps1` (WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>`;
copies of the `.cmd` files are in `launch\`). One thread per step, below-normal priority, 3 lanes of 36, 9 and 7 steps.

| process | conhost pid | powershell pid |
|---|---|---|
| lane 0 (`run_lane.ps1 -Lane 0`) | 6492 | 23636 |
| keepawake 0 (queue pid 23636) | 14600 | 20116 |
| lane 1 (`run_lane.ps1 -Lane 1`) | 18220 | 2556 |
| keepawake 1 (queue pid 2556) | 19956 | 18516 |
| lane 2 (`run_lane.ps1 -Lane 2`) | 6776 | 22628 |
| keepawake 2 (queue pid 22628) | 21248 | 15020 |
| `memsample.ps1` | 16712 | 17956 |

### Result of the runs (copied from `queue_lane*.log`, `memlog.csv` and `logs\*.log` by `launch\hist515.py`, not interpreted)

| lane | steps | rc 0 | rc 1 | stopped | last step ended | lane wall |
|---|---|---|---|---|---|---|
| 0 | 36 | 33 | 3 (`mut_hm_coarse`, `mut_row_off`, `mut_cls_flip`, as expected) | 0 | 2026-12-01T17:34:19 | 48 min 39 s |
| 1 | 9 | 9 | 0 | 0 | 2026-12-01T17:22:08 | 36 min 27 s |
| 2 | 7 | 7 | 0 | 0 | 2026-12-01T17:40:05 | 54 min 24 s |

All 104 files in `logs\` are 52 logs and 52 `.err`; every `.err` is empty. `runs\` holds 48 run json files. `lane0_done` reads
`done; mut_hm_coarse rc 1, mut_row_off rc 1, mut_cls_flip rc 1`; `lane1_done` and `lane2_done` read `done`.
The peak column is the largest per-process peak working set the 10 s sampler saw for the step's python process; a short step may be
unsampled in part (samples = number of per-process readings inside the step). Nothing stopped or killed a process. `launch\classes515.md` (from `launch\tab515.py`) lists class, x_c, ESC r_min and b of each run, copied from the last log line, by width, rcut, pulse sign, C and h.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-01T16:45:40 | 2026-12-01T16:45:45 | 0 | 5 | 0.10 | 2 |
| 0 | w0.2_h0.000625_C0_e-1_rc0.02 | 2026-12-01T16:45:45 | 2026-12-01T16:46:16 | 0 | 31 | 0.13 | 6 |
| 0 | w0.2_h0.000625_C0.101_e-1_rc0.02 | 2026-12-01T16:46:16 | 2026-12-01T16:46:48 | 0 | 32 | 0.13 | 6 |
| 0 | w0.2_h0.000625_C0.143_e-1_rc0.02 | 2026-12-01T16:46:48 | 2026-12-01T16:47:20 | 0 | 32 | 0.13 | 6 |
| 0 | w0.2_h0.000625_C0.202_e-1_rc0.02 | 2026-12-01T16:47:20 | 2026-12-01T16:47:53 | 0 | 33 | 0.13 | 6 |
| 0 | w0.2_h0.000625_C0.286_e-1_rc0.02 | 2026-12-01T16:47:53 | 2026-12-01T16:48:25 | 0 | 32 | 0.13 | 8 |
| 0 | w0.2_h0.000625_C0.143_e1_rc0.02 | 2026-12-01T16:48:25 | 2026-12-01T16:48:53 | 0 | 28 | 0.13 | 4 |
| 0 | w0.2_h0.0003125_C0_e-1_rc0.02 | 2026-12-01T16:48:53 | 2026-12-01T16:50:58 | 0 | 125 | 0.14 | 26 |
| 0 | w0.2_h0.0003125_C0.101_e-1_rc0.02 | 2026-12-01T16:50:58 | 2026-12-01T16:53:05 | 0 | 127 | 0.14 | 24 |
| 0 | w0.2_h0.0003125_C0.143_e-1_rc0.02 | 2026-12-01T16:53:05 | 2026-12-01T16:55:14 | 0 | 129 | 0.14 | 26 |
| 0 | w0.2_h0.0003125_C0.202_e-1_rc0.02 | 2026-12-01T16:55:14 | 2026-12-01T16:57:23 | 0 | 129 | 0.14 | 26 |
| 0 | w0.2_h0.0003125_C0.286_e-1_rc0.02 | 2026-12-01T16:57:23 | 2026-12-01T16:59:31 | 0 | 128 | 0.14 | 24 |
| 0 | w0.2_h0.0003125_C0.143_e1_rc0.02 | 2026-12-01T16:59:31 | 2026-12-01T17:01:22 | 0 | 111 | 0.14 | 22 |
| 0 | w0.2_h0.0003125_C0.202_e-1_rc0.01 | 2026-12-01T17:01:22 | 2026-12-01T17:03:29 | 0 | 127 | 0.14 | 26 |
| 0 | w0.2_h0.0003125_C0.202_e-1_rc0.005 | 2026-12-01T17:03:29 | 2026-12-01T17:05:35 | 0 | 126 | 0.14 | 24 |
| 0 | w0.2_h0.0003125_C0.286_e-1_rc0.01 | 2026-12-01T17:05:35 | 2026-12-01T17:07:42 | 0 | 127 | 0.14 | 26 |
| 0 | w0.2_h0.0003125_C0.286_e-1_rc0.005 | 2026-12-01T17:07:42 | 2026-12-01T17:09:53 | 0 | 131 | 0.14 | 24 |
| 0 | w0.1_h0.000625_C0_e-1_rc0.02 | 2026-12-01T17:09:53 | 2026-12-01T17:10:24 | 0 | 31 | 0.13 | 8 |
| 0 | w0.1_h0.000625_C0.072_e-1_rc0.02 | 2026-12-01T17:10:24 | 2026-12-01T17:10:57 | 0 | 33 | 0.13 | 6 |
| 0 | w0.1_h0.000625_C0.101_e-1_rc0.02 | 2026-12-01T17:10:57 | 2026-12-01T17:11:29 | 0 | 32 | 0.13 | 6 |
| 0 | w0.1_h0.000625_C0.143_e-1_rc0.02 | 2026-12-01T17:11:29 | 2026-12-01T17:12:00 | 0 | 31 | 0.13 | 6 |
| 0 | w0.1_h0.000625_C0.202_e-1_rc0.02 | 2026-12-01T17:12:00 | 2026-12-01T17:12:34 | 0 | 34 | 0.13 | 6 |
| 0 | w0.1_h0.000625_C0.101_e1_rc0.02 | 2026-12-01T17:12:34 | 2026-12-01T17:13:01 | 0 | 27 | 0.13 | 6 |
| 0 | w0.1_h0.0003125_C0_e-1_rc0.02 | 2026-12-01T17:13:01 | 2026-12-01T17:15:00 | 0 | 119 | 0.14 | 24 |
| 0 | w0.1_h0.0003125_C0.072_e-1_rc0.02 | 2026-12-01T17:15:00 | 2026-12-01T17:17:05 | 0 | 125 | 0.14 | 24 |
| 0 | w0.1_h0.0003125_C0.101_e-1_rc0.02 | 2026-12-01T17:17:05 | 2026-12-01T17:19:11 | 0 | 126 | 0.14 | 24 |
| 0 | w0.1_h0.0003125_C0.143_e-1_rc0.02 | 2026-12-01T17:19:11 | 2026-12-01T17:21:19 | 0 | 128 | 0.14 | 26 |
| 0 | w0.1_h0.0003125_C0.202_e-1_rc0.02 | 2026-12-01T17:21:19 | 2026-12-01T17:23:27 | 0 | 128 | 0.14 | 26 |
| 0 | w0.1_h0.0003125_C0.101_e1_rc0.02 | 2026-12-01T17:23:27 | 2026-12-01T17:25:20 | 0 | 113 | 0.14 | 22 |
| 0 | w0.1_h0.0003125_C0.143_e-1_rc0.01 | 2026-12-01T17:25:20 | 2026-12-01T17:27:32 | 0 | 132 | 0.14 | 26 |
| 0 | w0.1_h0.0003125_C0.143_e-1_rc0.005 | 2026-12-01T17:27:32 | 2026-12-01T17:29:45 | 0 | 133 | 0.14 | 26 |
| 0 | w0.1_h0.0003125_C0.202_e-1_rc0.01 | 2026-12-01T17:29:45 | 2026-12-01T17:31:57 | 0 | 132 | 0.14 | 26 |
| 0 | w0.1_h0.0003125_C0.202_e-1_rc0.005 | 2026-12-01T17:31:57 | 2026-12-01T17:34:11 | 0 | 134 | 0.14 | 26 |
| 0 | mut_hm_coarse | 2026-12-01T17:34:11 | 2026-12-01T17:34:13 | 1 | 2 | - | 0 |
| 0 | mut_row_off | 2026-12-01T17:34:13 | 2026-12-01T17:34:16 | 1 | 3 | 0.10 | 2 |
| 0 | mut_cls_flip | 2026-12-01T17:34:16 | 2026-12-01T17:34:19 | 1 | 3 | - | 0 |
| 1 | w0.05_h0.0003125_C0_e-1_rc0.02 | 2026-12-01T16:45:41 | 2026-12-01T16:47:39 | 0 | 118 | 0.16 | 24 |
| 1 | w0.05_h0.0003125_C0.051_e-1_rc0.02 | 2026-12-01T16:47:39 | 2026-12-01T16:49:42 | 0 | 123 | 0.14 | 24 |
| 1 | w0.05_h0.0003125_C0.072_e-1_rc0.02 | 2026-12-01T16:49:42 | 2026-12-01T16:51:54 | 0 | 132 | 0.14 | 26 |
| 1 | w0.05_h0.0003125_C0.101_e-1_rc0.02 | 2026-12-01T16:51:54 | 2026-12-01T16:53:59 | 0 | 125 | 0.14 | 24 |
| 1 | w0.05_h0.0003125_C0.143_e-1_rc0.02 | 2026-12-01T16:53:59 | 2026-12-01T16:56:04 | 0 | 125 | 0.14 | 26 |
| 1 | w0.05_h0.0003125_C0.072_e1_rc0.02 | 2026-12-01T16:56:04 | 2026-12-01T16:57:50 | 0 | 106 | 0.14 | 20 |
| 1 | w0.05_h0.00015625_C0_e-1_rc0.02 | 2026-12-01T16:57:50 | 2026-12-01T17:05:39 | 0 | 469 | 0.15 | 92 |
| 1 | w0.05_h0.00015625_C0.051_e-1_rc0.02 | 2026-12-01T17:05:39 | 2026-12-01T17:13:54 | 0 | 495 | 0.15 | 98 |
| 1 | w0.05_h0.00015625_C0.072_e-1_rc0.02 | 2026-12-01T17:13:54 | 2026-12-01T17:22:08 | 0 | 494 | 0.15 | 98 |
| 2 | w0.05_h0.00015625_C0.101_e-1_rc0.02 | 2026-12-01T16:45:41 | 2026-12-01T16:53:56 | 0 | 495 | 0.15 | 98 |
| 2 | w0.05_h0.00015625_C0.143_e-1_rc0.02 | 2026-12-01T16:53:56 | 2026-12-01T17:02:03 | 0 | 487 | 0.15 | 96 |
| 2 | w0.05_h0.00015625_C0.072_e1_rc0.02 | 2026-12-01T17:02:03 | 2026-12-01T17:09:04 | 0 | 421 | 0.16 | 84 |
| 2 | w0.05_h0.00015625_C0.101_e-1_rc0.01 | 2026-12-01T17:09:04 | 2026-12-01T17:17:14 | 0 | 490 | 0.15 | 96 |
| 2 | w0.05_h0.00015625_C0.101_e-1_rc0.005 | 2026-12-01T17:17:14 | 2026-12-01T17:25:27 | 0 | 493 | 0.15 | 96 |
| 2 | w0.05_h0.00015625_C0.143_e-1_rc0.01 | 2026-12-01T17:25:27 | 2026-12-01T17:34:06 | 0 | 519 | 0.16 | 104 |
| 2 | w0.05_h0.00015625_C0.143_e-1_rc0.005 | 2026-12-01T17:34:06 | 2026-12-01T17:40:05 | 0 | 359 | 0.15 | 70 |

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
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469013410993; ESC rmin 0.9936469155965394; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 30 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2819833814166; ESC rmin 0.4620702952485257; T [8.2425, 11.566875, 13.1175, None, None, None, None]; b 0.8346 (n 33, rms 2.91e-02); 32 s
  class H (b = 0.0698 (far 0.0600, near 0.0804) over 47 rays); x_c 2.3124330949970; ESC rmin 0.06876507188899617; T [5.78125, 5.8256250000000005, 6.030625000000001, 6.220625, 6.4418750000000005, 7.0325, 6.9475]; b 0.0698 (n 47, rms 1.76e-02); 31 s
  class U (b = 0.0129 (far 0.0134, near 0.0135), n 36, T [5.69, 5.72, 5.7725]); x_c 2.3249484212510; ESC rmin 0.037188410611110945; T [5.58125, 5.590625, 5.634375, 5.681875, 5.69, 5.72, 5.7725]; b 0.0129 (n 36, rms 1.94e-03); 32 s
  class U (b = 0.0161 (far 0.0220, near 0.0122), n 51, T [5.603125, 5.778125, 5.66]); x_c 2.3334092480503; ESC rmin 0.04730002563079501; T [5.411875, 5.483125, 5.53125, 5.581875, 5.603125, 5.778125, 5.66]; b 0.0161 (n 51, rms 1.29e-02); 31 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3537432886846; ESC rmin 1.0000000212416496; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 28 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469028092641; ESC rmin 0.9935648795082284; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 124 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2819949355256; ESC rmin 0.4612375463386872; T [8.9728125, 10.8853125, 13.3903125, None, None, None, None]; b 0.8286 (n 39, rms 4.91e-02); 127 s
  class H (b = 0.0720 (far 0.0602, near 0.0864) over 53 rays); x_c 2.3124311184790; ESC rmin 0.06796029826955065; T [5.775625, 5.8828125, 6.068125, 6.220625, 6.5053125000000005, 6.9734375, 7.0125]; b 0.0720 (n 53, rms 2.47e-02); 128 s
  class U (b = 0.0131 (far 0.0130, near 0.0137), n 45, T [5.7034375, 5.743125, 5.7759375]); x_c 2.3249471025448; ESC rmin 0.0378636291359823; T [5.5746875000000005, 5.58875, 5.6325, 5.6678125, 5.7034375, 5.743125, 5.7759375]; b 0.0131 (n 45, rms 1.22e-03); 128 s
  class U (b = 0.0144 (far 0.0164, near 0.0145), n 64, T [5.6190625, 5.6496875, 5.7465625000000005]); x_c 2.3334084394854; ESC rmin 0.04871730669876655; T [5.4834375, 5.5025, 5.5346875, 5.5696875, 5.6190625, 5.6496875, 5.7465625000000005]; b 0.0144 (n 64, rms 3.54e-03); 127 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3537433181237; ESC rmin 1.0000000277758885; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 110 s
  class U (b = 0.0132 (far 0.0132, near 0.0138), n 45, T [5.70625, 5.74625, 5.7790625]); x_c 2.3249471025448; ESC rmin 0.0378636291359823; T [5.5775, 5.5909375, 5.635, 5.670625, 5.70625, 5.74625, 5.7790625]; b 0.0132 (n 45, rms 1.35e-03); 126 s
  class U (b = 0.0132 (far 0.0133, near 0.0138), n 45, T [5.706875, 5.746875, 5.78]); x_c 2.3249471025448; ESC rmin 0.0378636291359823; T [5.5784375, 5.5915625, 5.6359375, 5.67125, 5.706875, 5.746875, 5.78]; b 0.0132 (n 45, rms 1.36e-03); 126 s
  class U (b = 0.0145 (far 0.0165, near 0.0144), n 64, T [5.6203125, 5.6509375, 5.748125]); x_c 2.3334084394854; ESC rmin 0.04871730669876655; T [5.485, 5.5040625, 5.53625, 5.5709375, 5.6203125, 5.6509375, 5.748125]; b 0.0145 (n 64, rms 3.63e-03); 126 s
  class U (b = 0.0145 (far 0.0165, near 0.0144), n 64, T [5.6209375, 5.65125, 5.7484375000000005]); x_c 2.3334084394854; ESC rmin 0.04871730669876655; T [5.485625, 5.5043750000000005, 5.5365625000000005, 5.5715625, 5.6209375, 5.65125, 5.7484375000000005]; b 0.0145 (n 64, rms 3.66e-03); 131 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469013410993; ESC rmin 0.9936469155965394; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 31 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2833129934408; ESC rmin 0.45340556797962783; T [8.279375, 11.425625, None, None, None, None, None]; b 0.7824 (n 21, rms 1.93e-02); 32 s
  class H (b = 0.0362 (far 0.0299, near 0.0462) over 43 rays); x_c 2.3100784284063; ESC rmin 0.040789916348696796; T [5.568125, 5.77375, 5.730625, 5.983750000000001, 6.046875, 6.555625, 6.5443750000000005]; b 0.0362 (n 43, rms 1.95e-02); 32 s
  class E (b_near = 0.0004 <= 0.005, last T [5.5475, 5.5475, 5.5475]); x_c 2.3167091914080; ESC rmin 0.020000081881322435; T [5.514375, 5.5356250000000005, 5.54, 5.545625, 5.5475, 5.5475, 5.5475]; b 0.0026 (n 55, rms 7.15e-03); 30 s
  class U (b = 0.0093 (far 0.0138, near 0.0051), n 46, T [5.54125, 5.550625, 5.561875]); x_c 2.3206489167176; ESC rmin 0.02628286520547461; T [5.423125, 5.48375, 5.51125, 5.524375, 5.54125, 5.550625, 5.561875]; b 0.0093 (n 46, rms 1.08e-02); 33 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3526141020842; ESC rmin 1.000000023987551; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 27 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469028092641; ESC rmin 0.9935648795082284; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 118 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2833211931307; ESC rmin 0.452841593483077; T [9.24625, None, 13.72, None, None, None, None]; b 0.7661 (n 16, rms 7.64e-03); 124 s
  class H (b = 0.0339 (far 0.0287, near 0.0411) over 43 rays); x_c 2.3100719108339; ESC rmin 0.03897437335675241; T [5.588125, 5.6918750000000005, 5.8178125000000005, 5.8675, 6.0190625, 6.13625, 6.2584375]; b 0.0339 (n 43, rms 1.18e-02); 125 s
  class E (b_near = 0.0005 <= 0.005, last T [5.546875, 5.5471875, 5.5471875]); x_c 2.3167076131422; ESC rmin 0.02000002146322832; T [5.5125, 5.534375, 5.5443750000000005, 5.5453125000000005, 5.546875, 5.5471875, 5.5471875]; b 0.0028 (n 57, rms 5.91e-03); 127 s
  class U (b = 0.0085 (far 0.0123, near 0.0064), n 69, T [5.5409375, 5.5621875, 5.5915625]); x_c 2.3206468312535; ESC rmin 0.028960357923051527; T [5.43625, 5.4796875, 5.5175, 5.5218750000000005, 5.5409375, 5.5621875, 5.5915625]; b 0.0085 (n 69, rms 7.15e-03); 127 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3526141318586; ESC rmin 1.0000000305051362; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 113 s
  class E (b_near = 0.0050 <= 0.005, last T [5.58125, 5.5912500000000005, 5.6078125000000005]); x_c 2.3167077959981; ESC rmin 0.01889645640278555; T [5.51375, 5.536875, 5.569375, 5.5628125, 5.58125, 5.5912500000000005, 5.6078125000000005]; b 0.0055 (n 45, rms 3.55e-03); 132 s
  class E (b_near = 0.0050 <= 0.005, last T [5.5821875, 5.5921875000000005, 5.60875]); x_c 2.3167077959981; ESC rmin 0.01889645640278555; T [5.5140625000000005, 5.5378125, 5.57, 5.56375, 5.5821875, 5.5921875000000005, 5.60875]; b 0.0056 (n 45, rms 3.64e-03); 132 s
  class U (b = 0.0087 (far 0.0125, near 0.0063), n 69, T [5.543125, 5.56375, 5.593125]); x_c 2.3206468312535; ESC rmin 0.028960357923051527; T [5.436875, 5.480625, 5.5200000000000005, 5.524375, 5.543125, 5.56375, 5.593125]; b 0.0087 (n 69, rms 7.26e-03); 131 s
  class U (b = 0.0087 (far 0.0126, near 0.0063), n 69, T [5.54375, 5.5640625, 5.5934375]); x_c 2.3206468312535; ESC rmin 0.028960357923051527; T [5.4371875, 5.4809375000000005, 5.520625, 5.5246875, 5.54375, 5.5640625, 5.5934375]; b 0.0087 (n 69, rms 7.29e-03); 132 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469028092641; ESC rmin 0.9935648795082284; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 118 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2836133042630; ESC rmin 0.4514470464944727; T [9.1109375, 13.260625000000001, 12.73, None, None, None, None]; b 0.7693 (n 28, rms 1.85e-02); 122 s
  class E (b_near = 0.0036 <= 0.005, last T [5.6303125000000005, 5.6303125000000005, 5.631875]); x_c 2.3092119501811; ESC rmin 0.020001079646082054; T [5.53875, 5.5721875, 5.5940625, 5.6196875, 5.6303125000000005, 5.6303125000000005, 5.631875]; b 0.0077 (n 40, rms 6.97e-03); 131 s
  class E (b_near = 0.0000 <= 0.005, last T [5.5190625, 5.5190625, 5.5190625]); x_c 2.3125811609719; ESC rmin 0.020000007804882935; T [5.4934375, 5.5121875000000005, 5.5178125, 5.5190625, 5.5190625, 5.5190625, 5.5190625]; b 0.0015 (n 64, rms 5.84e-03); 124 s
  class E (b_near = 0.0021 <= 0.005, last T [5.508125, 5.5165625, 5.523125]); x_c 2.3144847231265; ESC rmin 0.020531700471583314; T [5.4615625, 5.4840625, 5.4990625, 5.500625, 5.508125, 5.5165625, 5.523125]; b 0.0040 (n 51, rms 3.93e-03); 124 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3323156147171; ESC rmin 1.0000000240784608; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 106 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.1469031474879; ESC rmin 0.9935229127277708; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 468 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 2.2836113251047; ESC rmin 0.45160419947542224; T [9.106250000000001, 12.686250000000001, None, None, None, None, None]; b 0.8451 (n 23, rms 3.02e-02); 495 s
  class E (b_near = 0.0034 <= 0.005, last T [5.6340625, 5.63625, 5.63859375]); x_c 2.3092079899600; ESC rmin 0.020000861044773166; T [5.57, 5.5909375, 5.59875, 5.6265625, 5.6340625, 5.63625, 5.63859375]; b 0.0066 (n 30, rms 6.05e-03); 492 s
  class E (b_near = 0.0001 <= 0.005, last T [5.5190625, 5.51921875, 5.51921875]); x_c 2.3125776274456; ESC rmin 0.02000000247258908; T [5.50453125, 5.5179687500000005, 5.5179687500000005, 5.5190625, 5.5190625, 5.51921875, 5.51921875]; b 0.0012 (n 47, rms 3.30e-03); 494 s
  class E (b_near = 0.0034 <= 0.005, last T [5.5096875, 5.52234375, 5.5365625000000005]); x_c 2.3144807844190; ESC rmin 0.02126420439721127; T [5.4721875, 5.49109375, 5.49578125, 5.5021875, 5.5096875, 5.52234375, 5.5365625000000005]; b 0.0036 (n 65, rms 2.30e-03); 487 s
  class H (deepest first non-ESC ray alive and trapped at XP); x_c 1.3323156213155; ESC rmin 1.0000000217833016; T [None, None, None, None, None, None, None]; b nan (n 0, rms nan); 420 s
  class E (b_near = 0.0005 <= 0.005, last T [5.5228125, 5.52625, 5.52671875]); x_c 2.3125819764705; ESC rmin 0.01000036530443358; T [5.505625, 5.51578125, 5.51953125, 5.5228125, 5.5228125, 5.52625, 5.52671875]; b 0.0014 (n 51, rms 3.10e-03); 489 s
  class E (b_near = 0.0019 <= 0.005, last T [5.5325, 5.53734375, 5.5434375000000005]); x_c 2.3125819765357; ESC rmin 0.009989652864625099; T [5.50609375, 5.51640625, 5.52171875, 5.5317187500000005, 5.5325, 5.53734375, 5.5434375000000005]; b 0.0023 (n 57, rms 1.99e-03); 492 s
  class E (b_near = 0.0035 <= 0.005, last T [5.515625, 5.525625, 5.53875]); x_c 2.3144807844190; ESC rmin 0.02126420439721127; T [5.47296875, 5.4925, 5.4975000000000005, 5.50578125, 5.515625, 5.525625, 5.53875]; b 0.0040 (n 65, rms 1.99e-03); 518 s
  class E (b_near = 0.0035 <= 0.005, last T [5.5160937500000005, 5.52609375, 5.53921875]); x_c 2.3144807844190; ESC rmin 0.02126420439721127; T [5.47328125, 5.4928125, 5.49796875, 5.5062500000000005, 5.5160937500000005, 5.52609375, 5.53921875]; b 0.0040 (n 65, rms 2.03e-03); 358 s
```

memlog.csv: 322 samples, 2026-12-01T16:45:42 to 2026-12-01T17:39:59, minimum free memory 20.95 GiB.
