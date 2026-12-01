# I366-win: complex polar modes of the compact phantom star at alpha_0 = 1.30, winding counts in #5's boxes (#366)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/366. Code: main 06a3f50 or later
(`phase2/nonradial/winding2.py --star=a1.30`; 06a3f50 adds the option, the weak-field path is unchanged), worktree
`C:\Users\nathan\Source\negative-mass-i366`. Star: #6's T10 star from `I6-mac/stars/snap` (read only), eps = −1, w = 0.43283, |M| = 6.5;
polar problem at rtol 1e-10, phi_cut 1e-9 as #6's scans. Kit by the coordinator; the coordinator does the analysis. Mac test before the kit:
box n1, l = 2: winding +0.0000, planted pair counted +2.0000, 108 evaluations, 4.7 min.

## What runs (box: Re s in [x0, x1], Im s in [y0, y1] (upper box) or |Im s| <= y1 (symmetric); planted zero s0)

| lane | steps |
|---|---|
| 0 | rep_l2 [0.1, 2.0] x |Im| <= 2.5 (s0 0.3 + 1.76i), the same with `--guard=all`, s1_l2 [0.03, 0.1] x 2.5, s2_l2 [0.01, 0.03] x 2.5, then the mutations reverse, wrongdouble, misplant, onesided on rep_l2 (cache reused) |
| 1 | rep_l3, rep_l3 `--guard=all`, s1_l3, n1_l3 [1e-4, 0.1] x 0.23, h1_l3 [0.1, 2] x [2.5, 6], s3_l3 [0.03, 0.1] x [2.5, 6] |
| 2 | n1_l2, n3_l2 [−1e-3, 1e-4] x [0.01, 0.23], h1_l2, h2_l2 [0.1, 2] x [6, 10], s3_l2, t1 at 1 − w: [0.02, 0.1] x [0.49, 0.65] at two outer radii (rsmult 40; 80 with zfac 2), t2 at 1 + w: [0.02, 0.1] x [1.35, 1.51] at both radii |

#5's boxes for the weak star, with the threshold boxes t1, t2 moved from 1 ∓ 0.7603 to 1 ∓ 0.43283. Estimate 3 to 6 h per lane; cap 8 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- C0: every box's winding is 0 within 0.05 (no complex growing mode there), or the zeros are reported.
- PL: every box's planted check passes (the counts with and without the factor differ by the planted number within 0.05; winding2 exits 0).
- GA: rep_l2 and rep_l3 with `--guard=all` give the same count and pass PL.
- R2: t1 and t2 give the same count at both outer radii.
- MUT: each of the four mutations makes PL fail (winding2 exits 1).
The runner reports numbers only.

## Run history

Launch 2026-11-30 14:16:56 (laptop local time), through WMI `conhost.exe --headless cmd.exe /c laneN.cmd` (one `.cmd` per lane, scratch copies outside this folder).
Code worktree `negative-mass-i366` detached at main 06a3f50. Python: the venv 3.14 at `negative-mass-venv314`. One thread per step, below-normal priority.

| item | pid |
|---|---|
| lane 0 powershell (`run_lane.ps1 -Lane 0`) | 6724 |
| lane 1 powershell (`run_lane.ps1 -Lane 1`) | 21224 |
| lane 2 powershell (`run_lane.ps1 -Lane 2`) | 3204 |
| keep-awake, lane 0 / 1 / 2 | 2172 / 14040 / 1476 |
| memsample.ps1 | 13988 |

First steps: rep_l2 (python 18400), rep_l3 (21356), n1_l2 (20716).

## Amendment A1 (2026-11-30, after attempt 1)

Attempt 1: n1_l2 finished its count (108 evaluations, cached) and then exited 1 at its RESULT print. Windows' redirected stdout is cp1252
and the line holds non-ASCII characters (UnicodeEncodeError). `run_lane.ps1` now sets `PYTHONIOENCODING=utf-8`. Nothing else changes;
the cached evaluations are reused.

## Run history, attempts (runner)

### Attempt 1 (launch 14:16:56)

| step | start | end | rc | note |
|---|---|---|---|---|
| n1_l2 (lane 2) | 14:16:56 | 14:25:49 | 1 | count finished (108 evaluations, 532 s) and cached; `UnicodeEncodeError` at the RESULT print, no RESULT or PLANTED line; log `logs\n1_l2.log`, `.err` |
| rep_l2 (lane 0) | 14:16:56 | 14:27:36 | -1 | stopped by the runner by PID (python 736 and its launcher 18400), at the coordinator's word; log `logs\rep_l2.log`; cache kept |
| rep_l3 (lane 1) | 14:16:56 | 14:27:36 | -1 | stopped by the runner by PID (python 3008 and its launcher 21356), same reason; log `logs\rep_l3.log`; cache kept |

Attempt 1's `queue_lane*.log`, `lane*_done` (`stopped`, `stopped`, `failed at n1_l2 rc 1`) and `memlog.csv` are in `logs\attempt1\`. `queue.log` (keep-awake) is continuous over both attempts.

### Attempt 2 (launch 2026-11-30 14:28:22, kit at dd3ab8cf)

Same launch as attempt 1 (WMI `conhost.exe --headless cmd.exe /c laneN.cmd`); new step logs are numbered `<step>.2.log`. The cached evaluations of attempt 1 are replayed.

| item | pid |
|---|---|
| lane 0 / 1 / 2 powershell | 13772 / 22952 / 18900 |
| keep-awake, lane 0 / 1 / 2 | 17164 / 24856 / 20208 |
| memsample.ps1 | 6988 |
| first steps rep_l2 / rep_l3 / n1_l2 (launcher pids) | 25416 / 17684 / 20140 |

## Amendment A2 (2026-11-30, by the coordinator, after n1_l2; post hoc)

n1_l2 (attempt 2) counted 0 with the planted pair found, but its planted check failed on resolution: a 1.24 rad step on the left edge
Re s = 1e-4 at Im s = 0.01907. The coordinator located the cause on the Mac (`phase2/nonradial/compact_polar_zero366.py`, main c2c56d5): D has
a zero at s = 9.92681e-5 + 0.0190681 i, 7e-7 left of that edge, stable under #6's variants and a farther Zerilli start, and winding2 counts
one zero in Re s in [5e-5, 1.5e-4], Im s in [0.018, 0.020]. Lane 2 is replaced by lane 4: n1b_l2 with its left edge at 2e-4 (expected 0),
n3b_l2 across the axis with its right edge at 2e-4 (expected 1, the zero), the box around the zero (expected 1), then lane 2's remaining boxes
unchanged. These three boxes are chosen after the zero was seen, so they are not blind; they test the count on the laptop's own run.

### Lane 2 end and lane 4 (amendment A2)

Lane 2 ended at its first step, n1_l2 (attempt 2): `failed at n1_l2 rc 1`; the cause is in A2. Its `lane2_done` is moved to `logs\attempt2\` (so `memsample.ps1`, which stops on `lane0_done`, `lane1_done` and `lane2_done`, keeps sampling lane 4; the runner stops it by PID at the end). `queue_lane2.log` stays in place.

Lane 4 launched 2026-11-30 14:50:01 (same WMI pattern, `lane4.cmd`), lanes 0 and 1 untouched and still on their first steps. The wait is on `lane0_done`, `lane1_done` and `lane4_done`.

| item | pid |
|---|---|
| lane 4 powershell (`run_lane.ps1 -Lane 4`) | 13976 |
| keep-awake, lane 4 | 18288 |
| first step n1b_l2 (launcher pid) | 15884 |

### Disagreement with A2: n3b_l2 (runner, 2026-11-30)

n3b_l2 (Re s in [-0.001, 0.0002], Im s in [0.01, 0.23]) counted +2.0000 with the planted check PASS (difference +1.0000); A2 expects 1 (the zero near 9.92681e-5 + 0.0190681 i). The coordinator wrote after seeing the log that the count of 2 is right and A2's expected 1 was its error: a second zero at s2 = 6.8925e-7 + 0.2154688 i also lies right of the axis, and splitting n3b's box at Re s = 0 on the Mac (main 4933c32) gives 2 on the right and 0 on the left. Nothing was changed on the laptop; the count stands as logged in `logs\n3b_l2.log`.

## Amendment A3 (2026-12-01, by the coordinator, when lanes 0 and 1 reached their 8 h caps)

rep_l2 and rep_l3 (Re s in [0.1, 2], |Im s| <= 2.5) finished no edge in 8 h; h1_l2 (Im s in [2.5, 6]) is on the same course. At large |s| each
evaluation of D is slow on this star (R_s about 430), so the large boxes rep, h1 and h2 are not covered by this task, and that is reported.
Two new lanes run the remaining declared boxes, all with Re s <= 0.1: lane 5 runs s1_l2, s2_l2, t1 and t2 at both radii, then the four
mutations on n1b_l2's box (its cache is stored); lane 6 runs s1_l3, n1_l3, s3_l3 and s3_l2. The criteria are unchanged, except that MUT now
reads n1b_l2's box and GA (the `--guard=all` reruns of the rep boxes) is not run.

### Lanes 0 and 1 end, lanes 5 and 6 (amendment A3)

rep_l2 (lane 0) and rep_l3 (lane 1) ran from 14:28:23 to 22:28:23 and were stopped by the kit at its 8 h cap (`stopped at 8 h`, rc -1; `lane0_done`, `lane1_done`: `stopped`). rep_l2's log holds two finished edges (the first, (2+0j)->(2+2.5j), cumulative phase -230.5835 after 641 evals and 19615 s; the second, (2+2.5j)->(0.1+2.5j), -257.8229 after 740 evals and 22816 s; rep_l3: -232.8954 after 641 evals and 19113 s, then -261.1590 after 745 evals and 22413 s); no RESULT line in either. The large boxes rep, h1 and h2 are not covered (A3).

Lanes 5 and 6 launched 2026-11-30 22:28:51 (WMI pattern as before, `lane5.cmd`, `lane6.cmd`), kit at ca91e1f5. Lane 4 keeps running on h1_l2 (since 15:23:11).

| item | pid |
|---|---|
| lane 5 / 6 powershell | 21956 / 19484 |
| keep-awake, lane 5 / 6 | 21484 / 7584 |
| first steps s1_l2 / s1_l3 (launcher pids) | 24216 / 20752 |

## Final run history (runner, 2026-12-01)

Every lane has ended. Lanes 0, 1, 4, 5 and 6 stopped at the kit's 8 h cap on their current step (`stopped at 8 h`, rc -1, `lane*_done` = `stopped`), so no later step of those lanes ran. Lane 2 ended at its first step (`failed at n1_l2 rc 1`; its `lane2_done` is in `logs\attempt2\`). Nothing was relaunched. Kit and code untouched throughout (kit at ca91e1f5 at the last launch; code worktree `negative-mass-i366` at main 06a3f50).

### Steps that ran

Times are laptop local time. Wall = end - start. Peak GiB = the largest per-process peak working set in the step's process tree over `memlog.csv` (attempt 1: `logs\attempt1\memlog.csv`); `peaks366.py` in this folder produces the column.

| step | lane | start | end | rc | wall | peak GiB | how it ended |
|---|---|---|---|---|---|---|---|
| n1_l2 (attempt 1) | 2 | 2026-11-30 14:16:56 | 2026-11-30 14:25:49 | 1 | 0:08:53 | 0.09 | UnicodeEncodeError at the RESULT print (A1) |
| rep_l2 (attempt 1) | 0 | 2026-11-30 14:16:56 | 2026-11-30 14:27:36 | -1 | 0:10:40 | 0.09 | stopped by PID, at the coordinator's word |
| rep_l3 (attempt 1) | 1 | 2026-11-30 14:16:56 | 2026-11-30 14:27:36 | -1 | 0:10:40 | 0.09 | stopped by PID, at the coordinator's word |
| n1_l2 (attempt 2) | 2 | 2026-11-30 14:28:23 | 2026-11-30 14:29:48 | 1 | 0:01:25 | 0.09 | planted check FAIL (winding2 exit 1); cached evaluations replayed |
| rep_l2 (attempt 2) | 0 | 2026-11-30 14:28:23 | 2026-11-30 22:28:23 | -1 | 8:00:00 | 0.09 | stopped at 8 h |
| rep_l3 (attempt 2) | 1 | 2026-11-30 14:28:23 | 2026-11-30 22:28:23 | -1 | 8:00:00 | 0.09 | stopped at 8 h |
| n1b_l2 | 4 | 2026-11-30 14:50:02 | 2026-11-30 15:00:05 | 0 | 0:10:03 | 0.09 | finished |
| n3b_l2 | 4 | 2026-11-30 15:00:05 | 2026-11-30 15:14:19 | 0 | 0:14:14 | 0.09 | finished |
| zoom_l2 | 4 | 2026-11-30 15:14:19 | 2026-11-30 15:23:11 | 0 | 0:08:52 | 0.09 | finished |
| h1_l2 | 4 | 2026-11-30 15:23:11 | 2026-11-30 23:23:11 | -1 | 8:00:00 | 0.09 | stopped at 8 h |
| s1_l2 | 5 | 2026-11-30 22:28:52 | 2026-12-01 06:28:52 | -1 | 8:00:00 | 0.09 | stopped at 8 h |
| s1_l3 | 6 | 2026-11-30 22:28:52 | 2026-12-01 06:28:52 | -1 | 8:00:00 | 0.09 | stopped at 8 h |

rc -1 is the runner's code for a stopped step (killed at the cap or by PID), not a process exit code. `n1_l2` (attempt 2) exit code 1 is winding2's own exit on a failed planted check; attempt 1's exit 1 is the traceback in `logs\n1_l2.log.err`.

Memory: the largest per-process peak of any step is 0.09 GiB; the machine's free memory never fell below 18.86 GiB (2026-12-01 04:50:30) while a lane ran. `memlog.csv` has a gap 2026-12-01 09:08:05 to 12:08:08 (after the last keep-awake ended at 06:29:06; cause not checked) and one sample at 12:08:08 with `free_GiB` 0 and no processes, right after; both are after every lane had ended. No gap over 30 s during any lane. `memsample.ps1` (pid 6988) was stopped by PID 2026-12-01 12:15.

### RESULT and PLANTED lines (copied from `logs\`)

`n1_l2 (attempt 2)`, `logs\n1_l2.2.log`:

```
RESULT a1.30_eps-1_w0.43282712109766114_l2_0.0001_0.1_0.23: zeros in Re s∈[0.0001,0.1], |Im s|≤0.23: winding = -0.0000  (max phase step 1.24 rad, min|D| 4.75e-05)
PLANTED a1.30_eps-1_w0.43282712109766114_l2_0.0001_0.1_0.23: s0 = (0.0005+0.12j), expected 2 planted zeros inside; count with the factor +2.0000, without -0.0000, difference +2.0000  (max phase step 1.24 rad)  FAIL
```

`n1b_l2`, `logs\n1b_l2.log`:

```
RESULT a1.30_eps-1_w0.43282712109766114_l2_0.0002_0.1_0.23: zeros in Re s∈[0.0002,0.1], |Im s|≤0.23: winding = +0.0000  (max phase step 0.40 rad, min|D| 3.09e-03)
PLANTED a1.30_eps-1_w0.43282712109766114_l2_0.0002_0.1_0.23: s0 = (0.0005+0.12j), expected 2 planted zeros inside; count with the factor +2.0000, without +0.0000, difference +2.0000  (max phase step 0.40 rad)  PASS
```

`n3b_l2`, `logs\n3b_l2.log`:

```
RESULT a1.30_eps-1_w0.43282712109766114_l2_-0.001_0.0002_0.23_y00.01: zeros in Re s∈[-0.001,0.0002], Im s∈[0.01,0.23]: winding = +2.0000  (max phase step 0.40 rad, min|D| 2.95e-03)
PLANTED a1.30_eps-1_w0.43282712109766114_l2_-0.001_0.0002_0.23_y00.01: s0 = (-0.0005+0.12j), expected 1 planted zeros inside; count with the factor +3.0000, without +2.0000, difference +1.0000  (max phase step 0.40 rad)  PASS
```

`zoom_l2`, `logs\zoom_l2.log`:

```
RESULT a1.30_eps-1_w0.43282712109766114_l2_5e-05_0.00015_0.02_y00.018: zeros in Re s∈[5e-05,0.00015], Im s∈[0.018,0.02]: winding = +1.0000  (max phase step 0.37 rad, min|D| 3.16e-03)
PLANTED a1.30_eps-1_w0.43282712109766114_l2_5e-05_0.00015_0.02_y00.018: s0 = (0.00012+0.0195j), expected 1 planted zeros inside; count with the factor +2.0000, without +1.0000, difference +1.0000  (max phase step 0.40 rad)  PASS
```

No RESULT or PLANTED line: n1_l2 (attempt 1) (`logs\n1_l2.log`); rep_l2 (attempt 1) (`logs\rep_l2.log`); rep_l3 (attempt 1) (`logs\rep_l3.log`); rep_l2 (attempt 2) (`logs\rep_l2.2.log`); rep_l3 (attempt 2) (`logs\rep_l3.2.log`); h1_l2 (`logs\h1_l2.log`); s1_l2 (`logs\s1_l2.log`); s1_l3 (`logs\s1_l3.log`).

Contents of the capped steps' logs, copied (`h1_l2`, `s1_l2` and `s1_l3` logged only their header; no edge finished):

```
[rep_l2.2.log]
a1.30_eps-1_w0.43282712109766114_l2_0.1_2.0_2.5: r_m=51.69, R_s fixed = 427.7 (min Re k on contour 0.106)
   edge (2+0j)->(2+2.5j): cumulative phase -230.5835  (641 evals, 19615s)
   edge (2+2.5j)->(0.1+2.5j): cumulative phase -257.8229  (740 evals, 22816s)
[rep_l3.2.log]
a1.30_eps-1_w0.43282712109766114_l3_0.1_2.0_2.5: r_m=51.69, R_s fixed = 427.7 (min Re k on contour 0.106)
   edge (2+0j)->(2+2.5j): cumulative phase -232.8954  (641 evals, 19113s)
   edge (2+2.5j)->(0.1+2.5j): cumulative phase -261.1590  (745 evals, 22413s)
[h1_l2.log]
a1.30_eps-1_w0.43282712109766114_l2_0.1_2.0_6.0_y02.5: r_m=51.69, R_s fixed = 446.8 (min Re k on contour 0.101)
[s1_l2.log]
a1.30_eps-1_w0.43282712109766114_l2_0.03_0.1_2.5: r_m=51.69, R_s fixed = 1305.1 (min Re k on contour 0.032)
[s1_l3.log]
a1.30_eps-1_w0.43282712109766114_l3_0.03_0.1_2.5: r_m=51.69, R_s fixed = 1305.1 (min Re k on contour 0.032)
```

### Boxes not covered

Boxes the kit declared, with no finished count on this laptop. Cause for every one is the same: a step ran to the 8 h cap, or its lane stopped before reaching it. R_s is the fixed outer radius the step logged (`R_s fixed`).

| box (l; Re s; Im s) | step | status | R_s |
|---|---|---|---|
| 2; [0.1, 2]; \|Im\| <= 2.5 | rep_l2 | capped at 8 h with two of four edges done, no RESULT | 427.7 |
| 3; [0.1, 2]; \|Im\| <= 2.5 | rep_l3 | capped at 8 h with two of four edges done, no RESULT | 427.7 |
| 2; [0.1, 2]; [2.5, 6] | h1_l2 | capped at 8 h, no edge done | 446.8 |
| 2; [0.03, 0.1]; \|Im\| <= 2.5 | s1_l2 | capped at 8 h, no edge done | 1305.1 |
| 3; [0.03, 0.1]; \|Im\| <= 2.5 | s1_l3 | capped at 8 h, no edge done | 1305.1 |
| 2; [0.1, 2]; \|Im\| <= 2.5, `--guard=all` | rep_l2_guardall | not run (lane 0 stopped at rep_l2) | |
| 3; [0.1, 2]; \|Im\| <= 2.5, `--guard=all` | rep_l3_guardall | not run (lane 1 stopped at rep_l3) | |
| 2; [0.01, 0.03]; \|Im\| <= 2.5 | s2_l2 | not run (lanes 0 and 5 stopped at s1_l2) | |
| 3; [1e-4, 0.1]; \|Im\| <= 0.23 | n1_l3 | not run (lanes 1 and 6 stopped before it) | |
| 3; [0.1, 2]; [2.5, 6] | h1_l3 | not run (lane 1 stopped at rep_l3) | |
| 3; [0.03, 0.1]; [2.5, 6] | s3_l3 | not run (lanes 1 and 6 stopped before it) | |
| 2; [0.03, 0.1]; [2.5, 6] | s3_l2 | not run (lanes 4 and 6 stopped before it) | |
| 2; [0.1, 2]; [6, 10] | h2_l2 | not run (lane 4 stopped at h1_l2) | |
| 2; [0.02, 0.1]; [0.49, 0.65] at rsmult 40 and 80 (zfac 2) | t1_r40, t1_r80 | not run (lanes 4 and 5 stopped before them) | |
| 2; [0.02, 0.1]; [1.35, 1.51] at rsmult 40 and 80 (zfac 2) | t2_r40, t2_r80 | not run (lanes 4 and 5 stopped before them) | |
| 2; [-1e-3, 1e-4]; [0.01, 0.23] | n3_l2 | not run (lane 2 replaced by lane 4; A2's n3b_l2 ran instead) | |

Criteria: C0 and PL have a finished count only in the four l = 2 boxes above (n1_l2 attempt 2 failed PL on resolution, see A2). GA (`--guard=all`), R2 (t1, t2 at two radii) and MUT (the four mutations, on rep_l2's box in lane 0 and on n1b_l2's box in lane 5) did not run. No l = 3 box finished.

### Cache

`cache\` holds 9 files, 5.8 KB to 51.4 KB (229 KB in all); none is near 50 MB, so all are committed with this folder.

