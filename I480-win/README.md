# I480-win: G's tuned pair restarted at a third corner, t₂ = 26, as a blind test of #447's refit (#480)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/480. Code: main e938771 or later
(#388's `settled_mass_restart2.py` and #400's `settled_mass_restart_chain2.py`, unchanged except the Windows stub), worktree
`C:\Users\nathan\Source\negative-mass-i480`. Inputs read-only: `I284-mac\runs` (the first restart, corner 1 at t = 18). Kit by the
coordinator (`run_lane.ps1 -Phase P -Lane L`, `keepawake.ps1`, `memsample.ps1 -Phase P`).

## What runs (lane 0: h = 0.01, lane 1: h = 0.005; grid arm only)

| phase | steps | started by |
|---|---|---|
| restart | `base2 --t2=26` (the first restart's pair evolved to corner 2′ at t = 26), `repro2`, `tune2`, `read2`; outputs `runs\h<h>\grid\` in #388's layout | the runner, after setup |
| depart | `depart --t=k --i388=I480-win` for k = 32, 36, 40, 44, 48, 52, 56: each member's δ″ and departure state (`runs\h<h>\t<k>\dep.json`) | the runner, after restart ends `done` at both h |
| chain | `chain --t=k --pred=blind\prediction.json --pred_commit=<SHA>` for the same k | the runner, only after the coordinator has committed and pushed `blind\prediction.json` and sent its SHA |

On the Mac #388's restart took 1 to 4 min per step and #400's members 2 to 3 min each. Cap: 2 h per step.

## The frozen relation (declared now, before any run)

M_pred = r_th (M₀(h) + a γ₁ + b γ₁² + c ṙ_th) with #447's 40-member fit, M₀ fixed (`notes/wormhole_evolution/settled_mass_refit40_output.txt`):
a = 0.23102, b = 0.24661, c = 0.82258; M₀(0.01) = 0.22309531741228514, M₀(0.005) = 0.22308617826837185 (#401's B = 0 plateaus).
(r_th, γ₁, ṙ_th) are each member's departure state from `dep.json` (#387's reader). Also reported, not gating: #400's frozen relation
(0.2300, 0.272, 0.78), and #400's relation evaluated at the same members.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0; a member gates iff its departure is read within 0.05 of the target at both h (from `dep.json`, before the
  prediction); `read2`'s tuned pair has fates (−1, +1).
- BLIND: `blind\prediction.json` is written by the coordinator from the `dep.json` files alone and pushed before any chain runs; the chain's
  gate (`verify_pred`) refuses to run otherwise.
- PRED: the frozen relation predicts every gating member's settled mass within 2e-5 (#447's bar), at h = 0.005; the misses are reported with
  their trend in t_dep otherwise, and at h = 0.01 beside it.
- CORNER (reported): at t_dep = 36 … 52 the settled mass against #387's (corner 1) and #400's (corner 2) at the same t_dep, same h.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

Runner negative-mass-win-i480-me on surface-laptop-4 (Windows, 8 logical CPUs, 32 GB, shared with other projects). Code: worktree
`negative-mass-i480`, detached at main e938771. Python: the 3.14 venv. One process per lane, below-normal priority, one thread. Each phase is
launched through WMI (`Invoke-CimMethod Win32_Process Create`, `conhost.exe --headless powershell -NoProfile -ExecutionPolicy Bypass -File ...`,
no quoted argument, so no `.cmd`), with one `keepawake.ps1` per lane on that lane's powershell pid and one `memsample.ps1`. A step's peak is the
largest 10 s sample of its process's peak working set; a step under about 20 s has one or no sample, so its peak is a lower bound.

### Phase restart: 2026-11-29 09:17:57 to 09:26:42 (8 min 45 s), every step rc 0

Lane 0 (h = 0.01) powershell pid 25296, lane 1 (h = 0.005) pid 24140; keep-awake pids 8300 and 18744; memsample pid 15648. Free memory 16.18
to 16.75 GiB over 52 samples; our python processes summed at most 0.30 GiB. Every `.err` file is empty.

| h | step | start | end | rc | wall | peak GiB |
|---|---|---|---|---|---|---|
| 0.01 | base2 | 09:17:57 | 09:18:05 | 0 | 0:00:08 | 0.04 |
| 0.01 | repro2 | 09:18:05 | 09:18:22 | 0 | 0:00:17 | 0.15 |
| 0.01 | tune2 | 09:18:22 | 09:20:26 | 0 | 0:02:04 | 0.13 |
| 0.01 | read2 | 09:20:26 | 09:20:54 | 0 | 0:00:28 | 0.16 |
| 0.005 | base2 | 09:17:57 | 09:18:14 | 0 | 0:00:17 | 0.16 |
| 0.005 | repro2 | 09:18:14 | 09:19:09 | 0 | 0:00:55 | 0.14 |
| 0.005 | tune2 | 09:19:09 | 09:25:51 | 0 | 0:06:42 | 0.14 |
| 0.005 | read2 | 09:25:51 | 09:26:42 | 0 | 0:00:51 | 0.18 |

`read2`'s tuned pair: the two ends of `tune2`'s final bracket (`runs\h<h>\grid\tune\points.jsonl`, 42 fate runs at each h) have fates (−1, +1)
at both h.

| h | end | A | fate | T |
|---|---|---|---|---|
| 0.01 | lo | 3.762825937023388e-24 | −1 | 58.117 |
| 0.01 | hi | 3.7628259370316595e-24 | +1 | 61.674 |
| 0.005 | lo | −9.494042727697325e-25 | −1 | 52.786 |
| 0.005 | hi | −9.494042727614607e-25 | +1 | 59.266 |

### Phase depart, attempt 1: launched 2026-11-29 09:27:47, failed at its first step on both lanes

Lane 0 powershell pid 19224, lane 1 pid 22716; keep-awake pids 11956 and 4300; memsample pid 22480. `depart_t32` ended rc 1 after 2 s (lane 0) and
1 s (lane 1), both at 09:27:49. Each lane wrote `failed at depart_t32 rc 1` to its `depart_lane<L>_done` and ran no further step. Both logs end in

    FileNotFoundError: ...\I284-mac\runs\runs\h0.01\c0\read_grid\locus.npz      (h0.005 likewise)

Cause: `run_lane.ps1` passes `--i284=<raw>\I284-mac\runs` to every step. `settled_mass_restart2.py` joins `h<h>\c0` onto it (the restart phase worked).
`settled_mass_restart_chain2.py` `depart_cmd` (line 172) joins `runs\h<h>\c0\read_<arm>\locus.npz` onto it, so it needs `<raw>\I284-mac`. `chain`
does not read `--i284` (only `depart` and `repc2` do). The kit and the code are unchanged. The attempt left only its two logs
(`logs\depart_h<h>\depart_t32.log` and `.err`) and an empty `runs\h<h>\t32`. A rerun numbers its logs (`depart_t32.2.log`), never overwrites.
Nothing of mine runs; waiting for the coordinator.

### Phase depart, attempt 2: 2026-11-29 09:32:23 to 09:44:00 (11 min 37 s), every step rc 0

Rerun after the kit's fix (raw e1c46bb3: depart gets `--i284=<raw>\I284-mac`; restart's outputs kept, not rerun). Attempt 1's two `depart_lane<L>_done`
files were moved aside as `depart_lane<L>_done.failed1`; its logs stay and the rerun's are numbered (`depart_t32.2.log`). Lane 0 powershell pid 23396,
lane 1 pid 16592; keep-awake pids 20524 and 5928; memsample pid 26600. Free memory 16.43 to 20.97 GiB over 70 samples (both attempts); our python
processes summed at most 0.31 GiB. In the table the first `depart_t32` row of each h (rc 1, 09:27) is attempt 1.

| h | step | start | end | rc | wall | peak GiB |
|---|---|---|---|---|---|---|
| 0.01 | depart_t32 | 09:27:47 | 09:27:49 | 1 | 0:00:02 | 0.05 |
| 0.01 | depart_t32 | 09:32:24 | 09:32:36 | 0 | 0:00:12 | 0.14 |
| 0.01 | depart_t36 | 09:32:36 | 09:32:50 | 0 | 0:00:14 | 0.14 |
| 0.01 | depart_t40 | 09:32:50 | 09:33:08 | 0 | 0:00:18 | 0.15 |
| 0.01 | depart_t44 | 09:33:08 | 09:33:31 | 0 | 0:00:23 | 0.15 |
| 0.01 | depart_t48 | 09:33:31 | 09:33:59 | 0 | 0:00:28 | 0.15 |
| 0.01 | depart_t52 | 09:33:59 | 09:35:31 | 0 | 0:01:32 | 0.15 |
| 0.01 | depart_t56 | 09:35:31 | 09:36:51 | 0 | 0:01:20 | 0.15 |
| 0.005 | depart_t32 | 09:27:48 | 09:27:49 | 1 | 0:00:01 | 0.04 |
| 0.005 | depart_t32 | 09:32:24 | 09:32:45 | 0 | 0:00:21 | 0.15 |
| 0.005 | depart_t36 | 09:32:45 | 09:33:16 | 0 | 0:00:31 | 0.15 |
| 0.005 | depart_t40 | 09:33:16 | 09:33:58 | 0 | 0:00:42 | 0.15 |
| 0.005 | depart_t44 | 09:33:58 | 09:34:57 | 0 | 0:00:59 | 0.16 |
| 0.005 | depart_t48 | 09:34:57 | 09:37:18 | 0 | 0:02:21 | 0.16 |
| 0.005 | depart_t52 | 09:37:18 | 09:40:44 | 0 | 0:03:26 | 0.16 |
| 0.005 | depart_t56 | 09:40:44 | 09:44:00 | 0 | 0:03:16 | 0.17 |

Departure state read at each target (`runs\h<h>\t<k>\dep.json`; no plateau exists yet). t_dep − target, r_th, γ₁, ṙ_th and δ″ as written by `depart`.

| target | h | t_dep read | t_dep − target | r_th | γ₁ | ṙ_th | δ″ |
|---|---|---|---|---|---|---|---|
| 32 | 0.01 | 31.9991 | -0.0009 | 1.0224589 | 0.046991 | 1.476398e-03 | 2.5362e-18 |
| 32 | 0.005 | 31.9995 | -0.0005 | 1.0224648 | 0.046993 | 1.476652e-03 | 3.6148e-19 |
| 36 | 0.01 | 35.9987 | -0.0013 | 1.0283298 | 0.046708 | 1.517738e-03 | 2.8016e-20 |
| 36 | 0.005 | 35.9993 | -0.0007 | 1.0283371 | 0.046709 | 1.517986e-03 | 3.9925e-21 |
| 40 | 0.01 | 39.9983 | -0.0017 | 1.0343241 | 0.046428 | 1.540452e-03 | 3.1742e-22 |
| 40 | 0.005 | 39.9991 | -0.0009 | 1.0343326 | 0.046429 | 1.540676e-03 | 4.5231e-23 |
| 44 | 0.01 | 43.9980 | -0.0020 | 1.0403834 | 0.046150 | 1.551590e-03 | 3.6901e-24 |
| 44 | 0.005 | 43.9998 | -0.0002 | 1.0403949 | 0.046151 | 1.552556e-03 | 5.2523e-25 |
| 48 | 0.01 | 47.9941 | -0.0059 | 1.0464708 | 0.045878 | 1.561998e-03 | 4.4041e-26 |
| 48 | 0.005 | 48.0133 | +0.0133 | 1.0464570 | 0.045879 | 1.501767e-03 | 6.1709e-27 |
| 52 | 0.01 | 51.3560 | -0.6440 | 1.0531205 | 0.045597 | 3.290523e-03 | 2.7267e-27 |
| 52 | 0.005 | 52.1681 | +0.1681 | 1.0559600 | 0.045489 | 5.062923e-03 | 2.4861e-29 |
| 56 | 0.01 | 52.8060 | -3.1940 | nan | nan | 2.724719e-03 | 4.3770e-36 |
| 56 | 0.005 | nan | +nan | nan | nan | nan | 1.0518e-38 |

Largest |t_dep − target| over the seven targets: 3.194 at h = 0.01 and 0.1681 at h = 0.005 (t = 56 is NaN there, so not counted; RUNS bar 0.05); over
t = 32 to 48 only: 0.0059 and 0.0133.
Targets 32, 36, 40, 44 and 48 are read within 0.05 at both h; 52 and 56 are not. What the logs show for the last three targets:

- t = 48: ṙ_th is 1.5620e-3 at h = 0.01 and 1.5018e-3 at h = 0.005 (t = 44: 1.5516e-3 and 1.5526e-3). h = 0.005 took 4 iterations (140 s), h = 0.01 took 2.
- t = 52: six δ″ iterations at both h without settling on the target; t_dep read 51.356 (h = 0.01) and 52.168 (h = 0.005), ṙ_th 3.29e-3 and 5.06e-3;
  intermediate iterations print `r_th = nan, gamma_1 = nan` (h = 0.01: iterations 3 and 4; h = 0.005: iterations 1 and 2).
- t = 56: no read. h = 0.01 has t_dep 52.806 with r_th and γ₁ NaN; h = 0.005 has t_dep, r_th, γ₁ and ṙ_th NaN (`dep.json` holds `NaN`); δ″ falls to
  4.4e-36 and 1.1e-38. Both steps still exit rc 0.

### Phase chain: three launches, the third ran: 2026-11-29 09:52:51 to 09:54:51 (2 min 0 s), 10 of 10 steps rc 0

The prediction commit is 33e4f0f8c7efaf1a359c4b03b281409e70f3b536 (`blind\prediction.json`, on `origin/main`); the kit chains only the five gating
targets 32, 36, 40, 44, 48. Every launch used `-PredCommit 33e4f0f8c7efaf1a359c4b03b281409e70f3b536`.

- Launch 1, 09:47:37 (lane 0 powershell pid 20692, lane 1 pid 3236; keep-awake 26552, 4316; memsample 20776): `chain_t32` rc 3 after 1 s on both lanes,
  `GATE: I480-win\blind\prediction.json is not the content of the pushed commit 33e4f0f8...: no chain is run`. No chain step ran. I found the checked-out
  `prediction.json` had CRLF endings (5505 bytes, 196 CR; the raw clone has `core.autocrlf=true`) against the committed LF blob (5309 bytes) and took that
  for the cause. I restored the file with `git -c core.autocrlf=false checkout-index -f -- I480-win/blind/prediction.json`, as the coordinator directed
  (the first run changed nothing, because git skips an entry whose stat matches the index; after a `touch` of the file's mtime the same command rewrote it):
  5309 bytes, 0 CR, sha256 be6812e2fc05008e9f79842e50057d0a36dd74ae2b633e28433d301261cf6c57, equal to `git cat-file -p 33e4f0f8:I480-win/blind/prediction.json`.
  The file is not committed from this clone.
- Launch 2, 09:50:10 (lane 0 pid 22508, lane 1 pid 11120; keep-awake 21004, 10568; memsample 22340): the same GATE refusal, rc 3 after 1 s, with the file
  now byte-equal to the blob. The CRLF mismatch was real but not the cause. I replayed `verify_pred`'s three git calls in a scratch script (lengths only):
  `settled_mass_restart_chain2.py` lines 235-236 built `rel = os.path.relpath(...)`, which is `I480-win\blind\prediction.json` on Windows, and ran
  `git show <commit>:<rel>`. Git answered `fatal: path 'I480-win\blind\prediction.json' exists on disk, but not in '33e4f0f8...'` (rc 128), so the blob was
  empty and `gate_ok` returned False; the same call with forward slashes returns the 5309-byte blob, equal to the file, and the commit is on `origin/main`.
  The gate stayed shut; the code was not edited by the runner.
- The coordinator fixed `verify_pred` (it passes git a `/` path; origin/main f71ecd37b0208d08eba87c2d56e7f79327528a01). I moved worktree `negative-mass-i480`
  to it (detached; the diff to e938771 is that one line and a new `settled_mass_corner3.py`, unused here) and moved `chain_lane<L>_done` aside after each
  refusal (`.failed1`, `.failed2`).
- Launch 3, 09:52:51 (lane 0 pid 18372, lane 1 pid 9616; keep-awake 13232, 16496; memsample 26292): gate open, all five chains on both lanes rc 0, every
  `.err` empty. Free memory 16.36 to 21.70 GiB over 14 samples (all three launches); our python processes summed at most 0.67 GiB. The steps are short, so
  a peak is the largest of at most a few 10 s samples (a lower bound; chain_t44 at h = 0.01 fell between two samples). The two rc 3 rows of
  each h are launches 1 and 2.

| h | step | start | end | rc | wall | peak GiB |
|---|---|---|---|---|---|---|
| 0.01 | chain_t32 | 09:47:38 | 09:47:39 | 3 | 0:00:01 | 0.05 |
| 0.01 | chain_t32 | 09:50:10 | 09:50:11 | 3 | 0:00:01 | 0.05 |
| 0.01 | chain_t32 | 09:52:51 | 09:52:59 | 0 | 0:00:08 | 0.05 |
| 0.01 | chain_t36 | 09:52:59 | 09:53:05 | 0 | 0:00:06 | 0.13 |
| 0.01 | chain_t40 | 09:53:05 | 09:53:13 | 0 | 0:00:08 | 0.27 |
| 0.01 | chain_t44 | 09:53:13 | 09:53:22 | 0 | 0:00:09 | n/a (under one sample) |
| 0.01 | chain_t48 | 09:53:22 | 09:53:33 | 0 | 0:00:11 | 0.35 |
| 0.005 | chain_t32 | 09:47:38 | 09:47:39 | 3 | 0:00:01 | 0.04 |
| 0.005 | chain_t32 | 09:50:11 | 09:50:12 | 3 | 0:00:01 | 0.05 |
| 0.005 | chain_t32 | 09:52:51 | 09:53:08 | 0 | 0:00:17 | 0.28 |
| 0.005 | chain_t36 | 09:53:08 | 09:53:29 | 0 | 0:00:21 | 0.40 |
| 0.005 | chain_t40 | 09:53:29 | 09:53:51 | 0 | 0:00:22 | 0.14 |
| 0.005 | chain_t44 | 09:53:51 | 09:54:21 | 0 | 0:00:30 | 0.52 |
| 0.005 | chain_t48 | 09:54:21 | 09:54:51 | 0 | 0:00:30 | 0.67 |

The chain logs' plateau lines, copied (the final JSON line of each step's last log, verbatim in `plateau_lines.txt`; `status` and `plat1` as printed; no
comparison with the prediction is made here):

| target | h | status | t_dep | r_th | plat1 |
|---|---|---|---|---|---|
| 32 | 0.01 | limit | 31.9991 | 1.0224589 | 0.240992229387077 |
| 32 | 0.005 | limit | 31.9995 | 1.0224648 | 0.24098155961081594 |
| 36 | 0.01 | limit | 35.9987 | 1.0283298 | 0.24234015238576653 |
| 36 | 0.005 | limit | 35.9993 | 1.0283371 | 0.24233437077470454 |
| 40 | 0.01 | limit | 39.9983 | 1.0343241 | 0.24370936127973766 |
| 40 | 0.005 | limit | 39.9991 | 1.0343326 | 0.24369915422447483 |
| 44 | 0.01 | limit | 43.9980 | 1.0403834 | 0.245079461119761 |
| 44 | 0.005 | limit | 43.9998 | 1.0403949 | 0.2450678929288147 |
| 48 | 0.01 | limit | 47.9941 | 1.0464708 | 0.24644663823538515 |
| 48 | 0.005 | limit | 48.0133 | 1.0464570 | 0.24642860834572533 |

Files written by the runner beyond the kit's outputs: `plateau_lines.txt`, `memlog_<phase>.csv`, `queue_<phase>_lane<L>.log`, `queue.log`, and the `.failed1` and
`.failed2` copies of the refused launches' lane files.
