# I297-win: the order in h of family G's member at #283's small-γ₁ route points W1 and C1 (D = 4)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), worktree `C:\Users\nathan\Source\negative-mass-i297`
on `wip/i297-route-order` (62867aa; scripts by the coordinator). Issue: https://github.com/nmoinvaz/negative-mass/issues/297.

## Method (coordinator, 2026-11-29, before any run here)

- `settled_mass_route_jobs.py` runs #283's `settled_mass_route.py` pstar, job and member unchanged, per group "B XC W H LO HI"
  (#283's jobs format), into `runs/R_B<B>_xc<XC>_w<W>/h<H>/`, with the Windows `resource` stub of #286's wrapper.
- Mac pilot: W1 (0.07905, 3, 1) at h = 0.01 reproduces #283's stored p*ₕ (lo, hi), chain and member bit for bit (50 s).
- `jobs.txt`: W1 = (0.07905, 3.0, 1.0) and C1 = (0.0393, 4.0, 0.5) at h = 0.0025, 0.005, 0.01, 0.02, with #283's brackets; the
  finest first. Launch `run_lanes.ps1` and `keepawake.ps1` through WMI as I285-win's README does; end marker `lanes_done`.

## Criteria (declared now; the analysis is the coordinator's)

- Every bisection hi − lo ≤ 1e-14 and no stop; every chain ends with status `limit`.
- Control: the laptop's h = 0.005 and 0.01 members against #283's stored ones (Mac): γ₁ within 2e-6, r_th within 1e-6, ṙ_th within
  1e-7 (the machines differ at roundoff, I285-win A1).
- The issue's test: from the four h (on this laptop), the observed order of γ₁ at W1 from (0.01, 0.005, 0.0025) lies in [1.5, 2.5], or
  the order found is reported; the same for r_th and ṙ_th, and for C1. The Richardson values of γ₁, r_th, ṙ_th (from the finest two
  h, observed order) are stated, and #283's P3 is recomputed with them.

## Run history

Code: `wip/i297-route-order` at 62867aa (worktree `C:\Users\nathan\Source\negative-mass-i297`), Python 3.14.10, numba 0.68.1, numpy 2.5.4.

- **Pilot** (foreground, scratch folder outside this one): W1 at h = 0.02, bracket (0.0032, 0.0064): pstar, job, member rc 0, 52 s,
  p*ₕ = 0.005342294367405702. The same p*ₕ (all digits) came out of the main run's W1 h = 0.02 group.
- **Launch** 2026-11-28 15:33:45 through WMI (`run_lanes.ps1 -NLanes 3`, queue pid 20556; lanes 0, 1, 2 at pids 23868, 21740, 17516,
  below normal; `keepawake.ps1`, pid 17660); 18.2 GiB free at launch. Lane L takes the groups of `jobs.txt` with index % 3 == L.
- **Ends**: lane 2 finished 15:41:44 (6 stages, all rc 0); lane 1 at 15:56:14 (7 stages, the last rc 1, below); lane 0 at 16:00:24
  (9 stages, all rc 0); `all 3 lanes ended` and `lanes_done` at 16:00:24 (26 min 39 s wall); keep-awake ended with the queue. The lanes'
  `.err` files are empty. 18.5 GiB free afterwards; no memory report was needed.
- **Stage rc**: 21 of 24 stages rc 0. One group failed at its first stage; the lane stopped that group, as the runner does, and
  started nothing else:

  | group | h | stage | rc | what |
  |---|---|---|---|---|
  | C1 (0.0393, 4, 0.5) | 0.02 | pstar | 1 | `RuntimeError: bracket [0.0004, 0.0008] does not straddle the threshold: fate -1 at 0.0008, wanted 1` (2 s) |

  `runs/R_B0.0393_xc4_w0.5/h0.02/` holds only `logs/pstar.{log,err,rc}` and `pstar/points.jsonl` (two points, A = 0.0004 and 0.0008,
  both fate −1, T = 6.63 and 11.03). The bracket is `jobs.txt`'s, copied from #283's; nothing was rerun and no script or bracket was
  changed. The other seven groups' p*ₕ lie inside their brackets; the bisections took 38 runs (C1) and 41 runs (W1).
- **Stage times** (lane logs, wall): pstar of W1 and C1 at h = 0.0025 took 928 s and 931 s, the job 120 s and 119 s, the member 189 s
  and 190 s; at h = 0.005, 250 s / 35 s / 76 s (W1) and 217 s / 31 s / 65 s (C1); at h = 0.01, 61 s / 10 s / 36 s (W1) and
  68 s / 11 s / 39 s (C1); W1 at h = 0.02, 20 s / 3 s / 25 s.
- **Closing check** `route_table.py` (kept here; `python -I -X utf8 route_table.py <this folder>`; output in `route_table.txt`): per
  group, the three stages' last rc, the bisection's hi − lo ≤ 1e-14 with no stop, the chain's status `limit`, and the pair's
  ev40_a collapse / ev40_b expand. It exits 1 on the real folder, with four FAIL lines, all of C1 at h = 0.02 (pstar rc 1, job and
  member rc missing, five output files missing); the seven other groups pass all checks (hi − lo 5.82e-15, no stop, `limit`, pair
  collapse/expand). The check can fail: `--mutate=rc` (a chain rc of 1), `--mutate=stop` ('static through X') and
  `--mutate=status` ('columns exhausted') each added one FAIL line on the first group (checked on the pilot's folder and on this one).

## Amendment A1 (coordinator, 2026-11-29, after the lanes; no criterion changed)

C1 at h = 0.02 failed at its bisection: `jobs.txt` gave it #283's bracket (0.0004, 0.0008), which #283 used at h = 0.01 and 0.005,
and both ends collapse at h = 0.02 (p*ₕ there is about 0.0008025 by the laptop's three finer h: differences 4.45e-6 and 1.78e-5,
ratio 4.00). The coordinator's mistake. `jobs2.txt` reruns that one group with (0.0004, 0.0016); the lane runner reruns its pstar
stage as `pstar.2.log` (the first failure is kept) and then the chain and the member.

## Run history, A1 rerun

- Foreground, 2026-11-28 16:03:19 to 16:04:06 (48 s wall), same code 62867aa, below-normal priority, from the worktree:
  `settled_mass_route_jobs.py --raw=<this folder> --jobs=<this folder>\jobs2.txt --lane=0 --nlanes=1`. C1 at h = 0.02, bracket
  (0.0004, 0.0016): pstar (log `pstar.2.*`) rc 0 in 19 s, job rc 0 in 4 s, member rc 0 in 25 s; the three `.err` files are empty. The first
  failure's `pstar.err`, `pstar.log` and `pstar.rc` are kept.
- Bisection: p*ₕ = 0.0008024925122517743, lo = 0.0008024925122474087, hi = 0.0008024925122561399, hi − lo = 8.73e-15, no stop, 39 runs;
  chain `limit`.
- `pstar/points.jsonl` has 41 lines: the failed attempt's two points (A = 0.0004 and 0.0008, both fate −1) stay at the top, then the
  rerun's 39 runs (the first, A = 0.0004, repeats the failed attempt's first point).
- `route_table.txt` rewritten after the rerun: 8 groups, 24 of 24 stages rc 0, failed checks 0, exit 0. Its lane-log lines are the first
  launch's; the rerun's is in the terminal output above and in the stage logs.


## Amendment A2 (coordinator, 2026-11-29): the analysis, written and dry-run before the results were read

`settled_mass_route_order.py` (wip/i297-route-order 5a5a163) reads every group as #283 does and makes the checks declared above:
RUNS, CTRL (bars unchanged), PLANT (q = q0 + 3h² + 4h³: order 2.011 from the finest triple; with the h³ term removed, order 2 and
q0 exact), and ORDER (W1's γ₁ order from h = 0.01, 0.005, 0.0025 in [1.5, 2.5]). It reports the orders of γ₁, r_th, ṙ_th and the
plateau from both triples, the Richardson values (finest two h, the finest triple's order when it lies in [1, 4], else 2), and #283's P3
with the h = 0.005 values and with the Richardson values. Dry folder of #283's runs (h = 0.02 and 0.0025 standing in by its 0.01 and
0.005; `coordinator_dry/`): RUNS, CTRL and PLANT pass, and ORDER is undefined there by construction. Mutations: ctrl_pt (each point
against #283's other point) fails CTRL; runs_tol fails RUNS; h_swap (the two finest h swapped) makes ORDER undefined when the
convergence is monotone. A first mutation, ctrl_h (the control against #283's other h), did not fire: at these points the h = 0.01 and
0.005 members differ by 1.3e-6 in γ₁, below CTRL's bar of 2e-6, so it was replaced by ctrl_pt before any result was read.
