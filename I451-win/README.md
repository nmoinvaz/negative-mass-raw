# I451-win: G at D = 6, the departure slope at B = 0.04, 0.07 and 0.2 (#451)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/451. Code: main bdbc02d or later
(#324's `departure_lifetime.py pair --B= --bis=`, #326's `drift_b6_long.py bisect`), worktree `C:\Users\nathan\Source\negative-mass-i451`.
Kit by the coordinator. p*_h: #228's bisections (`I228-dh610/runs/bisect`, B = 0.04, 0.07 at both h, hi − lo ≤ 8.5e-13), #326's (B = 0.2,
h = 0.0025, 8.7e-13), and B = 0.2 at h = 0.00125 resumed here from #444's points (bracket 4.3e-10) to 1e-12.

## What runs

| lane | steps |
|---|---|
| 0 | `drift_b6_long.py bisect --B=0.2 --hk=2 --resume=<I444-win points> --tol=1e-12`, then pairs B = 0.2 at hk 1 and 2, δ = 1e-11 and 1e-12 |
| 1 | pairs B = 0.04 and 0.07 at hk 1 and 2, δ = 1e-11 and 1e-12 |

Each pair: `departure_lifetime.py pair --D=6 --hk=K --delta=δ --tcap=28 --B=B --bis=DIR --out=runs\pairs`. On the Mac one side at hk 1 took
35 s; hk 2 about 4 times that; a bisection run at hk 2 took about 4 min on the laptop in #444. Cap 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- RUNS: every step rc 0; B = 0.2's bisection at hk 2 reaches hi − lo ≤ 1e-12; every pair has fates (−1, +1) with its events inside t ≤ 28.
- SLOPE (#451's acceptance, #324's definitions): in each linear window of each pair, the slope of ε r_th equals r_th/(W − ṙ) to 2 % and the
  slope of ε equals r_th/W to 2 %, read with `departure_lifetime.py`'s own window and slope functions, unchanged, at each B, h and δ.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

### Launch

Launched 2026-11-29 21:05:32 (local) through WMI `Win32_Process.Create` of `conhost.exe --headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File run_lane.ps1 -Lane L`, one keep-awake per lane on that lane's powershell, then `memsample.ps1`. Worktree detached at main bdbc02d.

| process | pid |
|---|---|
| lane 0 conhost | 22984 |
| lane 0 powershell (run_lane.ps1) | 26620 |
| lane 0 keepawake.ps1 | 18128 |
| lane 1 conhost | 26288 |
| lane 1 powershell (run_lane.ps1) | 10308 |
| lane 1 keepawake.ps1 | 21792 |
| memsample.ps1 | 19388 |

First steps: lane 0 `bisect_B0.2_hk2` (pid 21612 launcher), lane 1 `pair_B0.04_hk1_d1e-11` (pid 4120 launcher). Free memory 14.06 GiB at the first sample, no other python running.

### Result (2026-11-29 21:05:32 to 2026-11-30 00:05:05; numbers copied from the stored files, nothing interpreted)

Tables below are `tables.md`, written by `python -X utf8 table451.py > tables.md` from this folder (a Python with numpy; it reads `queue_lane*.log`,
`memlog.csv`, `runs\bisect_B0.2_hk2` and `runs\pairs`, and the stored brackets of `I228-dh610` and `I326-dh610`). Peak working set per step is the
largest `peak` in `memlog.csv` over the step's launcher pid and its child.

- All 13 steps rc 0; `lane0_done` and `lane1_done` both read `done`. Lane 1 (8 pairs) ran 41 min 16 s, lane 0 (bisection and 4 pairs) 2 h 59 min 33 s.
- Bisection B = 0.2, hk 2: hi - lo 8.406e-13, p*_h 0.07658660203644341, 9 new runs on #444's 31 stored points (40 points stored), 2 h 39 min 57 s.
- Pairs with fate40 (-1, +1): 4 of 12 (B = 0.04 hk 1 delta 1e-11; B = 0.07 hk 1 delta 1e-11 and 1e-12; B = 0.07 hk 2 delta 1e-11). Pairs with a different
  fate40 pair: B = 0.04 hk 1 delta 1e-12 (1, 1); B = 0.04 hk 2 both deltas (-1, -1); B = 0.07 hk 2 delta 1e-12 (-1, -1); the four B = 0.2 pairs (0, 0).
- B = 0.2: no run of the eight has a #40 event inside t <= 28 (T40 none, fate_loc 1 on all); the e:2.0 and e:3.0 crossings agree to four digits across the
  minus and plus sides and both deltas at each hk (8.7470, 16.8812 at hk 2; 8.7531, 16.8904 at hk 1). The bisection's last three runs (A - p*_h = -1.26e-12, -4.2e-13, +4.2e-13) have T 44.50, 47.40 and 66.35
  (`points.jsonl`), beyond the pairs' tcap = 28.
- At B = 0.04 hk 2, the plus side at delta 1e-11 (A = 0.001461443908168885) has fate40 -1 and lies 9.73e-12 above #228's stored hi.

### Steps

| lane | step | start | end | rc | wall | peak working set (GiB) |
|---|---|---|---|---|---|---|
| 0 | bisect_B0.2_hk2 | 21:05:32 | 23:45:29 | 0 | 2 h 39 min 57 s | 0.21 |
| 0 | pair_B0.2_hk1_d1e-11 | 23:45:29 | 23:47:19 | 0 | 1 min 50 s | 0.15 |
| 0 | pair_B0.2_hk1_d1e-12 | 23:47:19 | 23:49:33 | 0 | 2 min 14 s | 0.15 |
| 0 | pair_B0.2_hk2_d1e-11 | 23:49:33 | 23:57:29 | 0 | 7 min 56 s | 0.18 |
| 0 | pair_B0.2_hk2_d1e-12 | 23:57:29 | 00:05:05 | 0 | 7 min 36 s | 0.18 |
| 1 | pair_B0.04_hk1_d1e-11 | 21:05:32 | 21:07:45 | 0 | 2 min 13 s | 0.17 |
| 1 | pair_B0.04_hk1_d1e-12 | 21:07:45 | 21:09:58 | 0 | 2 min 13 s | 0.15 |
| 1 | pair_B0.04_hk2_d1e-11 | 21:09:58 | 21:16:46 | 0 | 6 min 48 s | 0.16 |
| 1 | pair_B0.04_hk2_d1e-12 | 21:16:46 | 21:24:04 | 0 | 7 min 18 s | 0.16 |
| 1 | pair_B0.07_hk1_d1e-11 | 21:24:04 | 21:26:20 | 0 | 2 min 16 s | 0.15 |
| 1 | pair_B0.07_hk1_d1e-12 | 21:26:20 | 21:28:44 | 0 | 2 min 24 s | 0.15 |
| 1 | pair_B0.07_hk2_d1e-11 | 21:28:44 | 21:38:04 | 0 | 9 min 20 s | 0.18 |
| 1 | pair_B0.07_hk2_d1e-12 | 21:38:04 | 21:46:48 | 0 | 8 min 44 s | 0.17 |

Minimum free physical memory in memlog.csv: 13.17 GiB (1060 samples).

### Bisection

- B = 0.2, hk 2, h = 0.00125: lo 0.07658660203602312, hi 0.07658660203686368, hi - lo 8.406e-13, p*_h 0.07658660203644341, runs 41 (40 points stored), tol 1e-12, stopped None, error None, secs 9595

### p*_h bracket each pair started from (summary.json of the folder named)

| B | hk | folder | lo | hi | hi - lo | p*_h used |
|---|---|---|---|---|---|---|
| 0.04 | 1 | I228-dh610/runs/bisect/D6_B0.04_h0.0025/summary.json | 0.0018753606083973602 | 0.0018753606089549906 | 5.576e-13 | 0.0018753606086761754 |
| 0.04 | 2 | I228-dh610/runs/bisect/D6_B0.04_h0.00125/summary.json | 0.0014614438978999029 | 0.0014614438984378668 | 5.380e-13 | 0.001461443898168885 |
| 0.07 | 1 | I228-dh610/runs/bisect/D6_B0.07_h0.0025/summary.json | 0.0049709063379725325 | 0.004970906338826403 | 8.539e-13 | 0.004970906338399468 |
| 0.07 | 2 | I228-dh610/runs/bisect/D6_B0.07_h0.00125/summary.json | 0.0045643929489725624 | 0.00456439294979632 | 8.238e-13 | 0.004564392949384441 |
| 0.2 | 1 | I326-dh610/runs/bisect/D6_B0.2_h0.0025/summary.json | 0.07681202535021378 | 0.07681202535108508 | 8.713e-13 | 0.07681202535064943 |
| 0.2 | 2 | I451-win/runs/bisect_B0.2_hk2/D6_B0.2_h0.00125/summary.json | 0.07658660203602312 | 0.07658660203686368 | 8.406e-13 | 0.07658660203644341 |

### Fates per pair

| B | hk | delta | fate40 (-, +) | T40 (-, +) | fate_loc (-, +) |
|---|---|---|---|---|---|
| 0.04 | 1 | 1e-11 | (-1, 1) | (13.2724, 16.3077) | (-1, 1) |
| 0.04 | 1 | 1e-12 | (1, 1) | (20.5856, 17.3223) | (1, 1) |
| 0.04 | 2 | 1e-11 | (-1, -1) | (12.8145, 13.7815) | (-1, -1) |
| 0.04 | 2 | 1e-12 | (-1, -1) | (13.0726, 13.0930) | (-1, -1) |
| 0.07 | 1 | 1e-11 | (-1, 1) | (15.9824, 20.3735) | (0, 1) |
| 0.07 | 1 | 1e-12 | (-1, 1) | (17.1491, 21.9150) | (0, 1) |
| 0.07 | 2 | 1e-11 | (-1, 1) | (15.8109, 20.6643) | (0, 1) |
| 0.07 | 2 | 1e-12 | (-1, -1) | (16.8618, 18.0144) | (0, 0) |
| 0.2 | 1 | 1e-11 | (0, 0) | (none, none) | (1, 1) |
| 0.2 | 1 | 1e-12 | (0, 0) | (none, none) | (1, 1) |
| 0.2 | 2 | 1e-11 | (0, 0) | (none, none) | (1, 1) |
| 0.2 | 2 | 1e-12 | (0, 0) | (none, none) | (1, 1) |

### Pairs

| B | hk | h | delta | side | A | fate40 | T40 | fate_loc | c:0.75 (t, tau) | c:0.5 (t, tau) | e:2.0 (t, tau) | e:3.0 (t, tau) | last t | slices | secs | outside stored bracket by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 2 | 0.00125 | 1e-11 | -1 | 0.001461443888168885 | -1 | 12.8145 | -1 | (14.1936, 14.2789) | (14.2702, 14.4668) | - | - | 14.28 | 16152 | 202 | +9.73e-12 |
| 0.04 | 2 | 0.00125 | 1e-11 | +1 | 0.001461443908168885 | -1 | 13.7815 | -1 | (15.1708, 15.2518) | (15.2442, 15.4352) | - | - | 15.25 | 17254 | 205 | +9.73e-12 |
| 0.04 | 2 | 0.00125 | 1e-12 | -1 | 0.001461443897168885 | -1 | 13.0726 | -1 | (14.4446, 14.5288) | (14.5204, 14.7155) | - | - | 14.53 | 16435 | 206 | +7.31e-13 |
| 0.04 | 2 | 0.00125 | 1e-12 | +1 | 0.001461443899168885 | -1 | 13.0930 | -1 | (14.4656, 14.5497) | (14.5414, 14.7364) | - | - | 14.55 | 16459 | 231 | +7.31e-13 |
| 0.04 | 1 | 0.0025 | 1e-11 | -1 | 0.0018753605986761754 | -1 | 13.2724 | -1 | (14.6521, 14.7357) | (14.7276, 14.9221) | - | - | 14.73 | 8334 | 63 | +9.72e-12 |
| 0.04 | 1 | 0.0025 | 1e-11 | +1 | 0.0018753606186761754 | 1 | 16.3077 | 1 | - | - | (16.4532, 15.3952) | (18.2414, 15.9069) | 28.00 | 15838 | 69 | +9.72e-12 |
| 0.04 | 1 | 0.0025 | 1e-12 | -1 | 0.0018753606076761754 | 1 | 20.5856 | 1 | - | - | (20.7980, 19.7590) | (22.6076, 20.3153) | 28.00 | 15838 | 66 | +7.21e-13 |
| 0.04 | 1 | 0.0025 | 1e-12 | +1 | 0.0018753606096761754 | 1 | 17.3223 | 1 | - | - | (17.4981, 16.4446) | (19.2910, 16.9665) | 28.00 | 15838 | 65 | +7.21e-13 |
| 0.07 | 2 | 0.00125 | 1e-11 | -1 | 0.004564392939384441 | -1 | 15.8109 | 0 | (17.3637, 17.1729) | - | - | - | 17.38 | 19666 | 282 | +9.59e-12 |
| 0.07 | 2 | 0.00125 | 1e-11 | +1 | 0.004564392959384441 | 1 | 20.6643 | 1 | - | - | (18.4789, 17.3828) | (20.5992, 18.3926) | 28.00 | 31677 | 276 | +9.59e-12 |
| 0.07 | 2 | 0.00125 | 1e-12 | -1 | 0.004564392948384441 | -1 | 16.8618 | 0 | (18.4691, 18.2601) | - | - | - | 18.49 | 20913 | 243 | +5.88e-13 |
| 0.07 | 2 | 0.00125 | 1e-12 | +1 | 0.004564392950384442 | -1 | 18.0144 | 0 | (19.6864, 19.4574) | - | - | - | 19.70 | 22288 | 280 | +5.88e-13 |
| 0.07 | 1 | 0.0025 | 1e-11 | -1 | 0.004970906328399468 | -1 | 15.9824 | 0 | (17.5408, 17.3473) | - | - | - | 17.56 | 9932 | 61 | +9.57e-12 |
| 0.07 | 1 | 0.0025 | 1e-11 | +1 | 0.004970906348399468 | 1 | 20.3735 | 1 | - | - | (18.2508, 17.1536) | (20.3576, 18.1460) | 28.00 | 15838 | 74 | +9.57e-12 |
| 0.07 | 1 | 0.0025 | 1e-12 | -1 | 0.0049709063373994675 | -1 | 17.1491 | 0 | (18.7615, 18.5480) | - | - | - | 18.78 | 10621 | 67 | +5.73e-13 |
| 0.07 | 1 | 0.0025 | 1e-12 | +1 | 0.004970906339399468 | 1 | 21.9150 | 1 | - | - | (19.4745, 18.3811) | (21.6490, 19.4595) | 28.00 | 15838 | 75 | +5.73e-13 |
| 0.2 | 2 | 0.00125 | 1e-11 | -1 | 0.0765866020264434 | 0 | None | 1 | - | - | (8.7470, 6.7010) | (16.8812, 13.5428) | 28.00 | 31677 | 246 | +9.58e-12 |
| 0.2 | 2 | 0.00125 | 1e-11 | +1 | 0.07658660204644341 | 0 | None | 1 | - | - | (8.7470, 6.7010) | (16.8812, 13.5428) | 28.00 | 31677 | 229 | +9.58e-12 |
| 0.2 | 2 | 0.00125 | 1e-12 | -1 | 0.0765866020354434 | 0 | None | 1 | - | - | (8.7470, 6.7010) | (16.8812, 13.5428) | 28.00 | 31677 | 227 | +5.80e-13 |
| 0.2 | 2 | 0.00125 | 1e-12 | +1 | 0.07658660203744341 | 0 | None | 1 | - | - | (8.7470, 6.7010) | (16.8812, 13.5428) | 28.00 | 31677 | 227 | +5.80e-13 |
| 0.2 | 1 | 0.0025 | 1e-11 | -1 | 0.07681202534064943 | 0 | None | 1 | - | - | (8.7531, 6.7062) | (16.8904, 13.5517) | 28.00 | 15838 | 54 | +9.56e-12 |
| 0.2 | 1 | 0.0025 | 1e-11 | +1 | 0.07681202536064943 | 0 | None | 1 | - | - | (8.7531, 6.7062) | (16.8904, 13.5516) | 28.00 | 15838 | 55 | +9.56e-12 |
| 0.2 | 1 | 0.0025 | 1e-12 | -1 | 0.07681202534964943 | 0 | None | 1 | - | - | (8.7531, 6.7062) | (16.8904, 13.5516) | 28.00 | 15838 | 70 | +5.64e-13 |
| 0.2 | 1 | 0.0025 | 1e-12 | +1 | 0.07681202535164944 | 0 | None | 1 | - | - | (8.7531, 6.7062) | (16.8904, 13.5516) | 28.00 | 15838 | 64 | +5.64e-13 |
