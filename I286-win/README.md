# I286-win: the end of family G's stall in B at four h (D = 4), #266's stall scan on the laptop

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), worktree
`C:\Users\nathan\Source\negative-mass-i286` on `wip/i286-stall-end` (4a31934; scripts by the coordinator). Issue:
https://github.com/nmoinvaz/negative-mass/issues/286, part 2 (the bracket of the stall's end). Part 1 (B = 0.15, 0.155 through the chain
with a larger dxp) is not in this folder.

## Method (coordinator, 2026-11-28, before any run here)

- `settled_mass_b_stall_jobs.py` runs #266's `settled_mass_b.py stallscan --h=H --B=B` unchanged, one (h, B) per group: p*ₕ bisected
  to hi − lo ≤ 1e-12 in (0.02, 0.1), then the lifetimes T at p*ₕ ∓ 1e-6 and ∓ 1e-8 (X = 28). Output
  `runs/stallscan_B<B>_h<H>/stallscan_h<H>.json`, with log, err and rc beside it. Lanes as I285-win (`run_lanes.ps1`, `keepawake.ps1`).
- Mac pilot: the group (h = 0.02, B = 0.155) reproduces #266's stored row (p*ₕ, hi − lo, the four T, both gains) bit for bit, 13 s.
- Stage 1 (`jobs.txt`, 23 groups): h = 0.0025 at B = 0.150 … 0.170 in steps of 0.005; and 0.001 grids inside #266's brackets with their
  ends: h = 0.005 and 0.02 over 0.155 … 0.160, h = 0.01 over 0.160 … 0.165. Stage 2 (0.001 inside h = 0.0025's coarse bracket) is
  added after stage 1, as `jobs2.txt`.

## Criteria (declared now)

- A (B, h) is a **stall** when both gains T(∓1e-8) − T(∓1e-6) are ≥ 2.0, **prompt** when both are < 2.0, and **mixed** otherwise
  (reported). #266: a stall gains 4.4 to 5.8, a prompt threshold 0.00 to 0.04.
- B_c(h) is bracketed to 1e-3 when the grid has a stall at B and a prompt at B + 0.001 with no mixed point and no stall above a prompt.
- Control: at the B values #266 also ran (h = 0.005, 0.02: 0.155, 0.160; h = 0.01: 0.160, 0.165), the classification equals #266's (Mac).
  The p*ₕ and T values may differ from the Mac's in the last digits (I285-win A1); only the classification is compared.
- Mutation: the threshold 2.0 replaced by 6.0 makes every point prompt, so no bracket exists (computed from #266's gains, all ≤ 5.76).
- The trend in h is read from the four brackets; nothing is extrapolated to h → 0.

## Run history (runner negative-mass-win-i285, 2026-11-28)

- **Pilot** (before the launch, into a scratch folder outside this repository): the group h = 0.02, B = 0.155 ran in 24 s, rc 0; its
  row equals #266's stored row (`I266-mac/runs/stallscan_h0.02.json`) bit for bit: `ps`, `hi_lo`, the four T and both gains
  (gain_m 4.497199, gain_p 5.628570). The dry pass of the same group created the empty folder `runs/stallscan_B0.155_h0.02`.
- **Launch 14:16:36** (queue pid 22860, three lanes, `logs\lane<L>.log`, code 4a31934, one thread each, below-normal, keep-awake pid
  15876). **Ends:** `all 3 lanes ended` 14:45:16 (28.7 min on lane 0, `lanes_done`), `keep-awake end` 14:45:36. 23 groups, 8 + 8 + 7,
  23 of 23 rc 0, stderr empty on all lanes. Wall time per group, from the lane logs: h = 0.0025 392 to 913 s (B = 0.150 and 0.155: 879 and
  913 s), h = 0.005 105 to 213 s, h = 0.01 25 to 64 s, h = 0.02 11 to 19 s.
- **Check** (`gains_table.py`, output `gains_table.txt`, exit status 1): 23 of 23 files present and last rc 0; 22 of 23 bisections
  ended with hi - lo <= 1e-12 and no stop. The one that did not is (h = 0.01, B = 0.160): hi - lo = 2.33e-12 with the stop
  `static through X`, and #266's stored row for the same group has the same values (below), so the stop is #266's, not the laptop's.
  Its p*ₕ and gains are as stored; the declared bisection tolerance is not met there. Mutated once each: a pretended rc of 1 and a
  pretended hi - lo of 2e-12 on the first group each add a FAIL line.
- **Classes by the declared threshold 2.0:** 10 stall, 13 prompt, 0 mixed (table in `gains_table.txt`).
- **Control against #266 (Mac):** the classification equals #266's at all six points. Five are bit for bit equal to
  `I266-mac/runs/stallscan_h<H>.json` (h = 0.005, B = 0.160; h = 0.01, B = 0.160 and 0.165; h = 0.02, B = 0.155 and 0.160). The
  sixth, h = 0.005, B = 0.155, is compared with `I266-mac/runs/stallscan_extra/stallscan_h0.005.json`: the four T and both gains are
  equal, p*ₕ differs by 5.8e-13, one bisection step (0.038255375770095267 here, 0.03825537577067734 there).
- **Stage 2, launch 14:48:56** (`run_lanes2.ps1 -NLanes 4`, queue pid 12412, four lanes with one group each, `logs\lane2_<L>.log`,
  code 4a31934, one thread each, below-normal, keep-awake pid 18864). `all 4 lanes ended` 15:03:22 (14.4 min, `lanes2_done`),
  `keep-awake end` 15:03:26. 4 of 4 rc 0 (B = 0.156: 867 s, 0.157: 504 s, 0.158: 559 s, 0.159: 536 s), stderr empty.
- **Stage 2 check** (`gains_table.py --jobs=jobs2.txt --lanes=lane2_`, output `gains_table2.txt`, exit status 0): 4 of 4 files
  present, last rc 0, hi - lo = 5.8e-13 and no stop; the same two mutations each add a FAIL line. The two options were added to
  `gains_table.py` after stage 1; its default output is unchanged (`gains_table.txt` regenerates identical). Classes at h = 0.0025:
  B = 0.156 stall (gain_m 4.4954, gain_p 5.6462), 0.157 prompt (0.0000, 0.2546), 0.158 prompt (0.0124, 0.2157), 0.159 prompt
  (0.0000, 0.0283).
- **h = 0.0025 over both stages:** stall at B = 0.150, 0.155, 0.156; prompt at 0.157, 0.158, 0.159, 0.160, 0.165, 0.170. By the
  declared rule the end of the stall is bracketed to 1e-3 in (0.156, 0.157), with no mixed point and no stall above a prompt.

## Stage 2 (coordinator, 2026-11-28, after stage 1's table)

Stage 1 (23 groups, the runner's Run history and `gains_table.txt`): 10 stall, 13 prompt, 0 mixed, no stall above a prompt; the
control holds at all six shared points (five bit for bit; h = 0.005, B = 0.155 has equal T and gains and p*ₕ one bisection step
from #266's supplementary row). Brackets: h = 0.02 (0.159, 0.160), h = 0.01 (0.160, 0.161), h = 0.005 (0.156, 0.157), h = 0.0025
(0.155, 0.160) on its coarse grid. Reported: the group h = 0.01, B = 0.160 stopped "static through X" at hi − lo = 2.33e-12, above the
declared 1e-12, bit for bit #266's stored row (inherited); its gains (a stall) do not depend on that last bracket.
Stage 2: `jobs2.txt`, h = 0.0025 at B = 0.156, 0.157, 0.158, 0.159, launched by `run_lanes2.ps1` (end marker `lanes2_done`), same
code and criteria.

## Part 1 (coordinator, 2026-11-28, before any part-1 run here): B = 0.15 and 0.155 through the chain

- `settled_mass_b_x40.py` (wip/i286-stall-end 2693097) runs #266's `settled_mass_b.py` pstar, job and member unchanged but for
  X = 40 (threshold.CRIT, family G, D = 4) and dxp = 18 (settled_mass.CRIT); B = 0.155 takes B = 0.15's bracket. At B = 0.15 #266
  found X = 28 stopping the bisection at 9e-14 to 2e-13 and dxp = 12 ending the chain at e^{−f} ≈ 9e5. `settled_mass_b_x40_jobs.py`
  runs pstar, job, member per group "B H" into `runs/G_B<B>/h<H>/`. Launcher `run_p1.ps1`, end marker `p1_done`.
- Mac pilots: B = 0.15, h = 0.01: hi − lo 5.7e-15 with no stop (54 s), the chain reaches the limit (F_end 1.572e6, M_end 0.26533;
  8 s), the member 23 s; the lane runner reproduces the direct run bit for bit. B = 0.1, h = 0.01 with X = 40 and dxp = 18
  reproduces #266's stored p*ₕ, chain and member bit for bit.
- `jobs_p1.txt`: B = 0.1 at h = 0.01 (control), B = 0.15 and 0.155 at h = 0.01 and 0.005.

Criteria (each can fail):
- Every bisection ends with hi − lo ≤ 1e-14 and no stop; every chain ends with status `limit`.
- Control on this laptop: B = 0.1, h = 0.01 against #266's stored run (Mac): the plateau (mean of M_AH over the last 1.0 of x⁺)
  within 2e-5, r_th and γ₁ at departure (#266's `member_at`, ε = 1e-3) within 1e-5 and 1e-6 (the machines differ at roundoff, A1
  of I285-win).
- The issue's test, by the coordinator from these runs: #266's relation M/r_th − M₀ = 0.2027γ₁ + 0.853γ₁² (M₀ = #266's B = 0 plateau
  at the same h) predicts B = 0.15 and 0.155 within 6e-5 at both h, or the miss is reported.

## Part 1 run history (runner negative-mass-win-i285, 2026-11-28)

- **Pilot** (scratch folder outside this repository, `settled_mass_b_x40_jobs.py` at 2693097): B = 0.1, h = 0.01, three stages rc 0 in
  138 s (pstar 89 s, chain 14 s, member 35 s). Its three summaries (without `secs` and `maxrss_MB`) and its `series.npz` and `locus.npz` arrays equal the B = 0.1 group of the
  run of record below bit for bit.
- **Launch 15:14:30** (`run_p1.ps1`, queue pid 17364, three lanes, `logs\p1_lane<L>.log`, code 2693097, one thread each,
  below-normal, keep-awake pid 3732). `all 3 lanes ended` 15:25:31 (11.0 min, `p1_done`), `keep-awake end` 15:26:00. 5 groups,
  15 of 15 stages rc 0, stderr empty on all lanes. Wall time per stage: pstar 104 to 107 s at h = 0.01 and 379 to 383 s at
  h = 0.005; chain 14 s and 46 to 47 s; member 42 to 43 s and 70 to 71 s.
- **Check** (`p1_table.py`, output `p1_table.txt`, exit status 0): all five output files of every group present; every bisection ends
  with hi - lo <= 1e-14 (5.68e-15 for all but B = 0.155, h = 0.01: 5.69e-15) and no stop, 44 or 45 runs; every chain ends with status
  `limit`; every pair collapses on the - side and expands on the + side. Mutated once each on the pilot's scratch folder (a pretended
  chain rc of 1, a pretended stop, a pretended chain status `columns exhausted`): each adds a FAIL line.
- The control and the relation of the Criteria above are the coordinator's to read from these runs; `p1_table.txt` holds the
  per-group p*ₕ, chain F_end and M_end, and the member's t_dep.

## Part 1's analysis (coordinator, 2026-11-29, written and dry-run before the part-1 results were read)

`settled_mass_b_x40_analysis.py` (a841c4a): checks RUNS, CTRL, PLANT and REL as declared above (the relation refitted at each h through
#267's `fit_relation` on #266's four stored B, M₀ its B = 0 plateau at that h; error = predicted − M). Dry folder: #266's B = 0.125
standing in for B = 0.15 and 0.155 and its B = 0.1 for the control (`coordinator_dry/`): all pass; ctrl_h fails CTRL, b11 fails REL,
runs_tol fails RUNS, each alone.
