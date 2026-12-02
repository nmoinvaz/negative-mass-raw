# I97-win: the box-free s_min of the Alcubierre Witten operator to 40 v_c, certified per sector (#97)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/97. Code: main 36cbf61 or later,
`notes/warp/zero_modes_sectors.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i97`. Kit by the coordinator; the
coordinator does the analysis, and #98 fits the decay from these samples.

## Why

#69 found no real zero mode of the warp's Witten operator up to 10 v_c, and the box-free check of its review (check69.py, #69's closing
comment) gave s_min = 0.6568, 0.3476, 0.2217 at v/v_c = 1, 4, 10 for σR = 2 (0.6825, 0.3773, 0.2527 for σR = 4), the minimum at m = ½ and
−v, still falling at 10 v_c (`notes/warp/zero_modes.md`). This kit scans each J_z sector to 40 v_c and certifies every v in between.

## Method (in the script's docstring)

s_min(v) = inf ‖(S − vM)ψ‖/‖Sψ‖ on the cubic B-spline subspace of check69.py (an upper bound on the continuum value). Certificate: for any ψ,
‖(S − v′M)ψ‖ ≥ ‖(S − vM)ψ‖ − |v′ − v| ‖Mψ‖ and ‖Mψ‖ ≤ L ‖Sψ‖ with L = √λ_max(G̃) exact on the subspace, so s_min(v′) ≥ s_min(v) − L|v′ − v|.
Each step goes to v + (s_min(v) − 10⁻³)/L, so every v between samples has s_min > 10⁻³. s_min at a sample: Lanczos (random start,
three eigenvalues), checked against the dense solver at every 20th sample and at the scan's minimum. On the Mac, Lanczos matched dense to
3e-13 at ten points of σR = 2, and the dry runs reproduced check69's 0.65682 and 0.34757 at v/v_c = 1 and 4.

## What runs

| lane | steps |
|---|---|
| 0 | `planted`; mutation scans `mut_half` (σR = 2, m = ½, −v, to 10 v_c, τ doubled) and `mut_lip` (to 4 v_c, L shrunk 20-fold); σR = 4, m = ½, −v; σR = 2, m = 3/2 and 5/2, −v |
| 1 | σR = 4, m = ½, +v; σR = 2, m = 3/2 and 5/2, +v |
| 2 | σR = 4, m = 3/2, −v and +v; σR = 2, m = ½, +v |
| 3 | σR = 4, m = 5/2, −v and +v; σR = 2, m = ½, −v |

Discretization as check69.py: h = 0.1 (σR = 2) or 0.05 (σR = 4) to r = 4, then ×1.15 to r = 800; 24 θ intervals; n = 4784 (σR = 2, m = ½)
and 7124 (σR = 4). On the Mac (multithreaded BLAS) a scan to 4 v_c took 1.5 min at σR = 2 and one to 2 v_c 5 min at σR = 4; on the laptop at
one thread per lane a full σR = 4 scan may take several hours. Memory about 3 GB per σR = 4 process. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

    python3 zero_modes_sectors.py report --raw=<this folder>
    python3 zero_modes_sectors.py report --raw=<this folder> --dir=mut_half --to=10      (must fail C69)
    python3 zero_modes_sectors.py report --raw=<this folder> --dir=mut_lip --to=4        (must fail LIP)

- PL: `planted` exits 0 (P1 s_min(±i) < 10⁻³ for τ = 6/(1 + r²); P2 its real-v s_min above 0.5; P3 the quadratic-eigenvalue certificate
  at small n finds roots near ±i and no real root in [−3, 3]).
- CERT: every scan reaches 40 v_c and each step lies inside its certified cone (s_min > 10⁻³ for every |v| ≤ 40 v_c, on the subspace).
- LIP: no measured slope between samples exceeds the claimed L.
- LZ: Lanczos equals the dense solver within 10⁻⁹ wherever both ran.
- C69: at v/v_c = 1, 4, 10, the minimum over m = ½, 3/2, 5/2 and sign equals check69's value within 10⁻³ (#97's "agree with the review's
  box-free values").
- SECT: the top sector, m = 5/2, exceeds the lower sectors' least s_min by 0.05 at every sampled v (#97's margin, stated now). If it fails,
  sector 7/2 is added in a follow-up run before the sector sum is claimed.
- Mutations: `mut_half` fails C69 and `mut_lip` fails LIP.
- Reported: the least s_min over everything and where; the samples s_min(v) per sector and sign (for #98).

The runner reports numbers only.

## Run history

### Launch

2026-12-02 10:59:39, surface-laptop-4 (Windows, 4 cores), claude-me2 account. Code: worktree `negative-mass-i97`,
detached at main 36cbf61; python `negative-mass-venv314`. Four lanes (`run_lane.ps1 -Lane 0` to `-Lane 3`), one keepawake per lane and
one memsample, each through WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>` (`launch\launch97.ps1`; its record
is `launch\launch97.log`). One thread per lane, below-normal priority.

| lane | queue powershell pid | keepawake powershell pid | first step pid |
|---|---|---|---|
| 0 | 22680 | 2648 | 9320 (`planted`) |
| 1 | 26004 | 9940 | 25152 |
| 2 | 8228 | 26152 | 9520 |
| 3 | 23140 | 20988 | 7444 |

memsample powershell pid 11520. Free memory 21.5 GiB and load 5 % before the launch.

### End

Lane 1 ended 11:36:33, lane 2 11:40:05, lane 3 11:48:25, lane 0 12:06:52 (`queue_lane<L>.log`). 15 steps, all rc 0, none stopped at
14 h; every `logs\*.log.err` is empty; `lane0_done` to `lane3_done` each read `done`. Each keepawake ended with its lane (`queue.log`);
memsample ended 12:06:48 on the four `_done` files. `zero_modes_sectors.py report` (the criteria's commands) was not run by the runner.
The helper that writes the tables below is `launch\hist97.py`; its output is `launch\hist97_out.md`.

### Steps

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | planted | 2026-12-02T10:59:40 | 2026-12-02T11:08:50 | 0 | 550 | 1.65 | 108 |
| 0 | mut_half_scan_s2_m0.5_e-1 | 2026-12-02T11:08:50 | 2026-12-02T11:16:59 | 0 | 489 | 1.65 | 96 |
| 0 | mut_lip_scan_s2_m0.5_e-1 | 2026-12-02T11:16:59 | 2026-12-02T11:18:16 | 0 | 77 | 1.65 | 16 |
| 0 | scan_s4_m0.5_e-1 | 2026-12-02T11:18:16 | 2026-12-02T12:01:48 | 0 | 2612 | 3.42 | 512 |
| 0 | scan_s2_m1.5_e-1 | 2026-12-02T12:01:48 | 2026-12-02T12:05:07 | 0 | 199 | 1.55 | 38 |
| 0 | scan_s2_m2.5_e-1 | 2026-12-02T12:05:07 | 2026-12-02T12:06:52 | 0 | 105 | 1.55 | 22 |
| 1 | scan_s4_m0.5_e1 | 2026-12-02T10:59:40 | 2026-12-02T11:28:09 | 0 | 1709 | 3.42 | 336 |
| 1 | scan_s2_m1.5_e1 | 2026-12-02T11:28:09 | 2026-12-02T11:33:13 | 0 | 304 | 1.55 | 58 |
| 1 | scan_s2_m2.5_e1 | 2026-12-02T11:33:13 | 2026-12-02T11:36:33 | 0 | 200 | 1.55 | 40 |
| 2 | scan_s4_m1.5_e-1 | 2026-12-02T10:59:40 | 2026-12-02T11:13:33 | 0 | 833 | 3.19 | 164 |
| 2 | scan_s4_m1.5_e1 | 2026-12-02T11:13:33 | 2026-12-02T11:24:22 | 0 | 649 | 3.19 | 126 |
| 2 | scan_s2_m0.5_e1 | 2026-12-02T11:24:22 | 2026-12-02T11:40:05 | 0 | 943 | 1.65 | 186 |
| 3 | scan_s4_m2.5_e-1 | 2026-12-02T10:59:41 | 2026-12-02T11:08:28 | 0 | 527 | 3.19 | 104 |
| 3 | scan_s4_m2.5_e1 | 2026-12-02T11:08:28 | 2026-12-02T11:16:38 | 0 | 490 | 3.19 | 96 |
| 3 | scan_s2_m0.5_e-1 | 2026-12-02T11:16:38 | 2026-12-02T11:48:25 | 0 | 1907 | 1.65 | 374 |

`planted` P lines (`logs\planted.log`):

```
  P1 PASS: s_min(+-i) below 1e-3: 1.1e-04, 1.1e-04
  P2 PASS: real-v s_min above 0.5: 0.7520
  P3 PASS: the certificate finds roots near +-i and no real root in [-3, 3]: 4 roots within 2e-2 of +-i (-0.0000+0.9996j, -0.0000-0.9996j, 0.0000+1.0004j, 0.0000-1.0004j), real in range 0
planted: PASS
```

Last line of each `mut_*` log:

```
mut_half_scan_s2_m0.5_e-1 (rc 0): scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.4806, 79 samples to v/vc 10.000, reached True, least s 0.157817 at v/vc 10.000; 488 s
mut_lip_scan_s2_m0.5_e-1 (rc 0): scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.2403, 3 samples to v/vc 4.000, reached True, least s 0.347574 at v/vc 4.000; 76 s
```

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
scan sigma 4 m 0.5 sign -1: vc 2.470971, n 7124, L 0.3425, 170 samples to v/vc 40.000, reached True, least s 0.145838 at v/vc 40.000; 2611 s
scan sigma 2 m 1.5 sign -1: vc 3.744900, n 4600, L 0.1107, 45 samples to v/vc 40.000, reached True, least s 0.279461 at v/vc 40.000; 198 s
scan sigma 2 m 2.5 sign -1: vc 3.744900, n 4600, L 0.0756, 24 samples to v/vc 40.000, reached True, least s 0.411135 at v/vc 40.000; 104 s
scan sigma 4 m 0.5 sign +1: vc 2.470971, n 7124, L 0.3425, 93 samples to v/vc 40.000, reached True, least s 0.282931 at v/vc 40.000; 1708 s
scan sigma 2 m 1.5 sign +1: vc 3.744900, n 4600, L 0.1107, 34 samples to v/vc 40.000, reached True, least s 0.406843 at v/vc 40.000; 303 s
scan sigma 2 m 2.5 sign +1: vc 3.744900, n 4600, L 0.0756, 21 samples to v/vc 40.000, reached True, least s 0.513719 at v/vc 40.000; 199 s
scan sigma 4 m 1.5 sign -1: vc 2.470971, n 6850, L 0.1679, 43 samples to v/vc 40.000, reached True, least s 0.306845 at v/vc 40.000; 832 s
scan sigma 4 m 1.5 sign +1: vc 2.470971, n 6850, L 0.1679, 33 samples to v/vc 40.000, reached True, least s 0.420866 at v/vc 40.000; 647 s
scan sigma 2 m 0.5 sign +1: vc 3.744900, n 4784, L 0.2403, 100 samples to v/vc 40.000, reached True, least s 0.267109 at v/vc 40.000; 942 s
scan sigma 4 m 2.5 sign -1: vc 2.470971, n 6850, L 0.1192, 24 samples to v/vc 40.000, reached True, least s 0.430901 at v/vc 40.000; 527 s
scan sigma 4 m 2.5 sign +1: vc 2.470971, n 6850, L 0.1192, 21 samples to v/vc 40.000, reached True, least s 0.522264 at v/vc 40.000; 489 s
scan sigma 2 m 0.5 sign -1: vc 3.744900, n 4784, L 0.2403, 215 samples to v/vc 40.000, reached True, least s 0.120113 at v/vc 40.000; 1905 s
```

memlog.csv: 396 samples, 2026-12-02T10:59:41 to 2026-12-02T12:06:48, minimum free memory 11.73 GiB, largest sampler gap 11 s.
