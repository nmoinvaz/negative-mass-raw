# I520-rpi5: following the growing l = 2 zero s1 of the compact phantom star below alpha_0 = 1.0175, past the branch point of k-

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/520 (follows #517, #512, #505, #502).
Code: `phase2/nonradial/compact_polar_branch520.py` on branch `wip/i520-branch` (imports `compact_polar_restart517.py`, `compact_polar_dilute512.py`,
`compact_polar_onset505.py`, `compact_polar_track502_fine.py`, `compact_polar_track502.py`, `compact_polar.py`, `compact_polar_zero366.py` and runs
`winding2.py` unchanged). Read-only inputs: `I517-rpi5` (`runs/down_s1.json`, stars `stars517/`), `I517-mac-review`. Everything below is **numerical evidence** from
#6's `polar_solver` (the determinant D is shared with #6, #366, #502, #505, #512 and #517; #501 is the independent code).

Layout: `scripts/launch_I520.sh LIST` (flock'd queue worker, `lists/*.txt` job lines `name|command`), `scripts/env520.sh` (the environment of by-hand runs), `logs/`,
`done/*.rc`, `runs/` (track json of record; `down_s1_I517.json` is a copy of #517's), `dev/` (development runs, not of record), `cache/` (winding2 caches),
`stars520/` (a copy of `I517-rpi5/stars517`: `snap/`, `follow.jsonl`, `mid/` midpoint builds; the star builder writes here).

## Declaration, part 1 (written before any evaluation of D; nothing real has been read)

### The task, as I read it

#517 followed s1 from alpha_0 = 1.0575 to 1.0175, where s = 2.314e-4 + 0.2537i (reproduced on the Mac to 1e-14, `I517-mac-review`), and gave 1.0125 up at 7200 s with no
evaluation finished. The dilute star is alpha_c = 1.0095759485, w = 0.7603, 1 - w = 0.2397. The question: does s1 reach the dilute star as a growing zero, cross onto
the other sheet of k- = sqrt(1 + (s + i w)^2) (branch point s = i (1 - w); the code's `ks` returns (k+, k-) with k+ = sqrt(1 + (s - i w)^2)), or decay?

1. **Step 1.** Time one D at the 1.0125 guess and at 1.0150, with the radius it uses; post a plan with an ETA on #520.
2. **Step 2.** Continue s1 below 1.0175 in steps of 0.0025 or less with a method that does not scale the start radius as 40 / Re k-.
3. **Step 3.** At each star record Im s1 against 1 - w; where s1 reaches the branch point, show what happens, with a box count on the physical sheet on both sides.
4. **Step 4.** Repeat #517's NP-scan failures at 1.0300, 1.0250, 1.0225 and 1.0200 with a smaller step or a cubic predictor.

### Step 1: what is timed

The guess at a star is #517's own predictor: the quadratic Lagrange polynomial through the three last accepted roots (alpha_0 = 1.0225, 1.0200, 1.0175 of
`I520-rpi5/runs/down_s1_I517.json`), evaluated at the star (`compact_polar_restart517.predict`). The stars are #517's (`stars520/`), the problem is built as #517's
`attempt` builds it (`CP.make_star(spec, 1e-10)`, `CP.problem(st, 2, rtol=1e-10, phi_cut=1e-9)`).

`compact_polar_branch520.py time` evaluates, at each of (1.0200 and 1.0175 at their accepted roots, the reference; 1.0150 and 1.0125 at their guesses) one D, with the
pieces timed separately: `regular_plane`, `zerilli_q`, `scalar_plane`. For each it records R_s - r_m = 40 / min(Re k+, Re k-) (the radius `scalar_plane` uses), the number
of chunks `_integrate_plane` takes, the number of J evaluations, Re k-, Re k+, and the wall time. Each D is limited to 1800 s (SIGALRM, `F.limited`); a D that does not
finish is recorded as such. No acceptance criterion is attached: the numbers go into the plan. Hypothesis (the runner's, from reading `polar_solver.py`, not yet
measured): the cost of `scalar_plane` is proportional to the chunk count, hence to 40 / Re k-.

### Step 1: result (read 2026-12-02 00:35 and 00:38, `runs/time520.json`, `runs/raytime520.json`; posted as comment 7339941496)

Old D: 3.0 s at 1.0200, 3.2 s at 1.0175, 3.9 s at 1.0150, **514.7 s** at the 1.0125 guess. The guess s = 2.463e-4 + 0.32546i has Im s > 1 - w = 0.3108, where
Re k- = 1.456e-3, so `scalar_plane` starts at R_s - r_m = 27466.6 and takes 13733 chunks (1181062 J evaluations, 513.5 s). The hypothesis of part 1 (cost
proportional to the chunk count, hence to 40 / Re k-) holds: 20 to 55 chunks at the other three. The generator is `scripts/plan_post.py`.
The ray D (method of part 2) costs 3.3 to 7.2 s at the six guesses 1.0300, 1.0175, 1.0150, 1.0125, 1.0100 and the dilute star.

## Declaration, part 2 (written 2026-12-02 before any real D below alpha_0 = 1.0175 beyond what part 3 lists was read)

Part 1 above stands. Part 2 declares the method, the planted check, the rules of the track, every check with its bar and `--mutate=`, the order of runs and the
time limits. Part 3 (appended before the real runs) lists what each mutation did in development. Nothing here is loosened after data are seen; a failed
check is reported as a result. Status words: everything is **numerical evidence** unless a line says otherwise.

### Method change (step 2): the ray D

`compact_polar_branch520_ray.py`, class `RayProblem(polar_solver.PolarProblem)`. The two exterior "decaying" objects are defined by decay along the ray
r = r_m + t e^{-i theta}, t >= 0, theta0 = 0.6, in place of the real axis. The exterior equations are analytic in r (vacuum, f = 1 - 2M/r).

- **Zerilli** Riccati variable q: started at r_m + T_z e^{-i theta} with T_z = zscale ((nsc + 20 l) / Re(s e^{-i theta}) + 50), nsc = 40, zscale = 1 in the base.
- **Scalar 2-plane**: the two eigenvalues of the frozen vacuum block at R_c = max(R_star, r_m) with the smallest Re(e^{-i theta} lambda); rate = minus the
  second smallest; T_s = nsc / rate; the spectral projector at R_c + T_s e^{-i theta}; the plane is integrated along the ray to R_c, then along the real axis
  to r_m through the star's J (background below R_star, vacuum above), as polar_solver does. A `ValueError` (the ray does not separate the pair, rate <= 1e-9) is a
  failed evaluation. The old rule R_s = r_m + 40 / min(Re k+, Re k-) is gone: at the 1.0125 guess it costs 514.7 s per D (part 1), the ray D costs 3.3 to 7.2 s.
- **Why the ray D should equal the physical D_0 on Re s > 0** (the runner's reasoning, **not proved**): for Re s > 0 the principal k- = a + i b has a > 0 and
  Im k-^2 = 2 Re s (Im s + w) != 0; for b >> a, Re(k- e^{-i theta}) = a cos(theta) + b sin(theta) > 0, and for k+ (Im s < w) a cos(theta) > |b| sin(theta) holds
  at these stars. The recessive solution then stays recessive across the rotation 0 .. theta0 and no Stokes line is crossed. This is the coordinator's note of
  2026-12-02: D_theta = D_0 only if the physical decaying solution still decays along the ray and no Stokes line is crossed between theta = 0 and 0.6; past
  Im s = 1 - w a rotated D can also vanish at resonances on the other sheet of k-, and those do not move with theta either, so **theta-independence does not
  separate them**. The identification therefore rests on X1 (below), not on F7. The box counts (step 3) use the ray D; its equality with D_0 is checked at the roots only.
- **Argument principle**: D_ray = H(s) g(s), H holomorphic, g continuous and nonvanishing, T_s(s) = nsc / rate(s) continuous, so the winding count is that of D.
  `RayBoxProblem.Rs_fixed` returns R_c + T_s e^{-i theta} so that `winding2.py` (unchanged) removes the trivial phase with the point the plane started from.
- **Boxes lie on the physical sheet**: x0 > 0 always (the cut is Re s = 0, Im s >= 1 - w). The ray D continues analytically across the cut, so a box with x < 0 would
  count zeros on the other sheet.

### Planted check (declared before the real run): P12

A zero p(alpha_0) planted by D -> D (s - p), with u = 1.0175 - alpha_0,
Re p = 2.0e-4 + 2.8e-3 u - 0.1 u^2, Im p = 0.2000 + 12.43 u + 520 u^2 + 14576 u^3 + 187073 u^4 (the quartic fit of #517's roots at 1.025 .. 1.0175 with the Im offset
0.0537 below s1; p crosses Im = 1 - w at about 1.0113 and ends at Im 0.34). Start 1.0175, history = p at 1.025, 1.0225, 1.02, 1.0175, start offset `T.PLANT_OFFSET`, the real star
at every alpha_0, the ray D, the scan-and-fit at every star, the cubic predictor. **What it tests**: the tracker (predictor, step rule, rejection, window rule, scan)
and that the ray D is smooth and finite at stars past the branch point, at the cost of a real D. **What it does not test**: that the ray D equals D_0 (X1).
Declared sequence (`compact_polar_branch520.py sim`, arithmetic only, `R.DECLARED["P12"]`): accepted 1.0175, 1.015, 1.0125, 1.0112, 1.01, 1.0095759485; one rejection 1.0125 -> 1.01
(reason jump); bracket none. Pass: every accepted p recovered to BAR_PLANT = 1e-9 (F1), the sequence and rejections equal the declared (F1), F2 .. F10 as below.

### Rules of the track

- Steps: H0 = HMAX = 0.0025, HMIN = 0.000625 (halving on a rejection), the nominal step is doubled after an accepted star up to HMAX.
- Predictor: the cubic Lagrange polynomial through the last four accepted roots (#517 used the quadratic through three); the anchor's history is #517's four roots
  at 1.0175 and above (real track) or p at 1.025 .. 1.0175 (planted). Mutation `predict_sign` reflects the change about the last root.
- Acceptance of a star: |D| <= 1e-8 (BAR_D), last secant step <= 1e-10 (BAR_STEP), identity of the star (F6), move |s - s_prev| <= BAR_JUMP = 0.05 (else `jump`),
  move <= RATIO = 10 x the previous accepted move (REF_FLOOR 1e-5) unless the step is at HMIN (else `ratio`), no iterate outside the window.
- **Window**: |Re s| <= WIN_RE = 0.2 and |Im s| <= **0.5 constant**. #505's rule min(0.5, 0.88 (1 - w)) = 0.2735 at 1.0125 would cut off the real s1 (Im about 0.33),
  mutation `wim_old` restores it. F8 of #517 is replaced by F8': the recorded window is 0.5 at every attempt.
- Limit 7200 s per star (the secant plus its scan); a star without a root then is **given up and recorded** (F5), mutation `timeout`.
- The anchor 1.0175 is re-solved with the ray D from #517's stored root: T1' |s - s_517| <= 1e-8 (#517's own bar was 1e-11 for the same D; the ray D is a different
  function of the same root), mutation `start_offset` (the start moved 3e-8).
- Class change (growing -> decaying, Re s crosses 0): the track stops after 3 more stars, no refinement.

### Checks of a track, their bars and mutations (`report` prints them; `--mutate=` is the run's)

| id | what | bar | mutation |
|----|------|-----|----------|
| T1' | the anchor re-solved with the ray D equals #517's root (real) | 1e-8 | `start_offset` |
| F1 | planted: recovered error, accepted sequence, rejections equal the declared; the simulator equals the declared sequence | 1e-9 | `predict_sign`, `scan_stop`, `fit_sign` |
| F2 | bracket equals the simulator's (none for P12) | exact | as F1 |
| F3 | the window rule holds on every accepted step | exact | `no_window` |
| F4 | reaches the end or stops after the tail; not lost or given up | exact | `timeout` |
| P8 | the predictor starts nearer to the root than the previous root | start_err < move | `predict_sign` |
| F5 | no star given up at the limit | exact | `timeout` |
| F6 | star identity (a_c, w) at every star | #512's bars | (inherited) |
| F7 | the 11 variants of each real star: spread <= 1e-8, each root |D| <= 1e-8 and last <= 1e-10, each variant changed its parameter (liveness) | 1e-8 | `variant_noop` |
| F8' | the window recorded is 0.5 at every attempt | exact | `wim_old` |
| F10 | the last accepted star is #5's dilute star (alpha_c, w) | 1e-6 | (inherited) |
| NP-scan | the secant moves the scan's estimate by at most BAR_SCAN, not on the grid edge | 1e-8 | `scan_stop` |
| NP-fit | each round's linear model lands nearer the root than its grid point | ratio 0.5 | `fit_sign` |

F7's 11 variants: #6's five (`v:base` .. ), the Zerilli ray length x2, x4, x8 (`zscale`), the ray angle 0.3 and 0.9, the scalar ray length 60 decay lengths
(`nsc 60`). F7 is a robustness spread of the ray D over its own parameters; **it does not identify the sheet** (see the method).
"Error bar" below always means: roots are secant roots with |D| <= 1e-8 and last step <= 1e-10 of this D, not an enclosure.

### K1 and X1 (the coordinator's check of 2026-12-02, declared before it is read)

**K1** (`kmin`): at every accepted root below 1.0175 record k+ and k- on the principal branch, Re(k+ e^{-i theta}), Re(k- e^{-i theta}), and the ray lengths (T_s, rate, gap,
chunks, T_z) the ray D used. Pass at a root: Re k- > 0, Re(k+ e^{-i theta}) > 0, Re(k- e^{-i theta}) > 0. Mutation `k_sign` (theta -> -theta) fires only where Im k- >> Re k-,
i.e. past the branch point. K1 says the physical decaying solution decays along the ray at that s; it does not exclude a Stokes crossing.

**X1** (`xcheck`): the check that decides. At the stars chosen by the rule `xstars` (below), from the stored ray root s0: the secant with the ray D and the secant with the
old theta = 0 D (the physical sheet by construction). Pass at a star when all hold:
|ray - old| <= BAR_X1 = 1e-8; |old - s0| <= 1e-8; |D| <= 1e-8 and the last step <= 1e-10 for both; and **|D_0(s0)| <= BAR_D0 = 1e-2 |D_0(s0 + D0_REF)|**, D0_REF = 1e-3 (the old D does
vanish at the ray root, read against the old D at a reference point 1e-3 away). If D_0 does not vanish there, **the root is not a physical mode** and is reported so.
Stars: the first accepted star with Im s1 > 1 - w ("first past"), the star at index (i_first + i_last) // 2 ("a later one"), the last accepted star ("end state"); if none is
past, the last. Also at 1.03, 1.0225, 1.0175 (#517 roots, the ray D against the old D where both are cheap) and 1.0150. **Limit** 14400 s per star (the old D at the end state
costs about 1300 to 2500 s per evaluation, the secant about 6 to 8); a star that does not finish is **NOT DONE and fails**, reported as "not verified".
Mutations: `x1_shift` (the ray root read 3e-8 off), `x1_ref` (|D_0| read at the reference point), and the run-time `ray_short` (nsc = 0.5) and `ray_wrongpair` (nsc = 4 and the two
growing scalar eigenvalues). The inward integration converges to the dominant decaying plane, so the two ray mutations are expected **no-ops at 1.0175 and 1.0150** (Re k- not small)
and live only past the branch point; they are read at the first-past, later and end-state stars. A mutation that does not fire there is reported as a dead control.

### Step 4: the NP-scan failures of #517 (1.0300, 1.0250, 1.0225, 1.0200)

`nparith` (control NPA, arithmetic only): the recomputed quadratic guess equals #517's stored guess to 1e-12 and its error equals #517's `start_err` at all 7 stars (mutation
`nparith_shift`: the quadratic evaluated 1e-6 off). It also prints the cubic guess errors. **Arm A** (`nprepeat`): the old D, #517's stars, the cubic guess through the four nearest accepted
roots above, the scan-and-fit and secant as #517's, steps as #517's. Pass at a star: NPR1 the root equals #517's within 1e-8; NP-scan (not on the grid edge, |root - estimate| <= 1e-8);
NP-fit (ratio <= 0.5). Mutations `scan_stop`, `predict_sign`. **Arm B** (conditional on a failure in arm A): `track --method=old --anchor=1.035 --end=1.02 --h0=0.0025 --hmax=0.0025`, steps of 0.0025
(the stars 1.0325 and 1.0275 are built on demand), read by `npb` (roots equal #517's within 1e-8 at the four stars; mutation `npb_shift`) and `report`'s NP-scan, NP-fit.
The answer to "does NP-scan then pass" is the list of per-star results of whichever arm ran.

### Step 3: boxes on the physical sheet (`boxes`, `boxcheck`, winding2 unchanged with the ray D)

- **CB**: at every accepted star after the anchor, a box Re in [x0, x1], x0 = max(0.5 min(Re s, Re s_prev), 1e-6) > 0, x1 = max(Re s, Re s_prev, x0) + max(2 max |Re s|, 2e-5),
  Im from min(Im s, Im s_prev) - h to max + h, h = max(2 |Im s - Im s_prev|, 1e-3), with a planted zero inside. **B1**: it passes `check3` (rc 0, an integer count within 0.05, planted
  difference 1; its misplant run rc 1, difference 0, the same count; its reverse run rc 1, difference -1, the opposite count) and counts **1 if the root has Re s > x0, 0 if it has left**.
  Mutation `cb_off` expects one more.
- **W** (wide): Re in [1e-4, 0.05], Im in [0.01, 0.5], at the last star below Im s1 = 1 - w, the first star above it, and the last star. **B3**: `check3` passes and the count is at least
  1 if Re s > 1e-4 (the tracked root), else at least 0; mutation `w_off` expects one more. A wide box may count other zeros; they are listed, not explained here.
- **B2** (a reading, not a check): the CB box of the first star past 1 - w with the `wrongpair` ray D (its own cache `cache_m_wrongpair`); its count is printed beside the plain count. It shows whether a box
  count is sensitive to an error in D; the count of a box does not verify the ray D (X1 does).
- Where s1 reaches the branch point or leaves the physical sheet, the "both sides" are the CB and W boxes of the last star before and the first star after that event, plus the
  box at the star where the root is lost. Re s <= 0 at a star means the root has left the physical sheet; its CB box (x0 = 1e-6) must then count 0.

### Acceptance (declared before the real runs)

1. P12 passes all checks above, and each mutation run fails the check it targets (part 3).
2. At every accepted real star: T1' (anchor), F3 to F8' (F3, F4, P8, F5, F6, F7, F8') and K1.
3. X1 at the stars above; B1 and B3 at the stars above.
4. An end state, one of: s1 at the dilute star (F10) with its box count; the star where it leaves the physical sheet, with box counts on both sides; the star where it is lost, with a
   box count. Each star with no root after 2 h is given up and recorded.
5. Step 4: the per-star table of NPR1, NP-scan, NP-fit for arm A (and arm B if run).

### Run order and process rules

At most 2 processes, nice 10, one thread each, detached (`systemd-run --user --unit=nm-i520-<name>` or `scripts/launch_I520.sh`), logs never overwritten. Order: P12 of record; the
mutation runs; the real track (`--variants=v8`); K1; X1; boxes; step 4. A progress post is at most 5 lines, its numbers generated from the logs by a script.

### What was read in development (disclosure; none of it is a root of #520 below 1.0175)

- The stars' w and 1 - w at 1.03 .. 1.0095759485 (from the star specs): 1 - w = 0.476697, 0.450913, 0.434089, 0.413478, 0.387679, 0.354562, 0.310845, 0.251685 at 1.03, 1.025, 1.0225, 1.02, 1.0175, 1.015, 1.0125, 1.01.
- #517's roots and its NP-scan records (`start_err` 1.65e-3, 2.86e-3, 1.47e-3, 1.18e-3 at 1.03, 1.025, 1.0225, 1.02), the quartic fit of its roots (the shape of P12), and the simulation of P12.
- The ray D against the old D at the anchor 1.0175 (`dev/anchor_none.log`: |s - s_517| = 6.10e-10) and at 1.03 (a scratch probe, no file kept; X1 redoes it of record).
- `dev/anchor_*.log`: the old definitions of `ray_short` (nsc = 4) and `ray_wrongpair` (growing pair, nsc = 40) were **no-ops at 1.0175** (same root); hence the redefinition above, and the
  statement that they are live only past the branch point.
- `dev/mutprobe6.log`: |D| of the ray D and of the mutated ray D at s0 = 2.5e-4 + 0.331i and s0 + 1e-3 at the star 1.0125 (the quartic fit's guess, not a root): short ray changes |D| by 0.1 %
  (nsc 0.5) and the wrong pair by 65 % (nsc 4). |dD/ds| about 18.9 there, so a 0.1 % change of |D| = 9e-3 is a root shift of order 6e-7 (an estimate, not measured), against the bar 1e-8.
- `dev/plant12_dev.log` and the `dev_*` runs of the queue `lists/dev2.txt`: the planted P12 development track and its mutation runs (part 3).
- The ray D costs 3.3 to 7.2 s at the six guesses of step 1 (`runs/raytime520.json`).

<!-- 2026-12-02 03:22: dev_var and dev_var_noop of lists/dev2.txt ran on the planted track, where variants are skipped by design (#505's classify_star: `not a.plant`);
     dev_var is a plain planted run, dev_var_noop was stopped at start (dev/aborted_dev_var_noop.log, empty). F7 liveness is exercised on a real star above 1.0175 instead (lists/dev3.txt). -->

## Declaration, part 3 (written 2026-12-02 after the development controls, before any real D below alpha_0 = 1.0175)

### The script of record is frozen

Code branch `wip/i520-branch`, commit **8247704** (`8247704ca89b4be5dfc3b85e5ad72b4fd3d7e566`), `phase2/nonradial/`:

| file | sha256 |
|------|--------|
| `compact_polar_branch520.py` | `3b018f6f2058b1c5d0b364e918bdb07985418ca42461a1bea5a063e497252f28` |
| `compact_polar_branch520_ray.py` | `e018389b54d8583833c32486469b37c17a1c99c8acdd96334d380a153327ee98` |
| `compact_polar_branch520_winding.py` | `1ea5e5bf4ec8c2b247cb2dd68662bf9b7edda755f6e3fcda75a921597ffeec7d` |

Every run of record starts after this section and uses these files. A later edit is declared in a new section with the reason; the runs it affects are repeated.
Runs of record are the jobs of the lists other than `dev*.txt`; everything under `dev/` is development.

### What each mutation did in development (the targeted check is the one it must fire)

All on the planted P12 (`plant12_*`) unless the row says otherwise; the full `report` of each is `dev/<name>_report.txt`, the table is made by `dev/devreports.sh`.

| mutation | run | targeted check | dev result | other checks that fired |
|----------|-----|----------------|------------|-------------------------|
| none | `plant12_dev` (whole track 1.0175 .. 1.0095759485) | all | 12 of 12 pass; accepted and rejected sequence equals the declared; max planted error 1.57e-18 | |
| `wim_old` | `plant12_wim_old` (end 1.0175) | F8' | FAIL: window 0.3412 at 1.0175 | none (8 of 9 pass) |
| `timeout` | `plant12_timeout` (end 1.0175) | F5 | FAIL: given up at 1.0175 | F1, F4, NP-scan, NP-fit (the run ends at the start) |
| `predict_sign` | `plant12_predict_sign` (end 1.015) | P8 | FAIL: worst start_err/move 2.000 at 1.0150 | F1 (accepted [1.0175, 1.0169, 1.0156, 1.015], two `nonconv` rejections), NP-scan (grid edge) |
| `scan_stop` | `plant12_scan_stop` (end 1.015) | NP-scan | FAIL: |s - estimate| 1.28e-06 at 1.0175 and 3.05e-06 at 1.0150 (bar 1e-08) | none |
| `fit_sign` | `plant12_fit_sign` (end 1.015) | NP-fit | FAIL: ratios 2.0 to 2.11 | NP-scan (1.29e-07, 3.65e-07) |
| `variant_noop` | `real_var_noop` (real star 1.0275, anchor 1.03) | F7 | FAIL: 9 liveness failures (every variant parameter unchanged) | none; the plain run `real_var` passes F7 with spread 1.34e-12 |
| `start_offset` | `anchor_start_offset` (real 1.0175) | T1' | FAIL: |s - s_517| 3.06e-08 (plain 6.10e-10, bar 1e-08) | |
| `k_sign` | `kmin --no-ray` on `plant12_dev.json` | K1 | FAIL at the three stars past the branch point (1.0112, 1.01, 1.0095759485; Re(k- e^{-i theta}) -0.114, -0.226, -0.258); passes at 1.0175, 1.015, 1.0125 | |
| `x1_shift` | `xcheck --read` on `xcheck_dev.json` | X1 | FAIL at both stars: |ray - old| 2.96e-08, 2.95e-08 (plain 6.2e-10, bar 1e-08) | |
| `x1_ref` | same | X1 | FAIL at both stars: the ratio |D_0(s0)|/|D_0(ref)| is 1.0 (plain 1e-11, bar 1e-02) | |
| `nparith_shift` | `nparith` | NPA | FAIL at all 7 stars: |quadratic - stored guess| 2.5e-06 .. 1.2e-05 (plain 0) | |
| `npb_shift` | `npb --track=real_var.json` | NPB | FAIL at 1.0300: 2.96e-08 (plain 6.16e-10) | |
| `ray_short`, `ray_wrongpair` | `xcheck --stars=1.03 --mutate=` | X1 | **no effect at 1.03**: |ray - old| 6.16e-10 in both, the plain value; they are live only where Re k- is small | |

Development X1 (plain) at 1.03 and 1.0225 (`dev/xcheck_dev.log`): |ray - old| 6.16e-10, 6.24e-10; |D_0(s0)|/|D_0(s0 + 1e-3)| 1.4e-11, 3.0e-12; both pass.
**Consequence for the two ray mutations**: they are dead controls at the stars above the branch point, as declared in part 2. Their liveness is read at the first-past, later and end-state stars of the real track
(`xcheck --mutate=ray_short` and `ray_wrongpair`, a root shift of more than 1e-8 from the plain ray root, which X1 then reports as FAIL); if they stay dead there, that is reported as "the mutated ray D agrees with the
plain ray D at the root to <x>", a fact about the root's insensitivity to the ray start, not a pass of a control.

`dev_var` and `dev_var_noop` of `lists/dev2.txt` were meant to test F7 but ran on the planted track, where the variants are skipped by design (as in #505, `classify_star`: `not a.plant`):
`dev_var` is a second plain planted run (10 of 10 pass), `dev_var_noop` was stopped at its start (`dev/aborted_dev_var_noop.log`, empty). F7 and `variant_noop` were developed on the real star 1.0275 (`lists/dev3.txt`),
above 1.0175, where the roots are #517's neighbours.

### Updated list of what was read in development (part 2's list stands, plus)

- the planted P12 run and its mutation runs above; the real star 1.0275 (anchor 1.03) with its 11 variants (root +2.0369491202e-04 +1.687060369101e-01i, spread 1.34e-12); X1 at 1.03 and 1.0225; `kmin --no-ray` on the planted track.
- no real root below 1.0175 has been read.

### Time budget and order of the runs of record

The ray D costs 3.3 to 7.2 s; a star costs about 450 to 600 s (scan, about 140 evaluations) plus about 150 s of variants; the planted P12 took 58 min. The old D at the end state is about 1500 s per
evaluation, so X1 at the end state takes hours; it runs after the track, on the stars `xstars` selects. Queue (two workers, nice 10):
1. `P12_record` (plain planted track, `--variants=none`) and `real_track` (`track --variants=v8 --out=...`), in parallel;
2. the mutation runs of the table above for the planted track (`predict_sign`, `scan_stop`, `fit_sign`, `wim_old`, `timeout`) and `variant_noop` on the real star 1.0275, the anchor re-solve `start_offset`;
3. K1 (`kmin`), then X1 (`xcheck`) at the stars above, the NP repeat (arm A), `nparith`, the boxes.
The mutation runs of record repeat the development runs with the frozen script; the plain P12 run of record repeats `plant12_dev`.

### Order of the runs of record (amends part 2's order, declared before the first of them starts)

Two workers. `lists/runA.txt` is `scripts/chainA.sh`: the plain planted P12 (`logs/P12_record.log`, `runs/plant12.json`), its `report` (`runs/plant12_report.txt`), and **only if that report says
`12 of 12 checks pass`**, the real track (`logs/real_track.log`, `runs/real_track.json`, `--variants=v8`). A failing planted check stops the chain and the real track is not started.
`lists/runB.txt` runs in parallel on the second worker: the mutation runs of the table above (`mut_*`, `var_real`), X1 at the three cheap stars (`x1_cheap`: 1.03, 1.0225, 1.0175, old D and ray D, from #517's roots) and the
NP repeat arm A (`np_A` and its two mutations at 1.03). The mutation runs do not read anything the real track reads. After the track: K1, X1 at 1.0150 and the `xstars` stars, boxes, arm B if arm A fails.
