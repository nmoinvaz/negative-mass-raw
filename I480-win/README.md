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
