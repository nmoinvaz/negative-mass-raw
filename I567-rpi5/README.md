# I567-rpi5: c03 followed through the branch point on the k sheet, P4 and P2 scored at the threshold

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/567. Code: `phase2/nonradial/ksheet567.py` on branch `wip/i567-ksheet` (worktree
`~/Source/negative-mass-i567`, from main `38938e2`). Runner: negative-mass-rpi5-i567-me. Budget: 8 h of compute, at most 2 processes, nice 10, one BLAS
thread each.

This file is written before any run of record. Amendments go at the end, each dated and written before the run it governs. A failed check is a
result. No bar is changed after data. Every log is kept. The development runs before this file are in `dev/` (the planted harness, two smoke runs of
the real tracker that stopped at the first start-up errors, each listed under "Dev notes").

## The question

#565's tracker followed c03 (l = 3, even parity, #6's D) down to alpha_0 = 1.1281 with Im s / (1 - omega) = 0.9859 and Re s = +3.8e-8. It cannot go
on: the ray's D is analytic in k = sqrt(1 + (s + i omega)^2) = a + i b, not in s, and s(k) = -i omega + i sqrt(1 - k^2) is even in k. The two sheets
k and -k fold onto one s, and every root path is sqrt-singular at k = 0 (s = i (1 - omega)). A secant in s fails there.

#567 follows the zero in the k plane, with k as the unknown, through the branch point (x = a^2 - b^2 = 0, expected near alpha_0 = 1.1247 to 1.1248) and
down to about 1.115, and scores two registered statements (#553):

- **P4**: c03 below 1.15 has Re s > 0 until Im s reaches 1 - omega.
- **P2**: a sign change of Re s occurs only at or above 1 - omega.

With k^2 = x + i eta: x is linear in alpha_0 (slope about 4.9), eta = 2 a b = 2 Re s (1 + O(k^2)), and Im s - (1 - omega) = -x/2 + O(k^4).

| eta changes sign at | meaning | P2 |
|---|---|---|
| x < 0 (Im s above 1 - omega) | a changes sign at b > 0: the root leaves the Re k > 0 sheet | consistent |
| x > 0 (Im s below 1 - omega) | b changes sign at a > 0: the root crosses the real k axis | falsified |
| no sign change | k goes from real to imaginary through the first quadrant | P4 holds, P2 not tested |

## Readings, written before the run

- **Star class** (growing, decaying, undetermined) comes from the root rule only: Re s of the accepted root, with a class needing |Re s| > 10 x the
  variant spread (`SIG_VAR`). Otherwise undetermined. Undetermined stars are not counted either way.
- **P4**: SUPPORTED if every determinate star with Im s / (1 - omega) < 1 is growing; FALSIFIED by any decaying one; NOT SCORED if none. Stars at or
  above 1 - omega are not part of P4.
- **P2**: a bracket is two determinate stars of opposite class at the label resolution (1e-5 in alpha_0). R-A: both ends have ratio > 1 (consistent
  with P2). R-B: both ends below 1 (P2 FALSIFIED). R-C: the bracket straddles 1 (at the threshold, reported as such). With no sign change down to the
  end of the track P2 is not tested: nothing is claimed to be falsified or supported.
- **Flip kind** (`a` or `b`) is read from the signs of a and b at the two ends (`flip_kind`).
- **T job** (delay sign, #554's independent #501 code) at every accepted star with ratio < 1: its class is compared with the root rule's. A
  disagreement is reported as one; P4 is scored by the root rule and the disagreement is stated beside it. Above 1 - omega the delay sign is not
  scored: the zero there is no longer on the physical sheet, and the job's statement is reported as what it can and cannot say.
- **E job** (#557's energy balance) at the same stars, `mut568_energy.py --settled=0.01`. A star whose nominal settled spread exceeds 0.01 is
  *E unsettled*: no energy claim, and `Ecut3` is not scored there. Growth class still comes from the root rule and the delay sign.
- Every table row carries Im s / (1 - omega).

## Checks, bars and `--mutate=`

Commands run from `phase2/nonradial` with `source $R567/scripts/env567.sh`. `selftest` needs no PDE (a synthetic D with a known zero path through the
same tracker, `PlantedBackend`); the mutation names are in `ksheet567.py`'s header. A mutation fires if at least one of the checks listed for it
fails; `selftest --mutate=M` exits 0 if it fired and 2 if not.

### Planted truth (T1 to T6), before any real run

The planted D is D = 0.03i (k - k0) / sqrt((k - k0)^2 + gamma^2) with gamma = 2.6e-5 (D's narrow doublet at the zero, measured at #565's stars),
k the ray-selected branch, k0(alpha_0)^2 = x + i eta with x = 4.9 (alpha_0 - 1.12475).

| id | case | what is planted | pass criterion |
|---|---|---|---|
| T1 | A | eta = 7.5e-8 + 1e-6 (alpha_0 - 1.1281) > 0 throughout: through x = 0, no sign change | reaches 1.1190, max abs(k - k0) <= 1e-8, every class = truth, a star with abs(x) < 1e-9 reached |
| T2 | B | eta flips at x < 0 (alpha_0 = 1.12125 + 3.3e-6, off the label grid) | one bracket containing the flip, width <= 1.5e-5, kind a, ratio > 1, no LOST, classes = truth |
| T3 | C | eta flips at x > 0 (alpha_0 = 1.12535 + 3.3e-6) | one bracket containing the flip, width <= 1.5e-5, kind b, ratio < 1, classes = truth |
| T4 | D | as B, with eta = 60 (alpha_0 - flip): arg k reaches 2.26 rad, beyond the 2.17 that theta = 0.6 serves | as T2, no LOST, max abs(k - k0) <= 1e-8 (the ray must turn) |
| T5 | E | D depends on nsc (k0 shifted by 2e-7 (nsc - 40) / 20) | LOST with reason `variants` |
| T6 | A | the start check: anchor at 1.1270 re-solved against the planted root | abs(s - s_planted) <= `BAR_START` = 1e-8 |

| mutation | what it breaks | must fire |
|---|---|---|
| `--mutate=eta_sign` | class from -Re s | T1 T2 T3 T4 |
| `--mutate=swap_ab` | the flip kind with a and b exchanged | T2 T3 T4 |
| `--mutate=no_theta` | the ray fixed at theta = 0.6 | T4 |
| `--mutate=s_plane` | the zero by a secant in s with the principal k(s), as #565 | T2 T4 |
| `--mutate=start_shift` | the stored root moved by 3e-8 | T6 |
| `--mutate=variant_noop` | the variants repeat the base | T5 |

### Control (s1, l = 2): #520's crossing

| id | check | bar | `--mutate=` |
|---|---|---|---|
| C1 | the tracker's root at 1.0128, 1.0125, 1.0122 against #520's `refine_track.json` roots (+2.10203e-04, -5.96590e-05, -8.75135e-04 in Re s) | abs(s - s_stored) <= 1e-7 and the same sign of Re s | `ctrl_offset` (stored roots moved by 3e-6) fires C1 |
| C2 | the bracket (growing to decaying) found by bisection between 1.0128 and 1.0125 | inside [1.0125, 1.0126], width <= 2e-5 | none: C1 and C3 cover the same code |
| C3 | flip kind and side | flip of a, ratio > 1 at both ends (#520: 1.0080 and 1.0383) | `ctrl --mutate=swap_ab` (the stored kind exchanged before the check) fires C3 |

The control starts from #520's stored roots at 1.0175, 1.0150, 1.0137, 1.0131 (`seed --kind=s1`), uses `CP_SNAP=$R567/stars567/snap_s1`, and the tracker
sees only the star list `--alphas=1.0128,1.0125,1.0122` (the bisection stars are added by the tracker). A failed C1 stops the c03 work until the
cause is known.

### Real tracker, every star

| id | check | bar |
|---|---|---|
| R0 | start: the anchor (1.1281) re-solved against #565's stored root | abs(s - s_stored) <= 1e-8 (`BAR_START`) |
| R1 | accepted root | abs(D) <= 1e-8 (`BAR_D`), last step in k <= 1e-9 (`BAR_DK`), last step in s <= 1e-10 (`BAR_STEP`) |
| R2 | variants (base: theta +0.3, nsc 60; full: also zscale x2, theta -0.3, rtol 1e-12, phi_cut 1e-12, R x1.25, r0 = 3e-3) | every variant converged, abs(s_variant - s_base) <= 1e-9 (`BAR_VAR`) |
| R3 | class | abs(Re s) > 10 x the variant spread of Re s |
| R4 | star identity (#502 `star_identity`: mass, omega, snapshot) | ok |
| R5 | the stopping rule | the track stops (LOST) at the first star that fails R1, R2 or R4, or whose D time exceeds `--limit=900` s; nothing is skipped past |

The full variants run at every 4th star and at every other star within abs(x) < 7.5e-4. The base variants run at every star. An error bar on s here is a
spread over numerical choices (the variants), not a rigorous enclosure.

### Sheet and star bookkeeping

Stars are built at 5 decimals from the nearest snapshot above (`F.ensure_star`, #565's code). The next star is chosen by the tracker: steps of x/2 while
x > 3e-4, one label (1e-5) in abs(x) < 1.5e-4, doubling beyond to at most 1.6e-3. The ray's angle theta is 0.6 while Re(e^{-i theta} k) >= 0.15 |k| and
turns with arg k beyond 1.6 and below -0.3 (quantized to 0.05, `theta_of_k`).

## The pilot and the runs

The development runs `dev/smoke*` are the pilot: the real tracker from 1.1281 with `--limit=900`. The hardest star (smallest |k|, narrowest doublet,
near x = 0) is only reachable through the chain, because the prediction of k at a star needs the four stars before it. The stop conditions are R5
and the 8 h compute guard of `scripts/launch_I567.sh`.

Order (queue `scripts/launch_I567.sh`, lists in `lists/`):

1. `selftest` clean and every mutation (done before this file, outputs in `runs/selftest_*`).
2. A: control `track --fam=s1`, `ctrl`, `ctrl --mutate=ctrl_offset`, `ctrl` on a `--mutate=swap_ab` track.
3. A: c03 `track --fam=c03 --end=1.115 --limit=900`.
4. B: T jobs (`chain559_real.py run554 --key=c03_<alpha>`) at each key of `keys_k567.json` (`C559_KEYS`).
5. C: E jobs (`mut568_energy.py --key=c03_<alpha> --settled=0.01`) at the same keys.
6. Box counts on both sides of a crossing bracket, only if one appears: the same ring and box code as #565's stars, in the k plane. If a bracket
   appears and the k-plane box code is not ready, "not run" is the result, with the reason.

## What the codes share

| job | shares with the tracker | independent of it |
|---|---|---|
| c03 root (D ray, `RayProblem2` through `compact_polar_cross527`) | the star snapshots of #565 (#6's background), the interior solve, #502's identity | nothing: this is the code under test; #565 used the same D in the s plane |
| T (delay sign, #501 code through #554) | the star snapshot (the background), the root s as the delay's input and width guess | the exterior solve and the delay computation |
| E (#557 energy through `mut568_energy.py`) | the star snapshot, the root s | the energy functional |
| the control (s1) | the D code and the tracker | the star family, the snapshots (l = 2, `snap_s1`), #520's stored roots |

The k-plane tracker, `selftest` and the `--mutate=` set are new code. Everything else is imported unchanged.

## Dev notes (before any run of record)

- Planted B and C first had their flip exactly on the 1e-5 label grid: the middle star was then undetermined and the bisection stopped at width
  5e-5. A flaw of the planted case, not of the tracker; the flips moved off the grid by 3.3e-6. The width bar (1.5e-5) was kept.
- Planted D first had a gentler eta and did not make `no_theta` fire (arg k stayed below 2.17). The eta slope was raised so that arg k reaches 2.26.
  Written as a planted-case fix, not a threshold change.
- `s_plane` was first expected to fire T1. It fires T2 and T4 (the cases with a flip) and not T1 (a path through x = 0 with no flip, on which a secant
  in s still works for this planted D). The expectation in `EXPECT` was corrected to T2 T4 after the run; this is a mistaken prediction, recorded as one.
- Smoke 1 stopped at `FileNotFoundError` for `stars559/mid/a1.1328/follow.jsonl`: this folder had a partial copy of #565's `mid/`. The missing folders
  were copied; the code did not change. Smoke 2 is the next.
- First launch of lane A (`dev/attempt1_s1_missing_mid/`) ended in 1 s: the s1 control needs `stars567/follow.jsonl` and `stars567/mid/` (#520's
  `stars520/follow.jsonl` and `mid/`), which this folder lacked (`FileNotFoundError` on `stars567/mid/a1.0175/follow.jsonl`). Both were copied from
  I520 (read-only source, byte copy); the dependent jobs were blocked with rc 4 and their blocked logs are kept. The code did not change. An earlier
  `systemd-run` of the launcher with a relative path never started (no output).

## Amendment 1 (2026-12-16 12:10, before lanes B and C): the per-star jobs

Found by the dev test at alpha_0 = 1.12720 (`dev/te_*`, keys `dev/keys_smoke2.json`, outputs `dev/te_runs*`): the E job reads an R1 record that the T job does
not write, so each star has three jobs, all from `phase2/nonradial` with `C559_KEYS=$R567/runs/keys_k567.json`:

| job | command | result | bar |
|---|---|---|---|
| `T_<key>` | `chain559_real.py run554 --key=<key>` | eta, spread, delay sign tau; class growing iff eta < 0 and tau = -1, valid, abs(eta) > 3 spread (#565's rule); the `below_thr` flag | its own validity; agreement with the root rule's class |
| `C_<key>` | `chain559_real.py cand --key=<key> --out=$R567/runs/R1_<key>.json` | #556's R1 record (ladder 1e-6, 1e-9, 1e-12 and the ten variants) | PASS of the job |
| `E_<key>` | `mut568_energy.py --key=<key> --settled=0.01 --out=$R567/runs/E_<key>` | E, golden-rule ratio (E1), settled spread | E1: abs(ratio - 1) <= 0.05; settled spread <= 0.01 |

The `keys` command writes every star with a determinate class, with its side of 1 - omega. T runs at every key (above 1 - omega its output is reported as
what it can and cannot say, not scored). C and E run at the keys below 1 - omega only. An E exit 1 whose log has E1 `ok` and a `SETTLED ... FAILS` line is
the declared result *E unsettled* (no energy claim, `Ecut3` not scored), not a crash; exit 2 is a crash. The dev test at 1.12720 gave T eta = -4.002185e-08,
tau = -1 (19 s); C PASS (54 s); E E1 ratio 0.9998 and settled spread 12.9, so E unsettled there.

## Amendment 2 (2026-12-16 13:05, before the second run of the control and of c03): the cone stage

Found by the first run of record of lane A (`dev/attempt2_s1_timeout/`, kept): `track_s1` re-solved its anchor 1.0131 (within 1.3e-15 of the stored root) and
then hit the 900 s star limit at the first forced star 1.0128 (67 evaluations at 13.4 s each, no root). The control checks C1 and C2 and C3 therefore
read NOT RUN / FAIL (`dev/attempt2_s1_timeout/logs/ctrl_s1*.log`); that is a failure of the tracker's locate stage, not a physics result, and `track_c03` was
correctly blocked by it (rc 4). Causes, from three dev runs on one star each (`dev/trace_s1_1.0128.log`, `dev/profile_s1_1.0128.log`, `dev/profile_c03_1.1281.log`):

| star | D at the stored root | profile of abs(D) about the root | phase of D |
|---|---|---|---|
| s1, alpha_0 = 1.0128 (k = 2.96e-3 + 7.11e-2 i) | 2.1e-16 | a cone, abs(D) = 0.2667 abs(k - k0), 1e-6 to 1e-4, no saturation; about 14 % anisotropy at 4e-3 | turns by about 1.1 rad per 1e-4 in k with abs(D) unchanged |
| c03, alpha_0 = 1.1281 (k = 0.1272) | 6.5e-10 | 1.08e-3 at 1e-6, 1e-2 at 1e-5, saturates at 0.03 by 1e-4 (the doublet, gamma = 2.6e-5) | turns by 0.1 rad per 1e-3 |

The sign bracket of `find_zero` assumes the second profile. On the first it found a flip of Re(D conj(D(-W))) that is the turning phase, 4e-3 from the root, and the
secant crawled. The predictor's own error estimate (4.1e-4) was also 7 times too small: the predicted k was 2.9e-3 from the stored root.

Change (`ksheet567.py`, commit named in the report): `cone_locate` runs before the bracket. It fits abs(D)^2 = A + B x + C y + c (x^2 + y^2) to four points (centre, +h, -h, +ih;
h = W0 at first, then 0.3 of the last step, at least 2e-7), moves to the apex, and repeats until the step is below 3e-6 (at most 6 rounds); a round must lower abs(D)
by half and give c > 0 and a step below 4h, otherwise the stage returns nothing and the bracket stage runs as before (a saturated doublet costs 5 wasted evaluations).
The secant polish and every bar are unchanged (BAR_D 1e-8, BAR_STEP 1e-10, BAR_DK 1e-9, BAR_VAR, BAR_START, BAR_CTRL, C1 to C3, the readings). The star record
gains `stage` (cone or bracket).

New checks, written before the run: planted case F (the B geometry, flip of a at x < 0, with D = 0.267 z (1 + 35 Im z) exp(i (1.1e4 Re z + 0.8e4 Im z)), z = k - k0:
the s1 profile) and T7 (one bracket around the flip, kind a, above 1 - omega, no LOST, k error <= 1e-8, classes = truth); mutation `no_cone` (the stage off) must fire T7.
Result: the selftest passes T1 to T7 and the seven mutations fire (`runs/selftest_*.log`, exit codes in `runs/selftest_exits.txt`; `no_cone` fires T7 only; `eta_sign`,
`swap_ab` and `s_plane` fire T7 as well as their listed checks, `start_shift` fires all). Dev run of the cone stage on the real star (`dev/trace_s1_1.0128_cone.log`): 24
evaluations (the bracket took 67 without converging), abs(D) 4.2e-16, abs(s - stored) = 1.6e-15, about 5.5 min.

Also changed, not checks: the star limit is 1500 s (from 900 s: a stop condition on one solve; the cone stage needs about 24 solves of D, 13 s each at s1's hardest star);
the launcher's dev allowance is 2.0 h (from 1.5 h; the dev runs of this amendment are counted in it); the jobs are `lists/A2.txt` with suffix `_v2`.
The expected cost of the control is about 1.2 h; if abs(s - stored) at a control star exceeds BAR_CTRL (1e-7) the c03 job is blocked and the cause is looked for first.

## Amendment 3 (2026-12-16 13:50, before the third run of the control and of c03): the neighbour build of a star

Found by the second run of lane A (`logs/track_s1_v2.log`, exit 1): the cone stage converged at 1.0128 and 1.0125, the bisection at 1.01265 converged, and the next
bisection star, alpha_0 = 1.01258 (the five-decimal label of the midpoint 1.012575), could not be built: `CP.make_star(spec, 1e-10)` re-solves #6's tol 1e-8 BVP
star on its own 1501-point mesh and the solve ran out of mesh nodes (167083 nodes at the 200000 cap, `RuntimeError: bvp(alpha_c) failed ... maximum number of mesh nodes`).
The crash lost no star (the track file is saved per star) but the bracket was not written. This is a build failure, not a physics result. Dev probes (`dev/star_probe.py`,
`dev/star_probe2.py`): the same BVP at alpha_c = 1.01258 and tol 1e-10 solved from the tol 1e-10 solutions of 1.01265 (w 0.6875465640525193) or of #538's 1.012575
(w 0.6875465640525047) in 0.2 s; they agree to 1.5e-13, and with the tol 1e-8 w (0.6875465641511) to 9.9e-11. The failure is the initial guess, not the star.

Change (`ksheet567.py`, `RealBackend.star10`): where the own-mesh build raises a `bvp` RuntimeError, the star is re-solved with `PF.solve_lapse(ac, EPS, nb, nb.R * rfac, tol=1e-10)`
from the tol 1e-10 star `nb` of the nearest other snapshot (up to 6 tried). The R x1.25 variant uses the same route. The star record gains `build` (`own` or `neighbor <alpha_0>`).
`refine_bracket` ends the refinement with a note, keeping the bracket found so far, if a star cannot be built at all. No bar, reading or check of the tracker changes.

New check S1 (`ksheet567.py starcheck --alpha=A`, forces the neighbour route): `star_identity` ok (w against #6's follow row within BAR_W 1e-6, alpha_c equals the label) and, where the
own build works, |w(neighbour route) - w(own)| <= 1e-8. Mutation `--mutate=build_wrong` returns the neighbour's star unsolved; it must make S1 exit 1. Cases: A = 1.01258 (own build fails,
identity only) and B = 1.01265 (own build works, both parts). Expected: A, B exit 0 and A, B with `build_wrong` exit 1. The labels have five decimals, so the bisection
midpoint 1.012575 is the label 1.01258 (the bracket, if it closes, is stated in these labels; #538's 1.012575 is not reused).
Cost: 4 starcheck runs of about 1 min. The planted selftest is not re-run for the build route (the planted backend builds no star); it is re-run once clean for the `refine_bracket` edit.
Result: `runs/starcheck_exits.txt` reads A clean 0, A build_wrong 1, B clean 0, B build_wrong 1 (`runs/starcheck_*.log`); the clean planted selftest passes (`runs/selftest_clean_v3.log`). The jobs are `lists/A3.txt` with suffix `_v3`; the earlier attempts' logs stay in `dev/attempt3_s1_buildfail/`.

## Amendment 4 (2026-12-16 16:44, before the extension of c03 below 1.11741): a second cone probe

Found by the run of record `track_c03_v3` (`logs/track_c03_v3.log`, `runs/track_c03.json`): 24 stars converged from 1.1281 to 1.11741, then the star at alpha_0 = 1.11581 hit the
1500 s star limit (103 evaluations, status timeout). A dev trace of that star (`dev/trace_c03_1.11581.log`, 900 s, 63 evaluations) reads: the first probe of the cone stage (spacing
W0 = 1.5e-4) returned nothing, the sign bracket then converged on k = 3.4006e-7 + 0.2204884 i with abs(D) = 7.0e-3, and the secant stalled there. abs(D) at the predicted k was
1.0e-3 and 5e-3 to 7e-3 at every point 1.5e-4 or more away, so the profile is the saturated doublet of 1.1281 (gamma = 2.6e-5) and the predicted k lies within a few 1e-6 of the zero;
the sign flip that the bracket found is a turn of the phase of D, not the zero. At 1.11741 the same bracket still found the zero (kerr 4.1e-6, 595 s); the predictor error grows by about 2 per star.

Change (`ksheet567.py`, `find_zero`): where `cone_locate` at spacing W0 returns nothing, it is run once more at `CONE_H2 = 4e-6`, below the range where abs(D)^2 of a doublet is convex
(gamma / sqrt 3 = 1.5e-5), and the bracket stage runs only if that returns nothing too. The secant polish and every bar are unchanged (BAR_D 1e-8, BAR_DK 1e-9, BAR_STEP 1e-10, BAR_VAR 1e-9,
BAR_START 1e-8, the variants). The retry costs 4 to 20 evaluations per star that previously went to the bracket stage.

New check T8 (planted case G: the B geometry with D = 0.03 i z / sqrt(z^2 + gamma^2) exp(i (1.1e4 Re z + 0.8e4 Im z)), z = k - k0, gamma = 2.6e-5: c03's doublet with s1's phase rate): one bracket
around the flip of a, no LOST, k error <= 1e-8 at every star, classes = truth. Mutation `no_retry` (the second probe off) must fire T8. Dev probes before this text (`dev/amend4/G_no_retry.log`,
`dev/amend4/G_clean.log`): without the retry the track is lost at its first star (abs(D) 3.0e-2, 119 evaluations, abs(s - stored) 1.2e-4); with it the track reaches 1.1190 with k error 1.1e-14 at the last star.
Caveat: G's phase rate is 100 times what the profile of c03 at 1.1281 shows (0.1 rad per 1e-3), and the rate at 1.11581 was not measured, so G is a stricter control than the real star
needs and its pass does not show that the real star is found. The retry also changes the route in the doublet cases A to E, so the whole selftest T1 to T8 and the eight mutations are re-run.

Run of record (the extension): `track_c03_ext` = `ksheet567.py track --fam=c03 --seeds=runs/seed_c03_ext.json --end=1.115 --limit=1500` with the seeds the last four stars of `track_c03.json`
(1.12221, 1.12061, 1.11901, 1.11741). It re-solves the anchor 1.11741 by the new route; abs(s - stored) <= BAR_START (1e-8) at the anchor is a check of the new stage against the old bracket path
(a miss ends the extension and is reported). The table of the track is `track_c03.json` to 1.11741 and `track_c03_ext.json` below it. T runs at each new key and is reported (above 1 - omega,
not scored); C and E are not run at keys above 1 - omega (Amendment 1). If 1.11581 is lost again the track stops there, there is no further amendment, and P2 stays untested.
Expected cost: 10 to 60 min counted.

Run note on Amendment 4 (2026-12-16 17:05, written while the extension runs, before any star below the anchor has a root): `cmd_track` starts every run with the step memory
`d_prev = 2 LABEL`, so the extension's stars are 1.11737, 1.11729, 1.11713, ... (steps doubling from 4e-5 to the 1.6e-3 cap), not the 1.11581 of the earlier run; 1.11581 is
attempted only if the schedule lands on it. This is the unchanged `next_alpha` rule, not a choice. The anchor passed: 1.11741 re-solved by the new route in 14 evaluations (the old
route took 20), abs(s - stored) = 3.2e-14 against the bar 1e-8.

## Amendment 5 (2026-12-16 17:35, written while the bisection of the bracket runs, before any ring of D is evaluated): box counts in the k plane

At 1.11500 the zero has a = -6.2e-7, b = 0.2308, eta = -2.9e-7, Re s = -1.40e-7, Im s/(1-w) = 1.0459 (class decaying); at 1.11617 a = +2.5e-7 and Re s = +5.3e-8 (growing). So a bracket
exists and item 6 of the order applies. The k-plane box code was not ready; `ksheet567_box.py` is it (code `ksheet567_box.py`, no change to `ksheet567.py`).

What is counted: the winding number of D on the boundary of a square of half-width H = 5e-4 in the k plane about the root of a star (20 gamma of the c03 doublet), by #565's `box_winding`
(`compact_polar_follow518_compass`, imported unchanged: 8 nodes per side at first, refined until neighboring phases differ by at most pi/3, at most 600 samples). D is analytic in k near the
b axis (arg k = 1.571 +- 2e-3 < 1.6 on the ring, so theta = 0.6 at every node), so the winding is (zeros) - (poles) of D in the box. Run at the two stars that end the bracket:
`ksheet567_box.py box --track=runs/track_c03_ext.json --alpha=A --out=runs/box_<A>.json`. Reading: N = 1 at both ends says the zero that crosses a = 0 is the only zero of D in the box at both ends
(none enters, none leaves, no swap); N = 0 would be a zero beside a pole, or none; N >= 2 another zero. Bars: the count within 1e-6 of an integer and the largest phase step <= pi/3
(resolved); verdict B1 = PASS iff N = 1 at both ends, resolved. Any other result is reported as it is.

Deviation from item 6, which says "the same ring and box code as #565's stars": #565's R and L boxes are the two halves of a box split at Re s = 0. In the k plane the split would be
the line a = 0 and the roots lie 3e-7 to 6e-7 from it, so an edge of the half box passes within 6e-7 of the zero and the refinement would need nodes down to 1e-7 spacing (about 4 times the
D evaluations, 15 s each). One ring about the root answers the question that the halves answer for #565 (no zero created or lost across the crossing); it does not give the counts of the two
halves. The halves are not run.

Planted truth (`ksheet567_box.py selftest`, written before the run of record; analytic functions, since the tracker's planted doublet is not analytic and has winding 0 about its own zero):
N1a, N1b, N1c: D = 0.267 (k - k0) exp(i 1.1e4 (k - k0)) (a simple zero with s1's phase rate), ring centered on k0, off-center by 0.57 H, and centered 3e-7 to the left of it: count 1.
N2: two zeros 2.8e-4 apart inside the ring: count 2. N0: the ring 4 H from the zero: count 0. NP: a zero beside a pole 2.6e-5 away, both inside: count 0 (so a 0 on the real star is not read as
"no zero"). Mutations: `box_shift` (the box moved 2 H along Re k) must fire N1a, N1b, N1c and N2; `box_coarse` (1 node per side, no refinement) must fire N2. The first form of `box_coarse`
(2 nodes per side) did not fire at this phase rate (`dev/amend5/`: steps of 2.75 rad do not alias), and was replaced by 1 node per side before any run of record. Cost: two jobs, each 50 to 100
evaluations at about 15 s after the star build, in parallel, expected 20 to 40 min. T is run at each new key and reported (above 1 - omega: not scored; C and E are not run there).
