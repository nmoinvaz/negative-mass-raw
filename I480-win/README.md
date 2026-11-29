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

(the runner fills this in: launch times and pids per phase, each step's start, end, rc, wall and peak memory, anything unexpected)
