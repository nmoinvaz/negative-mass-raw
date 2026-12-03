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

## Declaration, part 4 (written 2026-12-02 09:55 PST, after the noise finding below; the projected ray D has been read only at the points of the probes listed here)

### What happened (disclosure)

1. The real track of part 3 reached 1.0100 (class change at 1.0118, tail rule). X1 (old D) passes at 1.0150, 1.0137 and 1.0131 and fails at 1.0118, 1.0112 and 1.0100
   (`runs/xcheck_*.json`, posted on #520 as comment 7350533206).
2. The boxes (part 3's `lists/boxes_jobs.txt`, queues `runE`, `runG`) ran with the frozen ray D. Two had started: CB 1.0131 (`logs/b_s1_a1.0131_CB.log`) and W 1.0118
   (`logs/b_s1_a1.0118_W.log`, partial edge phases -3.6988 and -3.9287 printed; **no count of any box was printed**). Reading the CB 1.0131 cache (`cache/winding2_cache_a1.0131_*.pkl`) showed |D| near 2.4e-2
   with a random phase at Im s 0.3207 to 0.3209 and 356 evaluations with steps down to 2.6e-7 (a smooth |D| is 7.4e-3 there). I stopped both workers (`systemctl --user stop`), did not start the rest of
   `runE`/`runG`, and kept both logs and both caches in place as evidence (not results). `scripts/noise_probe.py` (`runs/noise_probe.txt`) confirmed the noise at one point and its variants.
3. The 1.0131 star of the real track already carries it: F7 FAILs there (spread 6.21e-06, bar 1e-8; the theta = 0.9 variant), the only F7 failure of the track.

### The hypothesis and its test (`scripts/proj_probe.py`, `runs/proj_probe.txt`, the criteria written in the script before it ran)

Hypothesis: the vacuum Jacobian is block diagonal (J[0:2, 2:] = J[2:, 0:2] = 0), so the scalar 2-plane has zero Zerilli rows (0:2) in exact arithmetic. The Householder QR leaks about 1e-16 into them after every
chunk; along the inward ray the leak grows like exp(rate_Z T) against the scalar column's exp(rate_s T), T = 40 / rate_s, rate_Z ~ Im s sin(theta) ~ 0.18 at Im s = 0.32. For rate_s below about 0.09 to 0.12
the leak reaches order 1 and D is noise. The cure tested: set rows 0:2 to zero after every QR. Alpha_0 = 1.0131, Re s = 6.924317e-4:

| Im s | scalar rate | T | unprojected vs projected (relative) | projected rtol 1e-12 vs projected | projected |D| |
|------|-------------|---|-------------------------------------|-----------------------------------|----------------|
| 0.3100 | 0.1533 | 260.9 | 3.5e-14 | 1.6e-09 | 5.6546e-03 |
| 0.3200 | 0.0913 | 437.9 | 1.26e-03 | 2.9e-09 | 7.5185e-03 |
| 0.3205 | 0.0869 | 460.3 | 1.60e-01 | 3.0e-09 | 7.4823e-03 |
| 0.3208 | 0.0841 | 475.5 | 2.26 | 3.1e-09 | 7.4641e-03 |
| 0.32085 | 0.0836 | 478.2 | 4.28 | 3.2e-09 | 7.4612e-03 |
| 0.3215 | 0.0772 | 518.3 | 4.23 | 3.4e-09 | 7.4265e-03 |

Criteria as written before the run, and what happened:

| criterion | result |
|-----------|--------|
| the projected |D| is smooth: within 5 percent of 7.4e-3 at Im 0.3200 .. 0.3215 | PASS (7.43e-3 .. 7.52e-3, at most 1.6 percent) |
| the projected D agrees to 1e-6 relative with its rtol 1e-12 and nsc 60 variants | **FAIL as written**: rtol 1e-12 agrees to 3e-9, nsc 60 differs by 5.4e-2 .. 8.8e-2 (and theta 0.3 by 0.55 .. 0.70) in the complex D |
| the unprojected class disagrees with the projected by more than 1e-3 at 0.3208 | PASS (2.26) |
| control: Im 0.3100 and 0.3200 unchanged by the projection to 1e-8 | Im 0.3100 PASS (3.5e-14); **Im 0.3200 FAIL (1.26e-3)** |

Two failed sub-criteria, not loosened. (a) The control failing at 0.3200 means the noise already shows at rate 0.0913, before the point (0.3207) where it first looked large. (b) The complex D carries a
normalization phase that depends on the start radius (nsc) and on theta, so the agreement bar of the complex D across them was ill-posed; the |D| of the variants agree to the five printed digits at every point
(7.4641e-3 at 0.3208 for the projected, nsc 60 and theta 0.3 classes). That replacement reading was formed after the data; it is a reading, not a pass. The hypothesis's threshold (rate 0.09 to 0.12) is a statement
read off these seven points, not a derived number.

### The projected ray D (new files; the three frozen files of part 3 are unchanged, their sha256 as in part 3)

| file | sha256 |
|------|--------|
| `compact_polar_branch520_ray2.py` | `f0abd08269d8ae15a0b045febbd4a71ee2461bc6cabc824076be6aec070b62d7` |
| `compact_polar_branch520_proj.py` | `9144c589b5c82b7fbee8e66f1dcb8c99702c4e59522813ac28805c323737f890` |
| `compact_polar_branch520_winding_proj.py` | `1b8fbe94084284707c1d8c081e55b9ec48a6f8a23b620e730b3e7bbf193f3a9d` |

- `ray2`: `RayProblem2`, `RayBoxProblem2` subclass the frozen classes and zero rows 0:2 of the scalar plane after every QR of the **first (vacuum) stage** (far point to R_c = R). The second stage (through the star,
  R to r_m = 22.7) is unchanged. `RAY2_MUT=noproj` switches the projection off.
- `proj`: imports the frozen script, replaces `RayProblem` by `RayProblem2`, the history of `track --anchor=A` by that of `runs/real_track.json` (env `BRANCH520_HISTORY`; needs four stored roots at alpha_0 >= A, so
  the anchor is 1.0131 at the lowest), the box commands by `compact_polar_branch520_winding_proj.py` with the cache directory `$R520/cache_ray2` (a winding2 cache tag has no D variant, so a new D needs a new
  directory), the left edge of the CB box at 1.0118 by 1e-4 (below), and every box command by `timeout 14400`. Same subcommands and arguments otherwise.
- **Equivalence check** `scripts/ray2_equiv.py` (`runs/ray2_equiv.txt`, `runs/ray2_equiv_noproj.txt`): `RayBoxProblem2`'s D at Im 0.3100, 0.3200, 0.3208, 0.3215 equals the probe's projected values to 1e-9 relative; with
  `RAY2_MUT=noproj` it must instead disagree with them (1.26e-3 .. 4.2) and agree with the probe's unprojected values to 1e-9. Result: projected 8.5e-11 max; noproj disagrees 1.26e-3, 2.26, 4.23 at
  0.3200, 0.3208, 0.3215 (0.3100: identical, as it must be) and agrees with the unprojected values to 1.9e-10. The same comparison first ran once from a scratch script (same numbers); the script of record repeats it.

### What the projection touches

Estimated, not measured (hypothesis above, with rate_Z = Im s sin theta): the noise factor 1e-16 exp(40 (rate_Z / rate_s - 1)) is negligible at 1.0150 and 1.0137 (rate_s 0.30, 0.19), of order 1e-3 .. 1 at 1.0131
(rate_s 0.0996, rate_Z 0.178), and about 1e-10 at 1.0118 (rate_s 0.138) and below. **`scripts/reroot.py`** reads that, replacing the estimate: it re-solves every accepted star of `runs/real_track.json` from its stored root
(secant, the frozen `attempt`, same bars) with the projected D, reading |new - stored| per star. Control: with `RAY2_MUT=noproj` every star returns to |new - stored| <= 1e-9 with the bars met (it must reproduce the
stored fixed points of the same D); mutation `--mutate=read_shift` (the stored root read 3e-8 off) must FAIL at every star. Run order: noproj control, its mutation, then the projected reading. The reading has no bar:
a star that moves by more than 1e-8 is a root of the frozen track that the projected D replaces, and is reported as such. The frozen real track (`runs/real_track.json`) stays as recorded and is labelled "ray D,
unprojected" wherever it is quoted. X1 compares against the old D (theta = 0, real axis, no ray) and is not affected.

### The refinement of [1.0118, 1.0131] (declared before it runs)

Question: where in [1.0118, 1.0131] does s1 cross Im s = 1 - w (about 1.01287 by linear interpolation) and Re s = 0, and what is the path in the plane of kappa = k- continued from Re s > 0 above the branch point
(Re s = a b, Im s - (1 - w) = (b^2 - a^2) / 2 for kappa = a + i b near the branch point; kappa = k- principal where Re s > 0, kappa = - k- principal where Re s < 0 and Im s > 1 - w)?
Command (one slot, nice 10, detached): `BRANCH520_HISTORY=$R520/runs/real_track.json $PY compact_polar_branch520_proj.py track --anchor=1.0131 --end=1.0118 --h0=0.0003 --hmax=0.0003 --variants=v8
--out=$R520/runs/refine_track.json` (limit 7200 s per star as before; steps of 0.0003 give the stars 1.0128, 1.0125, 1.0122, 1.0119 and the end 1.0118). Every step is at or below HMIN = 0.000625, so the `ratio` rejection is off (as the
rule says at HMIN); `nonconv`, `jump` (0.05), `timeout` and `window` stay. Class-change rule unchanged (stops after 3 more stars).

- The anchor 1.0131 is re-solved with the projected D from the stored unprojected root. T1' then compares two different functions of the same root: a FAIL (bar 1e-8) is the size of the noise error of the stored
  1.0131 root, not a defect of the refinement, and it is reported as such (the `reroot` reading is the same number).
- Checks at every accepted refinement star: `report` F1-F8' as in part 3 (F7: the 11 variants, now with the projected D; spread bar 1e-8), K1 (`kmin`; K1 is a reading at a star with Re s < 0, where the root is on the
  continued branch and the principal k- has Re(k- e^{-i theta}) < 0 by design, and a check where Re s > 0), and the star at 1.0118 against the stored 1.0118 root (reading, a noise estimate: expected below 1e-8).
- X1 (old D, `xcheck`, limit 14400 s, not done = fail) at the first refinement star with Im s > 1 - w and at the last star with Re s > 0 (one star if they coincide). The old D costs 40 / Re k- (principal) in radius, so it may
  not finish where Re s is just above 0; that is reported as "not verified".
- The answer to "where does s1 leave the physical sheet" is the bracket of the sign change of Re s between two accepted refinement stars (width 0.0003), with the Im s / (1 - w) and kappa (a, b) of each.
- Mutations: the refinement runs the frozen checks, whose mutation runs are part 3's. The new code has `noproj` (above) and the projected class of the box wrapper has `RAY_MUT=short|wrongpair` (frozen behavior, unchanged).

### The boxes, re-declared with the projected D (nothing counted yet)

- All geometry, planted zeros, the three runs per box (plain, `--mutate=misplant`, `--mutate=reverse`), B1/B2/B3, bars and mutations (`cb_off`, `w_off`) are part 2's. The job names carry the prefix `p_` (`p_s1_a1.0131_CB`,
  ...), the cache directory is `cache_ray2` (`cache_m_wrongpair_ray2` for B2), the D is `RayBoxProblem2`. `boxcheck --prefix=p_` reads them. The old `b_` jobs are the noisy attempt: kept, not read.
- **One geometry change, declared before any projected count**: the CB box of 1.0118 has its left edge at Re s = 1e-4 instead of 1e-6. The branch height Im s = 1 - w = 0.2961 lies inside the box, where the ray length is
  40 / rate ~ 3e4 at Re s = 1e-6 (infeasible) and ~ 3e3 at 1e-4 (65 s per D). The expected count stays 0 (the root has Re s = -2.89e-3, outside both). The CB boxes of 1.0150, 1.0137 and 1.0131 (left edges 1.1e-4 to 1.2e-4)
  and the W boxes (left edge 1e-4) already contain the branch height and are unchanged.
- **Limit**: each box command runs under `timeout 14400` (4 h); rc 124 is a box that did not finish: no count, B1/B3 FAIL as "not done", reported as given up. The mutation runs replay the cache of the plain run.
- **Order (one slot, nice 10, `lists/runH2.txt`)**: CB 1.0100, 1.0106, 1.0112 (cheap, Im s above the branch height), CB 1.0131, CB 1.0118, B2 (CB 1.0118 with `RAY_MUT=wrongpair`), CB 1.0137, CB 1.0150, then the
  W boxes 1.0100, 1.0118, 1.0131 (each three runs). The other slot runs `reroot` and the refinement track (`lists/runH1.txt`), then X1 of the refinement. Nothing starts a third process.
- The two sides of the event are the CB boxes of 1.0131 (Re s > 0, expected 1) and 1.0118 (Re s < 0, expected 0), and the W boxes of 1.0131, 1.0118, 1.0100. If the refinement shows the sign change inside
  [1.0118, 1.0131], boxes at its two bracketing stars are a further declaration (part 5), not part of this one.

### Acceptance, amended (everything not listed here stands from part 2)

| item | state before the runs |
|------|-----------------------|
| `proj_probe` | read: 2 of 4 criteria pass, 2 sub-criteria failed as written (above) |
| `ray2_equiv` and its `noproj` mutation | read: pass and fires |
| `reroot` control (noproj, 8 stars, bar 1e-9), its `read_shift` mutation, projected reading | pending |
| refinement track: F1-F8', K1, T1' at the anchor (reading), the 1.0118 star against the stored one | pending |
| X1 at the refinement stars chosen by the rule | pending |
| CB 1.0131 count 1, CB 1.0118 count 0, B2, the other CB boxes and the W boxes | pending |
| the end state: the star where s1 leaves the physical sheet, with box counts on both sides | pending (the track's bracket is [1.0118, 1.0131] until the refinement runs) |

## Declaration, part 5 (written 2026-12-02 11:50 PST; after the readings listed here; no q_ box has run)

### Readings since part 4 (from `logs/`, `runs/`)

| item | reading |
|------|---------|
| `reroot` control (`RAY2_MUT=noproj`, 8 stars, bar 1e-9) | 8 of 8 PASS, max abs diff 1.84e-13 (`logs/rr_noproj.log`) |
| `reroot` mutation `--mutate=read_shift` | 0 of 8 pass: fires (`logs/rr_noproj_shift.log`) |
| `reroot` projected (a reading) | 8 of 8 converge, max abs diff 1.48e-13 at 1.0100, 7.8e-16 at 1.0131 (`logs/rr_proj.log`) |
| CB boxes with the projected D, plain run | 1.0100 0, 1.0106 0, 1.0112 0, 1.0118 0 (left edge 1e-4), 1.0131 1, 1.0137 1, 1.0150 1; every plant PASS (+1.0000) |
| B2 (CB 1.0118, `RAY_MUT=wrongpair`, a reading) | count +3 (the correct D: 0), plant PASS |
| W 1.0100 (plain) | count 0, plant PASS |
| refinement 1.0128 (accepted, 3520 s) | s = +2.1020344e-04 + 0.31931485i, 1 - w = 0.316796, Im s/(1 - w) = 1.0079 |
| refinement 1.0125 (accepted) | s = -5.9659027e-05 + 0.32274851i, 1 - w = 0.310845, Im s/(1 - w) = 1.0383 |

1. The part 4 estimate that the stored 1.0131 root was affected by the noise was wrong: the projection moves no stored root by more than 1.5e-13. The noise
   of the frozen ray D lives at Im s >= 0.320 (box edges), not at the roots of the track. The F7 failure at 1.0131 (theta = 0.9 variant) is read again by
   the refinement's F7 with the projected D, which has the 1.0131 anchor.
2. Re s changes sign between alpha_0 = 1.0128 and 1.0125, at Im s above the branch height at both stars: the sign change is on the cut (Re s = 0,
   Im s >= 1 - w). Linear interpolation of Re s in alpha_0 puts it at 1.01257 (a reading, not a bracket). The refinement continues to 1.0118
   (class change at 1.0125, tail rule: 1.0122, 1.0119, 1.0118).

### Boxes at the refinement stars (declared before any count)

Part 4 said boxes at the two stars bracketing the sign change would be a further declaration. Here it is.

- **CB boxes** at the accepted refinement stars 1.0128, 1.0125, and 1.0122, 1.0119 when they exist. Not 1.0118: the stored root of the track gives the same box
  (the `reroot` reading above, 6e-16) and `p_s1_a1.0118_CB` is its count. Command: `BRANCH520_HISTORY=$R520/runs/real_track.json $PY compact_polar_branch520_proj.py boxes
  --tracks=$R520/runs/refine_track.json --prefix=q_ --out=<list>`; geometry, plant, expected count, the three runs (plain, `--mutate=misplant`, `--mutate=reverse`) by part 2's rule,
  unchanged. Names `q_s1_a<alpha>_CB[_m_...]`, cache directory `cache_ray2`, `timeout 14400`.
- The geometry as generated from the track so far (the list lines are kept in `lists/runH2.txt`):

| star | Re s box | Im s box | expected count | plant |
|------|----------|----------|----------------|-------|
| 1.0128 | [1.051017e-04, 6.696072e-04] | [0.307511, 0.327184], contains 1 - w = 0.316796 | 1 (root Re 2.102e-4 > x0) | 2.462281e-04 + 0.322266i |
| 1.0125 | [1.0e-04, 6.306103e-04] | [0.312448, 0.329616], above 1 - w = 0.310845 | 0 (root Re -5.97e-5 < 1e-4) | 1.584026e-04 + 0.325324i |

- **Left edge 1e-4** for the CB boxes of stars with Re s <= 0, as for 1.0118 in part 4 (the generated 1e-6 is infeasible when the box holds the branch height; for 1.0125 it
  does not, but the same rule is used for 1.0125, 1.0122 and 1.0119). `compact_polar_branch520_proj.py` therefore changed: `BOX_X0_FIX` has the keys 1.0118, 1.0125, 1.0122, 1.0119 (the replace
  happens only where the generated left edge is 1e-6). New sha256 of `compact_polar_branch520_proj.py`: `2a8e56d267a5ce1df69ad6c10661e0bc4746a0cf6286b7123f0907e8db48e1be` (part 4's value
  9144c589... covers every box already run: the keys added do not touch any `p_` job). `ray2` and `winding_proj` are unchanged.
- **What a count 0 at 1.0125 says**: no zero of the physical-sheet D with Re s >= 1e-4 in the box; it does not exclude a zero with 0 < Re s < 1e-4. A zero there would be ab < 1e-4 on the
  physical sheet at kappa = a + ib with Im s - (1 - w) = (b^2 - a^2) / 2 ~ 0.012: b ~ 0.15, so a < 7e-4. Not excluded by the box, and not excluded by anything else here either; reported as a limit of the box.
- **No new W boxes** at the refinement stars (the W boxes of part 4 stand: 1.0100, 1.0118, 1.0131). The `boxes` list also prints W jobs for 1.0128 and 1.0125; they are not run.
- **B2** stays the `p_` job (CB 1.0118, `wrongpair`). The `q_..._wrongpair` job in the list is not run.
- **Order**: after the `p_s1_a1.0118_W` runs on slot 2 (`lists/runH2.txt`, the q_ jobs inserted after `p_s1_a1.0118_W_m_reverse`, before `p_s1_a1.0131_W`); 1.0122 and 1.0119 boxes after the refinement finishes.

### X1 for the refinement

The old D (theta = 0, real axis) at 1.0128: Re k- principal ~ 3e-3 there (kappa = a + ib with ab = 2.1e-4, b^2 - a^2 = 2 (Im s - (1 - w)) = 4.8e-3: a ~ 3.0e-3, b ~ 0.069),
so R_s = 40 / 3e-3 ~ 1.3e4, about 4x the cost of the 1.0118 X1 evaluation (515 s each). X1 at 1.0128 (the first star past Im s = 1 - w and the last with Re s > 0: one star) runs under part 3's
`xcheck` with limit 14400 s after the refinement finishes. Not finished in the limit = "not verified" and a fail of that check, reported as such. X1 at 1.0125 cannot run (Re k- principal ~ 1e-4:
R_s ~ 4e5); the stored X1 results at 1.0118, 1.0112 and 1.0100 stand as the far side.

### Acceptance table of part 4, state now

| item | state |
|------|-------|
| `reroot` control, mutation, projected reading | PASS 8 of 8, fires 8 of 8, read |
| refinement: F1-F8', K1, T1', 1.0118 against stored | pending (2 of 5 stars accepted) |
| X1 at 1.0128 | pending |
| CB boxes p_ (7 of 7 plain read) | counts above; mutation replays and `boxcheck` pending |
| W boxes p_ | 1.0100 plain read; 1.0118 running; 1.0131 pending |
| q_ CB 1.0128, 1.0125 | pending |
| end state | the sign change of Re s is in [1.0125, 1.0128] at Im s above 1 - w; box counts on both sides pending |

## Declaration, part 6 (written 2026-12-02 12:41 PST; after the readings listed here; no q_ box of 1.0122/1.0119, no X1 of the refinement, no `report`/`kmin` of the refinement has run)

### Readings since part 5 (from `logs/`, `runs/`)

| item | reading |
|------|---------|
| refinement `track --anchor=1.0131 --end=1.0118` | rc 0; accepted 1.0131 (start), 1.0128, 1.0125, 1.0122, 1.0119, 1.0118; class decaying at the end; every F7 variant spread <= 5.2e-10 at 1.0122 to 1.0118 (`logs/refine_track.log`) |
| refinement 1.0118 against the stored 1.0118 root (reading) | 4.5e-16 (`scripts/kappa_table.py`) |
| q_ CB 1.0128 (plain) | count +1.0000, expected 1, plant PASS; misplant and reverse runs rc 1 |
| q_ CB 1.0125 (plain) | count 0, expected 0, plant PASS; misplant and reverse runs rc 1 |

Not read yet: `report`, `kmin`, X1, `boxcheck`.  The sign change of Re s is between 1.0128 (+2.10e-4) and 1.0125 (-5.97e-5), both with Im s above 1 - w; 1.0122, 1.0119 and 1.0118 stay on the other side (Re s -8.75e-4, -2.29e-3, -2.89e-3).
`scripts/kappa_table.py` (reads files only) prints the star table with kappa = a + i b.

### Jobs declared here (scripts unchanged: sha256 of `proj.py` 2a8e56d2..., `ray2.py` f0abd082..., `winding_proj.py` 1b8fbe94... as in part 5)

- **q_ CB 1.0122 and 1.0119**, geometry as generated by part 5's command (left edge 1e-4 by part 5's rule), plain + `--mutate=misplant` + `--mutate=reverse`, same checks and bars as part 2, run on slot 2 after
  `p_s1_a1.0131_W` and its mutations (`lists/runH2.txt`, lines appended):

| star | Re s box | Im s box | expected count | plant |
|------|----------|----------|----------------|-------|
| 1.0122 | [1.0e-04, 1.751270e-03] | [0.316572, 0.332014] | 0 (root Re -8.75e-4 < 1e-4) | 4.385674e-04 + 0.328153i |
| 1.0119 | [1.0e-04, 4.572779e-03] | [0.320059, 0.334505] | 0 (root Re -2.29e-3 < 1e-4) | 1.143945e-03 + 0.330893i |

  The same limit as 1.0125 holds: count 0 excludes a zero with Re s >= 1e-4 only.
- **`report`** and **`kmin`** on `runs/refine_track.json` (`report --tracks=...`, `kmin --tracks=... --out=runs/kmin_refine.json`, with the ray lengths): F1-F8' as in part 3, F7 with the projected D, spread bar 1e-8; K1 as part 3
  (a check where Re s > 0; a reading where Re s < 0, where the root is on the continued branch and Re(k- e^{-i theta}) < 0 by design); T1' at the 1.0131 anchor is a reading (part 5). Slot 2, after the q_ boxes.
- **X1 at 1.0128** (first star with Im s > 1 - w and the last with Re s > 0): `xcheck --stars=1.0128 --track520=$R520/runs/refine_track.json --limit=14400 --out=$R520/runs/xcheck_1.0128.json`, slot 1, now,
  detached (unit `nm-i520-x1`). Bars as part 3 (|ray - old| <= 1e-8, |D_0(s0)| / |D_0(s0 + 1e-3)| <= 1e-2, |old - s0| <= 1e-8, |D| and last-step bars). Not finished in 14400 s = NOT DONE = FAIL,
  reported as "not verified". Its mutation readings (`--read=runs/xcheck_1.0128.json --mutate=x1_shift` and `x1_ref`) run only if it finishes; if it does not, the mutations of part 3 stand.
- The star table of the closing post is `scripts/kappa_table.py --md` as it prints now; the physical-sheet statement rests on the box counts and X1, not on kappa.

### Acceptance table of part 4, state now

| item | state |
|------|-------|
| `reroot` control, mutation, projected reading | PASS 8 of 8, fires 8 of 8, read |
| refinement track | done, 6 stars accepted; `report`, `kmin` pending |
| X1 at 1.0128 | launched |
| CB boxes p_ (7 of 7 plain read), q_ 1.0128 and 1.0125 | counts above; `boxcheck` pending |
| q_ CB 1.0122, 1.0119 | queued |
| W boxes p_ | 1.0100 and 1.0118 count 0 (plant PASS); 1.0131 running |

## Part 7 (written 2026-12-02 13:15 PST; results; no check, bar, box or expected count was added or changed here)

The last box run (q_ CB 1.0119) ended 13:13.  `boxcheck` was then read: the frozen script's own B1/B3 checks and expected counts (parts 2 and 5), `scripts/boxcheck_q.py` only selects the four q_ CB jobs
that parts 5 and 6 declared to run (q_ W, q_ 1.0118 CB and the q_ wrongpair were declared not run).  `scripts/record520.sh` collates every output below from the files into
`phase2/nonradial/compact_polar_branch520_output.txt` (the output of record).

| item | result |
|------|--------|
| planted P12 (12 checks) | PASS 12 of 12 |
| frozen-D track 1.0175 .. 1.0100 (16 checks) | 14 of 16: FAIL F7 at 1.0131 (6.21e-06, unprojected noise, theta 0.9 variant), FAIL NP-scan (grid edge at 1.0137, 1.0118, 1.0112) |
| refinement track 1.0131 .. 1.0118, projected D (14 checks) | 13 of 14: FAIL NP-scan at 1.0128 (1.53e-08 against 1e-08) |
| reroot of the frozen track | PASS 8 of 8 (max 1.84e-13 unprojected, 1.48e-13 projected); `read_shift` mutation fires 8 of 8 |
| K1, refinement | 2 of 6 (pass 1.0131, 1.0128; reading at Re s < 0: Re(k- e^(-i theta)) = -0.087 .. -0.138); `k_sign` mutation fires at 1.0128 |
| K1, frozen track | 4 of 8 (same reading at Re s < 0) |
| X1 (old D at the ray root) | PASS 1.0300, 1.0225, 1.0175, 1.0150, 1.0137, 1.0131, 1.0128; FAIL 1.0118, 1.0112, 1.0100 (old D has no zero); 1.0125 not run (R_s about 4e5); `x1_shift` and `x1_ref` fire |
| boxes p_ (7 CB, 3 W), plain | PASS 10 of 10; `cb_off` leaves 3 of 10, `w_off` leaves 7 of 10; B2 (wrongpair) reading +3 |
| boxes q_ CB 1.0128, 1.0125, 1.0122, 1.0119, plain | PASS 4 of 4, counts 1, 0, 0, 0; `cb_off` leaves 0 of 4 |

Failures, kept as results: the F7 and NP-scan fails of the frozen track and the NP-scan fail at 1.0128 are not loosened; the K1 fails at Re s < 0 are readings by part 5's declaration (the root is on the continued
branch); the noise-probe sub-criteria "Im 0.3200 unchanged to 1e-8" (measured 1.26e-03) and "complex D agreement across nsc 60 and theta 0.3" (a normalization phase) failed as written (part 4).
Limits: count 0 in a CB box excludes a physical-sheet zero with Re s >= 1e-4 only; the crossing of Re s = 0 is bracketed in alpha_0 in [1.0125, 1.0128] (width 3e-4).
