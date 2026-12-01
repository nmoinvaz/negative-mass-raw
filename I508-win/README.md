# I508-win: a phantom scalar pulse into a black hole, and the horizon mass (#508)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/508. Code: main 6df7c95 or later,
`notes/wormhole_evolution/bh_phantom_pulse.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i508`. Thresholds p*_h from
`I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_phantom_pulse.py analyze --raw=<this folder>`).

## The setup

Family G at D = 4 (ghost pulse A = 0.95 p*_h and normal pulse B = 0.3 at x+ = 3) collapses to a black hole: its apparent horizon appears at
x+ = 2.4, mass M_AH ≈ 0.59 and drifting down as the wormhole's own phantom field falls in. A third field carries a Gaussian pulse of amplitude
C at x+ = 5.5, width 0.4: a ghost (eps3 = −1, the phantom pulse) or a normal field (eps3 = +1, the control). Each run is read against the
run without the pulse (C = 0) at the same h and x+: dM = M_AH(C) − M_AH(0) at x+ = 6.5, 7.0, 7.5; the pulse's energy E is the jump of the
Misner–Sharp mass across it on the initial ray, also against C = 0. On the Mac (h = 0.01, a development run): C = 0.03 gives E = ∓0.01319 and
dM = ∓0.0128.

## What runs

| lane | steps |
|---|---|
| 0 | h = 0.02, 0.01, 0.005: C = 0, then C = 0.01, 0.02, 0.03, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5 with eps3 = −1 and +1; then the mutation run `no_third` into `mut\` |
| 1 | h = 0.0025: the same 19 runs |

On the Mac a run takes 2 s (h = 0.005, 3.5 GB) and 9 s (h = 0.0025, 6.8 GB). Cap 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-01)

- PL: at the finest h, for C ≤ 0.03, the absorbed share dM / E at x+ = 7.0 is within 5 % of 1 for both signs.
- AS: at the finest h, for C ≤ 0.03, |dM(phantom) + dM(normal)| ≤ 5 % of |E| (the test-field limit is antisymmetric).
- CONV: dM at x+ = 7.0 at the two finest h (0.005 and 0.0025) agree within 1 % for every (C, sign).
- Reported, not gated: dM / E against C for each sign (the nonlinear departure); the first and last x+ with a horizon (whether a strong
  phantom pulse removes it); the area decrease r_AH(after) < r_AH(before) for the phantom side.
- Mutations: the run `no_third` (C forced to 0: E = 0, so PL cannot pass on it); analyze `--mutate=no_base` (no C = 0 subtraction: PL fails).
Prior work (the null-dust construction of Hayward & Koyama 2004, PRD 70, 101502) is in `notes/bh_to_wormhole.md`. The runner reports
numbers only.

## Run history

Runner: surface-laptop-4 (Windows), session negative-mass-win-i508-me2 (claude-me2). Code: worktree
`C:\Users\nathan\Source\negative-mass-i508`, detached at main 6df7c95. Kit 8f02fb2e, unedited. Launched 2026-12-01 12:30:17
(laptop local time) through WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c laneN.cmd`; the launchers and their
log are in `launch\`.

| process | pid | ended |
|---|---|---|
| lane 0 (powershell, `run_lane.ps1 -Lane 0`) | 18628 | 2026-12-01 12:34:31, `lane0_done` = done |
| lane 1 (powershell, `run_lane.ps1 -Lane 1`) | 7520 | 2026-12-01 12:37:30, `lane1_done` = done |
| keepawake, lane 0 | 9312 | 12:34:48 (`queue.log`) |
| keepawake, lane 1 | 17376 | 12:37:48 (`queue.log`) |
| memsample | 19936 | after `lane1_done`, last sample 12:37:25 |

77 steps (58 on lane 0, 19 on lane 1), all rc 0, none stopped at 2 h, no step relaunched. All 77 `logs\*.log.err` files are empty. Output:
76 run files in `runs\` and `mut\hk2_no_third.json`.

How the table was made (`launch\hist508.py`, nothing interpreted): start, end and rc from `queue_lane<L>.log` (1 s resolution, so wall is
end minus start to within 1 s); peak is the largest `PeakWorkingSet64` the sampler (every 10 s, `memlog.csv`) saw for the step's python
process, so it is a lower bound, and `-` means no sample fell inside the step. `samples` is the number of such sample readings. Lane 0
shares the laptop with lane 1.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | hk0_C0 | 2026-12-01T12:30:18 | 2026-12-01T12:30:21 | 0 | 3 | 0.07 | 2 |
| 0 | hk0_C0.01_e-1 | 2026-12-01T12:30:21 | 2026-12-01T12:30:23 | 0 | 2 | - | 0 |
| 0 | hk0_C0.01_e1 | 2026-12-01T12:30:23 | 2026-12-01T12:30:26 | 0 | 3 | - | 0 |
| 0 | hk0_C0.02_e-1 | 2026-12-01T12:30:26 | 2026-12-01T12:30:28 | 0 | 2 | - | 0 |
| 0 | hk0_C0.02_e1 | 2026-12-01T12:30:28 | 2026-12-01T12:30:30 | 0 | 2 | 0.08 | 2 |
| 0 | hk0_C0.03_e-1 | 2026-12-01T12:30:30 | 2026-12-01T12:30:32 | 0 | 2 | - | 0 |
| 0 | hk0_C0.03_e1 | 2026-12-01T12:30:32 | 2026-12-01T12:30:34 | 0 | 2 | - | 0 |
| 0 | hk0_C0.05_e-1 | 2026-12-01T12:30:34 | 2026-12-01T12:30:36 | 0 | 2 | - | 0 |
| 0 | hk0_C0.05_e1 | 2026-12-01T12:30:36 | 2026-12-01T12:30:38 | 0 | 2 | - | 0 |
| 0 | hk0_C0.1_e-1 | 2026-12-01T12:30:38 | 2026-12-01T12:30:40 | 0 | 2 | 0.13 | 2 |
| 0 | hk0_C0.1_e1 | 2026-12-01T12:30:40 | 2026-12-01T12:30:42 | 0 | 2 | - | 0 |
| 0 | hk0_C0.15_e-1 | 2026-12-01T12:30:42 | 2026-12-01T12:30:44 | 0 | 2 | - | 0 |
| 0 | hk0_C0.15_e1 | 2026-12-01T12:30:44 | 2026-12-01T12:30:46 | 0 | 2 | - | 0 |
| 0 | hk0_C0.2_e-1 | 2026-12-01T12:30:46 | 2026-12-01T12:30:48 | 0 | 2 | - | 0 |
| 0 | hk0_C0.2_e1 | 2026-12-01T12:30:48 | 2026-12-01T12:30:50 | 0 | 2 | 0.15 | 2 |
| 0 | hk0_C0.3_e-1 | 2026-12-01T12:30:50 | 2026-12-01T12:30:52 | 0 | 2 | - | 0 |
| 0 | hk0_C0.3_e1 | 2026-12-01T12:30:52 | 2026-12-01T12:30:54 | 0 | 2 | - | 0 |
| 0 | hk0_C0.5_e-1 | 2026-12-01T12:30:54 | 2026-12-01T12:30:56 | 0 | 2 | - | 0 |
| 0 | hk0_C0.5_e1 | 2026-12-01T12:30:56 | 2026-12-01T12:30:58 | 0 | 2 | - | 0 |
| 0 | hk1_C0 | 2026-12-01T12:30:58 | 2026-12-01T12:31:01 | 0 | 3 | 0.16 | 2 |
| 0 | hk1_C0.01_e-1 | 2026-12-01T12:31:01 | 2026-12-01T12:31:04 | 0 | 3 | - | 0 |
| 0 | hk1_C0.01_e1 | 2026-12-01T12:31:04 | 2026-12-01T12:31:08 | 0 | 4 | - | 0 |
| 0 | hk1_C0.02_e-1 | 2026-12-01T12:31:08 | 2026-12-01T12:31:11 | 0 | 3 | 0.22 | 2 |
| 0 | hk1_C0.02_e1 | 2026-12-01T12:31:11 | 2026-12-01T12:31:14 | 0 | 3 | - | 0 |
| 0 | hk1_C0.03_e-1 | 2026-12-01T12:31:14 | 2026-12-01T12:31:17 | 0 | 3 | - | 0 |
| 0 | hk1_C0.03_e1 | 2026-12-01T12:31:17 | 2026-12-01T12:31:20 | 0 | 3 | 0.60 | 2 |
| 0 | hk1_C0.05_e-1 | 2026-12-01T12:31:20 | 2026-12-01T12:31:23 | 0 | 3 | - | 0 |
| 0 | hk1_C0.05_e1 | 2026-12-01T12:31:23 | 2026-12-01T12:31:27 | 0 | 4 | - | 0 |
| 0 | hk1_C0.1_e-1 | 2026-12-01T12:31:27 | 2026-12-01T12:31:30 | 0 | 3 | 0.60 | 2 |
| 0 | hk1_C0.1_e1 | 2026-12-01T12:31:30 | 2026-12-01T12:31:33 | 0 | 3 | - | 0 |
| 0 | hk1_C0.15_e-1 | 2026-12-01T12:31:33 | 2026-12-01T12:31:36 | 0 | 3 | - | 0 |
| 0 | hk1_C0.15_e1 | 2026-12-01T12:31:36 | 2026-12-01T12:31:39 | 0 | 3 | - | 0 |
| 0 | hk1_C0.2_e-1 | 2026-12-01T12:31:39 | 2026-12-01T12:31:43 | 0 | 4 | 0.06 | 2 |
| 0 | hk1_C0.2_e1 | 2026-12-01T12:31:43 | 2026-12-01T12:31:45 | 0 | 2 | - | 0 |
| 0 | hk1_C0.3_e-1 | 2026-12-01T12:31:45 | 2026-12-01T12:31:48 | 0 | 3 | - | 0 |
| 0 | hk1_C0.3_e1 | 2026-12-01T12:31:48 | 2026-12-01T12:31:52 | 0 | 4 | 0.19 | 2 |
| 0 | hk1_C0.5_e-1 | 2026-12-01T12:31:52 | 2026-12-01T12:31:55 | 0 | 3 | - | 0 |
| 0 | hk1_C0.5_e1 | 2026-12-01T12:31:55 | 2026-12-01T12:31:58 | 0 | 3 | - | 0 |
| 0 | hk2_C0 | 2026-12-01T12:31:58 | 2026-12-01T12:32:05 | 0 | 7 | 0.36 | 2 |
| 0 | hk2_C0.01_e-1 | 2026-12-01T12:32:05 | 2026-12-01T12:32:13 | 0 | 8 | 1.66 | 2 |
| 0 | hk2_C0.01_e1 | 2026-12-01T12:32:13 | 2026-12-01T12:32:21 | 0 | 8 | 2.04 | 2 |
| 0 | hk2_C0.02_e-1 | 2026-12-01T12:32:21 | 2026-12-01T12:32:29 | 0 | 8 | - | 0 |
| 0 | hk2_C0.02_e1 | 2026-12-01T12:32:29 | 2026-12-01T12:32:36 | 0 | 7 | 0.25 | 2 |
| 0 | hk2_C0.03_e-1 | 2026-12-01T12:32:36 | 2026-12-01T12:32:44 | 0 | 8 | 1.28 | 2 |
| 0 | hk2_C0.03_e1 | 2026-12-01T12:32:44 | 2026-12-01T12:32:52 | 0 | 8 | 2.04 | 2 |
| 0 | hk2_C0.05_e-1 | 2026-12-01T12:32:52 | 2026-12-01T12:32:59 | 0 | 7 | - | 0 |
| 0 | hk2_C0.05_e1 | 2026-12-01T12:32:59 | 2026-12-01T12:33:07 | 0 | 8 | 0.23 | 2 |
| 0 | hk2_C0.1_e-1 | 2026-12-01T12:33:07 | 2026-12-01T12:33:15 | 0 | 8 | 0.52 | 2 |
| 0 | hk2_C0.1_e1 | 2026-12-01T12:33:15 | 2026-12-01T12:33:23 | 0 | 8 | 2.04 | 2 |
| 0 | hk2_C0.15_e-1 | 2026-12-01T12:33:23 | 2026-12-01T12:33:30 | 0 | 7 | - | 0 |
| 0 | hk2_C0.15_e1 | 2026-12-01T12:33:30 | 2026-12-01T12:33:38 | 0 | 8 | 0.20 | 2 |
| 0 | hk2_C0.2_e-1 | 2026-12-01T12:33:38 | 2026-12-01T12:33:45 | 0 | 7 | 1.18 | 2 |
| 0 | hk2_C0.2_e1 | 2026-12-01T12:33:45 | 2026-12-01T12:33:53 | 0 | 8 | 2.04 | 2 |
| 0 | hk2_C0.3_e-1 | 2026-12-01T12:33:53 | 2026-12-01T12:34:00 | 0 | 7 | - | 0 |
| 0 | hk2_C0.3_e1 | 2026-12-01T12:34:00 | 2026-12-01T12:34:08 | 0 | 8 | 0.22 | 2 |
| 0 | hk2_C0.5_e-1 | 2026-12-01T12:34:08 | 2026-12-01T12:34:15 | 0 | 7 | 0.96 | 2 |
| 0 | hk2_C0.5_e1 | 2026-12-01T12:34:16 | 2026-12-01T12:34:23 | 0 | 7 | 2.04 | 2 |
| 0 | mut_no_third | 2026-12-01T12:34:23 | 2026-12-01T12:34:31 | 0 | 8 | - | 0 |
| 1 | hk3_C0 | 2026-12-01T12:30:18 | 2026-12-01T12:30:47 | 0 | 29 | 7.82 | 6 |
| 1 | hk3_C0.01_e-1 | 2026-12-01T12:30:47 | 2026-12-01T12:31:13 | 0 | 26 | 7.79 | 6 |
| 1 | hk3_C0.01_e1 | 2026-12-01T12:31:13 | 2026-12-01T12:31:38 | 0 | 25 | 7.80 | 4 |
| 1 | hk3_C0.02_e-1 | 2026-12-01T12:31:38 | 2026-12-01T12:32:02 | 0 | 24 | 7.80 | 6 |
| 1 | hk3_C0.02_e1 | 2026-12-01T12:32:02 | 2026-12-01T12:32:28 | 0 | 26 | 7.80 | 4 |
| 1 | hk3_C0.03_e-1 | 2026-12-01T12:32:28 | 2026-12-01T12:32:53 | 0 | 25 | 7.80 | 6 |
| 1 | hk3_C0.03_e1 | 2026-12-01T12:32:53 | 2026-12-01T12:33:19 | 0 | 26 | 7.79 | 4 |
| 1 | hk3_C0.05_e-1 | 2026-12-01T12:33:19 | 2026-12-01T12:33:44 | 0 | 25 | 7.80 | 6 |
| 1 | hk3_C0.05_e1 | 2026-12-01T12:33:44 | 2026-12-01T12:34:10 | 0 | 26 | 7.80 | 4 |
| 1 | hk3_C0.1_e-1 | 2026-12-01T12:34:10 | 2026-12-01T12:34:34 | 0 | 24 | 7.80 | 6 |
| 1 | hk3_C0.1_e1 | 2026-12-01T12:34:34 | 2026-12-01T12:34:54 | 0 | 20 | 7.80 | 4 |
| 1 | hk3_C0.15_e-1 | 2026-12-01T12:34:54 | 2026-12-01T12:35:13 | 0 | 19 | 7.80 | 4 |
| 1 | hk3_C0.15_e1 | 2026-12-01T12:35:13 | 2026-12-01T12:35:33 | 0 | 20 | 4.74 | 2 |
| 1 | hk3_C0.2_e-1 | 2026-12-01T12:35:33 | 2026-12-01T12:35:53 | 0 | 20 | 4.74 | 4 |
| 1 | hk3_C0.2_e1 | 2026-12-01T12:35:53 | 2026-12-01T12:36:12 | 0 | 19 | 5.47 | 4 |
| 1 | hk3_C0.3_e-1 | 2026-12-01T12:36:12 | 2026-12-01T12:36:32 | 0 | 20 | 6.27 | 4 |
| 1 | hk3_C0.3_e1 | 2026-12-01T12:36:32 | 2026-12-01T12:36:51 | 0 | 19 | 6.27 | 4 |
| 1 | hk3_C0.5_e-1 | 2026-12-01T12:36:51 | 2026-12-01T12:37:11 | 0 | 20 | 7.79 | 4 |
| 1 | hk3_C0.5_e1 | 2026-12-01T12:37:11 | 2026-12-01T12:37:30 | 0 | 19 | 7.80 | 4 |

Last log line of each run (`logs\<step>.log`), in the order of the table:

```
run hk 0 h 0.02 dA 0.05 C 0 eps3 -1: first AH x+ 2.42, last 9.60; M_before 0.587733 M_after 0.514300 dM_AH -0.073433; dM_ray -0.045128; lost cols 320; 3 s
run hk 0 h 0.02 dA 0.05 C 0.01 eps3 -1: first AH x+ 2.42, last 9.74; M_before 0.587733 M_after 0.516275 dM_AH -0.071458; dM_ray -0.046593; lost cols 313; 1 s
run hk 0 h 0.02 dA 0.05 C 0.01 eps3 +1: first AH x+ 2.42, last 9.50; M_before 0.587733 M_after 0.513191 dM_AH -0.074542; dM_ray -0.043663; lost cols 325; 1 s
run hk 0 h 0.02 dA 0.05 C 0.02 eps3 -1: first AH x+ 2.42, last 10.18; M_before 0.587733 M_after 0.524147 dM_AH -0.063586; dM_ray -0.050987; lost cols 291; 1 s
run hk 0 h 0.02 dA 0.05 C 0.02 eps3 +1: first AH x+ 2.42, last 9.20; M_before 0.587733 M_after 0.512179 dM_AH -0.075553; dM_ray -0.039270; lost cols 340; 1 s
run hk 0 h 0.02 dA 0.05 C 0.03 eps3 -1: first AH x+ 2.42, last 11.48; M_before 0.587733 M_after 0.563427 dM_AH -0.024305; dM_ray -0.058314; lost cols 226; 1 s
run hk 0 h 0.02 dA 0.05 C 0.03 eps3 +1: first AH x+ 2.42, last 12.70; M_before 0.587733 M_after 0.625095 dM_AH +0.037362; dM_ray -0.031950; lost cols 165; 1 s
run hk 0 h 0.02 dA 0.05 C 0.05 eps3 -1: first AH x+ 2.42, last 9.76; M_before 0.587733 M_after 0.495536 dM_AH -0.092197; dM_ray -0.081773; lost cols 312; 1 s
run hk 0 h 0.02 dA 0.05 C 0.05 eps3 +1: first AH x+ 2.42, last 15.32; M_before 0.587733 M_after 0.777381 dM_AH +0.189649; dM_ray -0.008541; lost cols 34; 1 s
run hk 0 h 0.02 dA 0.05 C 0.1 eps3 -1: first AH x+ 2.42, last 7.90; M_before 0.587733 M_after 0.387452 dM_AH -0.200281; dM_ray -0.192052; lost cols 405; 1 s
run hk 0 h 0.02 dA 0.05 C 0.1 eps3 +1: first AH x+ 2.42, last 16.00; M_before 0.587733 M_after 0.649903 dM_AH +0.062170; dM_ray +0.100878; lost cols 200; 1 s
run hk 0 h 0.02 dA 0.05 C 0.15 eps3 -1: first AH x+ 2.42, last 5.90; M_before 0.587733 M_after 0.556282 dM_AH -0.031451; dM_ray -0.377000; lost cols 465; 1 s
run hk 0 h 0.02 dA 0.05 C 0.15 eps3 +1: first AH x+ 2.42, last 16.00; M_before 0.587733 M_after 0.805621 dM_AH +0.217888; dM_ray +0.282099; lost cols 0; 1 s
run hk 0 h 0.02 dA 0.05 C 0.2 eps3 -1: first AH x+ 2.42, last 5.74; M_before 0.587733 M_after 0.566862 dM_AH -0.020870; dM_ray -0.638351; lost cols 465; 1 s
run hk 0 h 0.02 dA 0.05 C 0.2 eps3 +1: first AH x+ 2.42, last 16.00; M_before 0.587733 M_after 1.053274 dM_AH +0.465542; dM_ray +0.533414; lost cols 0; 1 s
run hk 0 h 0.02 dA 0.05 C 0.3 eps3 -1: first AH x+ 2.42, last 5.32; M_before 0.587733 M_after 0.577131 dM_AH -0.010601; dM_ray -1.400750; lost cols 465; 1 s
run hk 0 h 0.02 dA 0.05 C 0.3 eps3 +1: first AH x+ 2.42, last 5.94; M_before 0.587733 M_after 0.603642 dM_AH +0.015909; dM_ray +1.236169; lost cols 465; 1 s
run hk 0 h 0.02 dA 0.05 C 0.5 eps3 -1: first AH x+ 2.42, last 5.10; M_before 0.587732 M_after 0.577575 dM_AH -0.010158; dM_ray -3.999558; lost cols 465; 1 s
run hk 0 h 0.02 dA 0.05 C 0.5 eps3 +1: first AH x+ 2.42, last 5.24; M_before 0.587733 M_after 0.592315 dM_AH +0.004582; dM_ray +3.335438; lost cols 465; 1 s
run hk 1 h 0.01 dA 0.05 C 0 eps3 -1: first AH x+ 2.38, last 12.22; M_before 0.587706 M_after 0.550417 dM_AH -0.037288; dM_ray -0.045138; lost cols 378; 2 s
run hk 1 h 0.01 dA 0.05 C 0.01 eps3 -1: first AH x+ 2.38, last 12.90; M_before 0.587706 M_after 0.574713 dM_AH -0.012992; dM_ray -0.046603; lost cols 310; 2 s
run hk 1 h 0.01 dA 0.05 C 0.01 eps3 +1: first AH x+ 2.38, last 11.73; M_before 0.587706 M_after 0.535813 dM_AH -0.051892; dM_ray -0.043674; lost cols 427; 2 s
run hk 1 h 0.01 dA 0.05 C 0.02 eps3 -1: first AH x+ 2.38, last 10.17; M_before 0.587706 M_after 0.496184 dM_AH -0.091522; dM_ray -0.050998; lost cols 583; 2 s
run hk 1 h 0.01 dA 0.05 C 0.02 eps3 +1: first AH x+ 2.38, last 10.77; M_before 0.587706 M_after 0.514069 dM_AH -0.073636; dM_ray -0.039281; lost cols 523; 2 s
run hk 1 h 0.01 dA 0.05 C 0.03 eps3 -1: first AH x+ 2.38, last 11.52; M_before 0.587706 M_after 0.523127 dM_AH -0.064578; dM_ray -0.058324; lost cols 448; 2 s
run hk 1 h 0.01 dA 0.05 C 0.03 eps3 +1: first AH x+ 2.38, last 12.81; M_before 0.587706 M_after 0.575365 dM_AH -0.012340; dM_ray -0.031960; lost cols 319; 2 s
run hk 1 h 0.01 dA 0.05 C 0.05 eps3 -1: first AH x+ 2.38, last 9.74; M_before 0.587706 M_after 0.469886 dM_AH -0.117820; dM_ray -0.081783; lost cols 626; 3 s
run hk 1 h 0.01 dA 0.05 C 0.05 eps3 +1: first AH x+ 2.38, last 15.98; M_before 0.587706 M_after 0.729654 dM_AH +0.141948; dM_ray -0.008551; lost cols 2; 2 s
run hk 1 h 0.01 dA 0.05 C 0.1 eps3 -1: first AH x+ 2.38, last 7.89; M_before 0.587706 M_after 0.372905 dM_AH -0.214800; dM_ray -0.192060; lost cols 811; 2 s
run hk 1 h 0.01 dA 0.05 C 0.1 eps3 +1: first AH x+ 2.38, last 13.31; M_before 0.587706 M_after 0.635122 dM_AH +0.047416; dM_ray +0.100866; lost cols 269; 2 s
run hk 1 h 0.01 dA 0.05 C 0.15 eps3 -1: first AH x+ 2.38, last 6.90; M_before 0.587706 M_after 0.295186 dM_AH -0.292519; dM_ray -0.377006; lost cols 910; 2 s
run hk 1 h 0.01 dA 0.05 C 0.15 eps3 +1: first AH x+ 2.38, last 16.00; M_before 0.587706 M_after 0.804775 dM_AH +0.217070; dM_ray +0.282085; lost cols 0; 2 s
run hk 1 h 0.01 dA 0.05 C 0.2 eps3 -1: first AH x+ 2.38, last 5.74; M_before 0.587706 M_after 0.566864 dM_AH -0.020842; dM_ray -0.638353; lost cols 930; 2 s
run hk 1 h 0.01 dA 0.05 C 0.2 eps3 +1: first AH x+ 2.38, last 16.00; M_before 0.587706 M_after 1.052252 dM_AH +0.464547; dM_ray +0.533399; lost cols 0; 2 s
run hk 1 h 0.01 dA 0.05 C 0.3 eps3 -1: first AH x+ 2.38, last 5.36; M_before 0.587706 M_after 0.577803 dM_AH -0.009903; dM_ray -1.400739; lost cols 930; 2 s
run hk 1 h 0.01 dA 0.05 C 0.3 eps3 +1: first AH x+ 2.38, last 5.95; M_before 0.587706 M_after 0.603629 dM_AH +0.015924; dM_ray +1.236155; lost cols 930; 2 s
run hk 1 h 0.01 dA 0.05 C 0.5 eps3 -1: first AH x+ 2.38, last 5.19; M_before 0.587705 M_after 0.577789 dM_AH -0.009916; dM_ray -3.999495; lost cols 930; 3 s
run hk 1 h 0.01 dA 0.05 C 0.5 eps3 +1: first AH x+ 2.38, last 5.25; M_before 0.587706 M_after 0.592266 dM_AH +0.004560; dM_ray +3.335687; lost cols 930; 2 s
run hk 2 h 0.005 dA 0.05 C 0 eps3 -1: first AH x+ 2.37, last 12.22; M_before 0.587696 M_after 0.514682 dM_AH -0.073014; dM_ray -0.045141; lost cols 755; 6 s
run hk 2 h 0.005 dA 0.05 C 0.01 eps3 -1: first AH x+ 2.37, last 12.95; M_before 0.587696 M_after 0.532892 dM_AH -0.054804; dM_ray -0.046606; lost cols 611; 7 s
run hk 2 h 0.005 dA 0.05 C 0.01 eps3 +1: first AH x+ 2.37, last 11.71; M_before 0.587696 M_after 0.504452 dM_AH -0.083244; dM_ray -0.043676; lost cols 857; 8 s
run hk 2 h 0.005 dA 0.05 C 0.02 eps3 -1: first AH x+ 2.37, last 11.63; M_before 0.587696 M_after 0.499209 dM_AH -0.088486; dM_ray -0.051000; lost cols 873; 7 s
run hk 2 h 0.005 dA 0.05 C 0.02 eps3 +1: first AH x+ 2.37, last 12.92; M_before 0.587696 M_after 0.534800 dM_AH -0.052895; dM_ray -0.039283; lost cols 616; 7 s
run hk 2 h 0.005 dA 0.05 C 0.03 eps3 -1: first AH x+ 2.37, last 11.51; M_before 0.587696 M_after 0.493009 dM_AH -0.094686; dM_ray -0.058326; lost cols 898; 7 s
run hk 2 h 0.005 dA 0.05 C 0.03 eps3 +1: first AH x+ 2.37, last 12.83; M_before 0.587696 M_after 0.535085 dM_AH -0.052611; dM_ray -0.031963; lost cols 634; 7 s
run hk 2 h 0.005 dA 0.05 C 0.05 eps3 -1: first AH x+ 2.37, last 11.27; M_before 0.587696 M_after 0.475899 dM_AH -0.111797; dM_ray -0.081785; lost cols 947; 7 s
run hk 2 h 0.005 dA 0.05 C 0.05 eps3 +1: first AH x+ 2.37, last 16.00; M_before 0.587696 M_after 0.630795 dM_AH +0.043100; dM_ray -0.008554; lost cols 0; 7 s
run hk 2 h 0.005 dA 0.05 C 0.1 eps3 -1: first AH x+ 2.37, last 8.88; M_before 0.587696 M_after 0.369982 dM_AH -0.217713; dM_ray -0.192062; lost cols 1424; 7 s
run hk 2 h 0.005 dA 0.05 C 0.1 eps3 +1: first AH x+ 2.37, last 15.26; M_before 0.587696 M_after 0.638183 dM_AH +0.050488; dM_ray +0.100863; lost cols 149; 7 s
run hk 2 h 0.005 dA 0.05 C 0.15 eps3 -1: first AH x+ 2.37, last 6.90; M_before 0.587696 M_after 0.265126 dM_AH -0.322570; dM_ray -0.377008; lost cols 1820; 6 s
run hk 2 h 0.005 dA 0.05 C 0.15 eps3 +1: first AH x+ 2.37, last 16.00; M_before 0.587696 M_after 0.804447 dM_AH +0.216752; dM_ray +0.282082; lost cols 0; 7 s
run hk 2 h 0.005 dA 0.05 C 0.2 eps3 -1: first AH x+ 2.37, last 5.80; M_before 0.587696 M_after 0.563446 dM_AH -0.024249; dM_ray -0.638354; lost cols 1860; 7 s
run hk 2 h 0.005 dA 0.05 C 0.2 eps3 +1: first AH x+ 2.37, last 16.00; M_before 0.587696 M_after 1.051906 dM_AH +0.464210; dM_ray +0.533395; lost cols 0; 7 s
run hk 2 h 0.005 dA 0.05 C 0.3 eps3 -1: first AH x+ 2.37, last 5.64; M_before 0.587695 M_after 0.571525 dM_AH -0.016171; dM_ray -1.400736; lost cols 1860; 7 s
run hk 2 h 0.005 dA 0.05 C 0.3 eps3 +1: first AH x+ 2.37, last 5.96; M_before 0.587696 M_after 0.603626 dM_AH +0.015930; dM_ray +1.236152; lost cols 1860; 7 s
run hk 2 h 0.005 dA 0.05 C 0.5 eps3 -1: first AH x+ 2.37, last 5.20; M_before 0.587695 M_after 0.577545 dM_AH -0.010150; dM_ray -3.999479; lost cols 1860; 6 s
run hk 2 h 0.005 dA 0.05 C 0.5 eps3 +1: first AH x+ 2.37, last 5.25; M_before 0.587696 M_after 0.592517 dM_AH +0.004822; dM_ray +3.335747; lost cols 1860; 7 s
run hk 2 h 0.005 dA 0.05 C 0 eps3 -1: first AH x+ 2.37, last 12.22; M_before 0.587696 M_after 0.514682 dM_AH -0.073014; dM_ray -0.045141; lost cols 755; 7 s
run hk 3 h 0.0025 dA 0.05 C 0 eps3 -1: first AH x+ 2.35, last 15.24; M_before 0.587695 M_after 0.565794 dM_AH -0.021901; dM_ray -0.045142; lost cols 304; 28 s
run hk 3 h 0.0025 dA 0.05 C 0.01 eps3 -1: first AH x+ 2.35, last 12.95; M_before 0.587695 M_after 0.501733 dM_AH -0.085962; dM_ray -0.046606; lost cols 1222; 25 s
run hk 3 h 0.0025 dA 0.05 C 0.01 eps3 +1: first AH x+ 2.35, last 13.44; M_before 0.587695 M_after 0.513450 dM_AH -0.074245; dM_ray -0.043677; lost cols 1023; 24 s
run hk 3 h 0.0025 dA 0.05 C 0.02 eps3 -1: first AH x+ 2.35, last 13.47; M_before 0.587695 M_after 0.511439 dM_AH -0.076256; dM_ray -0.051001; lost cols 1011; 23 s
run hk 3 h 0.0025 dA 0.05 C 0.02 eps3 +1: first AH x+ 2.35, last 12.91; M_before 0.587695 M_after 0.504347 dM_AH -0.083349; dM_ray -0.039284; lost cols 1236; 25 s
run hk 3 h 0.0025 dA 0.05 C 0.03 eps3 -1: first AH x+ 2.35, last 13.38; M_before 0.587695 M_after 0.506557 dM_AH -0.081138; dM_ray -0.058327; lost cols 1048; 24 s
run hk 3 h 0.0025 dA 0.05 C 0.03 eps3 +1: first AH x+ 2.35, last 16.00; M_before 0.587695 M_after 0.547058 dM_AH -0.040637; dM_ray -0.031964; lost cols 0; 25 s
run hk 3 h 0.0025 dA 0.05 C 0.05 eps3 -1: first AH x+ 2.35, last 13.63; M_before 0.587695 M_after 0.505698 dM_AH -0.081997; dM_ray -0.081786; lost cols 947; 24 s
run hk 3 h 0.0025 dA 0.05 C 0.05 eps3 +1: first AH x+ 2.35, last 16.00; M_before 0.587695 M_after 0.579384 dM_AH -0.008311; dM_ray -0.008555; lost cols 0; 25 s
run hk 3 h 0.0025 dA 0.05 C 0.1 eps3 -1: first AH x+ 2.35, last 10.12; M_before 0.587695 M_after 0.373133 dM_AH -0.214562; dM_ray -0.192063; lost cols 2352; 23 s
run hk 3 h 0.0025 dA 0.05 C 0.1 eps3 +1: first AH x+ 2.35, last 16.00; M_before 0.587695 M_after 0.636037 dM_AH +0.048342; dM_ray +0.100863; lost cols 0; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.15 eps3 -1: first AH x+ 2.35, last 6.90; M_before 0.587695 M_after 0.257887 dM_AH -0.329808; dM_ray -0.377008; lost cols 3641; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.15 eps3 +1: first AH x+ 2.35, last 16.00; M_before 0.587695 M_after 0.804319 dM_AH +0.216624; dM_ray +0.282081; lost cols 0; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.2 eps3 -1: first AH x+ 2.35, last 5.99; M_before 0.587695 M_after 0.536482 dM_AH -0.051213; dM_ray -0.638354; lost cols 3720; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.2 eps3 +1: first AH x+ 2.35, last 16.00; M_before 0.587695 M_after 1.051872 dM_AH +0.464177; dM_ray +0.533395; lost cols 0; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.3 eps3 -1: first AH x+ 2.35, last 5.64; M_before 0.587695 M_after 0.571639 dM_AH -0.016056; dM_ray -1.400737; lost cols 3720; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.3 eps3 +1: first AH x+ 2.35, last 5.96; M_before 0.587695 M_after 0.603625 dM_AH +0.015930; dM_ray +1.236152; lost cols 3720; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.5 eps3 -1: first AH x+ 2.35, last 5.21; M_before 0.587695 M_after 0.577543 dM_AH -0.010152; dM_ray -3.999479; lost cols 3720; 19 s
run hk 3 h 0.0025 dA 0.05 C 0.5 eps3 +1: first AH x+ 2.35, last 5.25; M_before 0.587695 M_after 0.592746 dM_AH +0.005051; dM_ray +3.335766; lost cols 3720; 18 s
```

memlog.csv: 43 samples, 2026-12-01T12:30:19 to 2026-12-01T12:37:25, minimum free memory 12.89 GiB.

The mutation run `mut_no_third` (`--mutate=no_third`, h = 0.005) prints the same M_before, M_after, dM_AH, dM_ray and lost cols as
`hk2_C0` (the C = 0 run at h = 0.005).
