# I550-rpi5: c03 and c04 on a third alpha_0 = 1.30 background (#501's and #6's solvers), l = 3

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/550
Code: branch `wip/i550-background3` of negative-mass (base 0e23c7f), `phase2/nonradial/indep_ell3_550*`; run from the worktree
`~/Source/negative-mass-i550` only. Status word for everything below: *numerical evidence*.

This README is written before any run of record. The design runs are listed at the end (`dev/` holds the ones that were saved); they set
no bar except where the list says a bar was fixed after one.

## Question

c03 = 3.05e-08 + 0.387770 i and c04 = 2.42e-09 + 0.512637 i (#548, #549) were located on the snapshot star (tol 1e-8, R = 72.43) and,
for #501's solver, on #533's own star. Their Re s is 1e-8 and 1e-9. This task builds a third background, neither the snapshot nor #533's
star, and asks whether Re s of c03 keeps its sign and its size, and whether Re s of c04 has one sign, on all of them.

## Backgrounds

| name | what | R | used by |
|---|---|---|---|
| snap | `I6-mac/stars/snap/star_a1.3000.npz`, tol 1e-8 | 72.43 | #501's cells (`--bgfile`) |
| S6 | `compact_polar.make_star('a1.3000', 1e-10)`, #6's tol 1e-10 re-solve of the snapshot (what #549 ran) | 72.43 | #6's solver, `--bg snap` |
| own130 | #533's own star, `I533-rpi5/data/real/own130.npz` (#529's solver, scipy `solve_bvp`) | 72.43 | #501's cells |
| new80 | this task: #541's binary128 multi-domain Chebyshev-Lobatto collocation (`indep_bg541`, unchanged), `indep_ell3_550_bg.py` | 80 | both solvers |
| new100 | the same at R = 100, for #6's variant `R x1.25` | 100 | #6's solver |

The new star: Q = -8 pi, Lam = 10240, Mu = Lam^2 / 4.8 (the phantom constants of #501), left boundary the order-4 central series at
r0 = 1e-3, right boundary `true2` (u = -k + c1/R + c2/R^2), panels of width 0.25 with p = 16 nodes (hp 0.25, p 16), the lapse closure
nu(r0) = 2 ln alpha_c with alpha_c = 1.30 by an outer secant on omega, as the snapshot and #529's star are closed. The file is an OwnBG
file (x, y, y', par, meta) with an added key `p = [omega]`; #501 reads it with `--bgfile` (`SnapBG`), #6 through `FileStar`
(`indep_ell3_550_lib.py`: bg(r) = (exp(nu/2), 1/sqrt(1 - 2m/r), exp(psi), u) from the cubic Hermite spline of the stored nodes, the
formulas of `background.Star.bg`). #6's integrator, determinant, variants and secant are untouched; only `compact_polar.make_star` is
replaced, and `indep_ell3_550_run.py` runs #549's `vcell`, `eval`, `noise` scripts unchanged with `indep_ell3_549_lib` replaced.

## What the checks share (AGENTS.md: independent checks)

* new80 and #533's own star share the generated ODEs (`indep_polar501_bg.rhs_psi`, `indep_bg541`'s equations were checked against them
  by P2) and the constants; they differ in discretization (collocation vs `solve_bvp`), precision (binary128 vs double), tail form
  (`true2` vs `true1`/yukawa), R (80 vs 72.43) and the left series. The snapshot shares the model.
* #501's and #6's perturbation codes share nothing; both read the same stars and the same model. #6 never sees snap: it sees S6.
* The reproduction checks (R1, R1') use the same code and data as #548 and #549; they show the path is unchanged, not that it is right.

## Error bars (what a number is)

Every spread below is a spread over a choice (background, grid, variant, start). None is an estimator range of a fit and none is an
enclosure. Re s of c03 and c04 is far less sensitive to the background than Im s: Q (1 + 1e-6) moves Re s of c03 by 2e-12 and Im s by
2.2e-7 (development cell), so a bar of Re s / 3 (1.0e-8 for c03, 8e-10 for c04) cannot be fired by a data mutation of a plausible size.
The S3, S4 mutations are therefore evaluator mutations (`--mutate` of `indep_ell3_550_record.py`); A4 shows separately that the cells do
see a background change.

## Starts and cells

* C03S = 3.053872822979e-08+3.877696002731e-01j, C04S = 2.424469434673e-09+5.126371315003e-01j (#548's `needle` starts, used by its cells).
* C03 = 3.053868421787564e-08+0.3877696008367554j, #549's start; C04 = 2.4244850154455852e-09+0.5126371321042369j (#549's c04 root).
* Offset A = C03 + 1e-8 i = 3.053868421787564e-08+0.3877696108367554j; offset B = C03 + (-1e-8 - 1e-8 i) =
  2.053868421787564e-08+0.3877695908367554j (plain floats, computed once with Python).
* #501 cell = `indep_ell3_544.py --ell 3 --L L --N N --tail true1 --starts START --bgfile F`; converged = its last |ds| < 1e-9
  (its own rule). Grids (L, N) = (50, 451), (60, 541). #548's stored (50, 451) cells on snap (`I548-rpi5/logs/c/L50_N451_true1_c0{3,4}.log`)
  are the reference of R1; #548 has no (60, 541) cell, so that grid has no reference.
* #6 cell = `indep_ell3_549_vcell.py` at rtol 1e-12, secant tol 1e-14, nmax 20 (15 and step0 1e-11 for c04), the 8 variants of #548's
  `VAR_LIST`; V (#512/#549): every variant |D| <= BAR_D = 1e-8 and max |s_v - s_base| < Re s_base / 10; the last step <= 1e-10 is reported.

## Checks (id, what, bar, mutation that must fire it)

Every check prints `ok`/`PASS` or `FAIL` and exits 1 on FAIL. A mutated run is expected to exit 1; the record counts a mutation that
passes as MISSED, and exits non-zero.

### Build of the new star (`indep_ell3_550_bg.py`; log group `p`)

| id | check | bar | `--mutate=` (must FAIL) |
|---|---|---|---|
| P1 | planted truth with the phantom constants: collocation solves a system whose solution Y* is analytic, error at nodes and of the dense Hermite spline (`--mode mms`) | 1e-14 nodes, 1e-13 dense | `nosrc` `hscale` `bcl` `double` `qrel` `lam` |
| P2 | generated ODEs against `indep_polar501_bg.rhs_psi`, binary128 (`--mode rhs`) | 1e-24 | `q` `w` `lam` `mu` |
| C1 | base star against hp/2 and against p + 8: max over (Y on r <= 72, omega, M_ext) (`--mode conv`) | 1e-12 | `coarse` |
| C2 | base star against R x 1.25 (R = 100): the same max, r <= 72 | 1e-9 | `tail` `coarse` |
| E2 | stored Hermite midpoint error of the file (`--mode herm`) | 1e-12 | `dx` (file built with spacing x 40) |
| B0 | `indep_polar501_bgcheck.py --case=t10` (`I501_SNAP` = the file): #501's ODE residual of the file | 1e-5 | `bgq` `bglam` |

### New against the snapshot, #529's star (log group `d`; `indep_ownbg533.py diff`, record script)

| id | check | bar | mutation (must FAIL) |
|---|---|---|---|
| B1 | new80 against snap at (L, N) = (60, 541) and (50, 451): max abs(du)/max abs(u), abs(dM), abs(domega). #533 measured 3.5e-8, 4.9e-8, 2e-10 for own130 | 7e-8, 1e-7, 4e-10 (2 x #533's) | builds `alpha` (alpha_c (1 + 1e-6)), `qeps` (Q (1 + 1e-6)) |
| B2 | build log's omega, M against #529's printed own star (`indep_star529_output.txt`, omega 0.432827121097, M -6.501539941048) | abs(domega) 1e-10, abs(dM) 1e-9 | builds `nu0` (closure at nu(0): M moves 4.7e-9), `alpha`, `qeps` |

Also printed, no bar: new80 against own130 (DIFF), and omega, M of the build. If B1 or B2 fails, the difference is stated and is the result.

### Wrapper of the star into #6 (log group `v`, `indep_ell3_550_wrap.py`)

| id | check | bar | mutation |
|---|---|---|---|
| W1 | #6's tol 1e-10 star written as a background file and read through `FileStar`: max relative abs(bg_file - star.bg) of (alpha, a, phi, u) on 4001 points | 1e-12 | `wal` (alpha = exp(nu)), `wu` (u -> -u), `wm` (m x (1 + 1e-6)) |
| W2 | D(C03) wrapped against native at rtol 1e-12 (one scatter of #6's abs(D) there is 2e-9) | 5e-9 | the same three |

### #501's cells and #6's roots (log groups `c`, `v`; evaluated by `indep_ell3_550_record.py`)

| id | check | bar | mutation (`--mutate` of the record script) |
|---|---|---|---|
| R1 | #501, snap (50, 451), c03 and c04: complex distance to #548's stored s | 1e-13 | `r1shift` (reference + 1e-12) |
| R1' | #6, `--bg snap`, v:base root of c03 and c04 against #549's `VB.json`, `C4V.json` | 1e-13 | the roots of the `--bg new` runs against the same references (must exceed it) |
| S3 | c03: (a) #501: all 6 cells converged, Re s > 0, and at each grid max - min of Re s over snap, own130, new80 < Re s(snap) / 3; (b) #6: Re s of the v:base root > 0 on S6 and new80 and abs(difference) < Re s(S6) / 3 | as stated | `sign3` (Re s of every new80 value of c03 negated), `spread3` (+2e-8 on it) |
| S4 | c04: the sign of Re s is the same on all backgrounds, in (a) #501's 6 cells (all converged) and (b) #6's two roots; else "not resolved" is the result | the sign | `sign4` (Re s of every new80 value of c04 negated) |
| A4 | c03, (50, 451): the complex shifts of the `qeps` and `alpha` builds from snap are each >= 10 x the shift of new80 | 10 x | `a4id` (new80 in place of both) |
| VN | c03 on new80, #6, 8 variants from C03: V | V | `Vmut`: `--mutate ell`, v:base, nmax 6: |D| > 1e-8 or not converged |
| C4VN | c04 on new80, #6, 8 variants from C04: V | V | `C4Vmut`, as Vmut from C04 |
| VR | VB repeated from offsets A and B on snap(S6) and new80 (4 runs): V on each, and start independence abs(s_v(offset) - s_v(C03 start)) per variant (reference: #549's `VB.json` for S6, `VN.json` for new80) | V; 1e-12 | `vrshift` (offset roots + 1e-11) |
| FL | noise floor of abs(D) of the 7 variants other than v:base on S6 and new80, rtol 1e-12, #549's estimator (21 points of spacing 1e-14 centred on the variant's own root, `noise.py`), the planted controls of #549's estimator run first (Q1) | floor <= BAR_D / 3 = 3.3e-9 (#549's rule for "resolvable") | v:base at rtol 1e-10 on new80 (floor 1.07e-8 on S6, #549) |
| Q1 | `indep_ell3_549_noise.py --planted` | PASS | `--mutate nolin`, `--mutate double` (must FAIL) |

The 7 variants: `v:rtol 1e-12` `v:phi_cut 1e-12` `v:R x1.25` `v:r0 = 3e-3` `zerilli x2` `zerilli x4` `zerilli x8`. The centre of each floor segment is
that variant's root: on S6 from #549's `VB.json`, on new80 from `VN.json` (`scripts/make_fl_jobs.py` writes `jobs_FL_e.txt` and
`jobs_FL_n.txt` from them, as plain floats). `v:rtol 1e-12` and `v:base` are the same problem at rtol 1e-12; both are run. On new80
`v:base` is run too (8 floors; on S6 #549 measured it, 1.92e-9), so FL reads 7 + 8 = 15 floors.

Reported without a bar: Re s, Im s of every cell and root; the spread over backgrounds relative to Re s; the sensitivity d(Im s)/d(M_ext)
of each solver between snap (S6) and new80; #548's SIGN rule for c04 in its declared form (10 S(60) against Re s, S(60) the largest complex
distance between the (60, .) cells over the three backgrounds), which is expected to fail again; the same sign test in terms of Re s alone.

## Predictions (written before the runs; reported as hit or missed, none is an acceptance)

* B1: du 3.5e-8, dM 4.95e-8 (new - snap), domega 2.0e-10. new80 within 3e-10 of own130 in du.
* #501, new80 - snap (50, 451): Re s <= 1e-13 (c03: -1e-14), Im s +6e-10 (3e-10 to 1.2e-9) for both c03 and c04. Spread of Re s over backgrounds
  ~1e-12 for c03, <= 1e-13 for c04; S3 and S4 pass.
* #6, new80 - S6, c03 v:base: Im s +2.9e-12 (1e-12 to 1e-11), Re s <= 1e-13.
* d(Im s)/d(M_ext) = 1.2e-2 for both solvers (agree within 30 %).
* VN 8 of 8 within the |D| bar; v:base floor 1.9e-9; the floors of the other variants are not predicted (`R x1.25` may exceed the bar).
* #548's SIGN for c04 in its declared form fails again.

## Compute, runs

At most 2 processes, `nice -n 10`, one BLAS thread. Gate: no job starts once the `[Ns]` times of `logs/*/*.log` and `dev/*.log` sum to
21600 s (`scripts/run_stage.sh`); `dev/unlogged_estimate.log` enters the 2 h of unlogged development at its upper bound. Estimated: builds
6 x (minutes), cells 14 x 30-60 s, #6 about 1 h. Stages: `jobs_0.txt` (builds) -> `jobs_1.txt` (checks, cells, #6 cells) ->
`jobs_FL_e.txt`, `jobs_FL_n.txt` (written from `VN.json`), by `scripts/chain.sh`, detached (`systemd-run --user`). A job whose log exists is skipped. Exit
codes are in `logs/exits.txt`; an expected-FAIL mutation exits 1.

Layout: `data/bg/` (new80, new100, star6), `data/bgmut/` (mutated builds), `data/v/` (#6's JSON and JSONL), `logs/<group>/<tag>.log`,
`scripts/`, `dev/`.

## Design runs (before this README; none is a run of record)

* Builds at R = 80/100, hp 0.5 and 0.25, p 16: omega 0.4328271210967118, M -6.501539941047446, 55001 nodes, Hermite midpoint error 1.0e-13.
* A first build closed the lapse at nu(0); its M differed from #529's star by 4.7e-9. The closure was changed to nu(r0) (the mutation
  `nu0` is the first version).
* P1 at hp 0.5 failed; hp is 0.25. The `double` mutation of P1 was marginal; the nodes bar was set to 1e-14. `nosrc` and `lam` raised
  an uncaught exception (no solution near the planted one); they are caught and reported as FAIL.
* C2: first on r <= 72 with bar 1e-10 the unmutated build gave 2.68e-10, the `true2` tail truncation at R = 80 near r = 72, not a build
  error. On r <= 60 with bar 1e-12 it passed but `tail` did not fire there. **The bar 1e-9 on r <= 72 was fixed after these runs**: the
  unmutated value is 2.7 x below it and `tail` is 66 x above it (6.6e-8). `coarse` at hp 4, p 6 gave a singular matrix; it is hp 1, p 8.
* Cells (dev/cell_*.log): c03 on new80 (50, 451): s = 3.053871859136e-08 +0.3877696008410 i; c04: 2.424481256154e-09 +0.5126371322507 i;
  c03 on a Q (1 + 1e-6) build: Re s 3.054088593827e-08, Im s 0.3877698212206; c03 on snap reproduces #548's cell.
* #6 on new80: D(C03) = -4.07e-9 + 4.5e-7 i (root shift 2.9e-12 in Im s). Wrapper dev: W1 and W2 clean 0 and 0; `wal` 0.30 and 8.9e-3;
  `wu` 2.0 and 5.2e-2; `wm` 1.4e-7 and 5.6e-3 (dev/wrap_*.log).
* `dev/chaintest/`: the stage runner on four jobs (E2 on the dev build and on the `dx` build, B0 with and without `bgq`): exits 0, 1, 0, 1
  and B0 residuals 6e-12, 3e-13, 8e-13, 3e-11 (bar 1e-5); `dx` Hermite error 9.6e-8. The record script's parsers were run on dev output
  (one DIFF line, three CELL lines) and a regex fixed.
* The record script `indep_ell3_550_record.py` was run on a fake raw tree (invented logs and roots, the stored #548 and #549 references; kept
  outside the raw folder): the clean run passes 23 of 23 checks and 31 of 31 mutation rows, and its six `--mutate` runs each fire their
  check. It found two parser bugs (a DIFF pattern without `re.M`; the #529 reference read from the alpha 1.1 block) and one coupling (A4 read
  the mutated new80 values), all fixed before any run of record.
* Sensitivity found in development: Q (1 + 1e-6) moves Re s of c03 by 2e-12; alpha_c (1 + 1e-6) by 3.8e-13.

## Added after the runs of record (not pre-registered; written 2026-12-04 before the added jobs ran)

The registered FL mutation (`v:base` on new80 at rtol 1e-10) MISSED: its floor is 1.79e-10, below the bar 3.33e-9. The runs of record are
unchanged and the MISSED row stays in the record. To see whether FL can fire on new80 at all, two added jobs: the same 21 points
(`data/fl/pts_mut_new.txt`) evaluated at rtol 1e-8 and 1e-9, then fitted. They set no bar and change none; the record prints their floors
as "added control" next to the registered row and does not count them in the mutation rows. If neither exceeds 3.33e-9, FL has no
mutation that fires on new80 in this task, and the closing comment says so.
Jobs: `scripts/jobs_FLadd_e.txt`, `scripts/jobs_FLadd_n.txt`, launched by `scripts/chain_add.sh`; logs in `logs/fl/FL{e,n}_add_new_r{8,9}.log`.

Second added control (same section, written before the job ran): the registered FL mutation on S6 instead of new80. `v:base` of S6 at rtol 1e-10,
21 points centred on #549's `VB.json` v:base root (`data/fl/pts_snap_base.txt`), evaluated through this task's runner (`--bg snap`) and fitted.
#549 measured 1.07e-8 on its own points (`N_r10`); a floor above 3.33e-9 here shows FL can fail through this code path. Jobs
`FLe_add_snap_r10`, `FLn_add_snap_r10` (`scripts/jobs_FLadd2_{e,n}.txt`, `scripts/chain_add2.sh`). Result of the first control, read before this one:
new80 floors 6.6e-10 at rtol 1e-8 and 3.6e-10 at 1e-9, both below the bar (no firing mutation on new80).

## Outcome (written 2026-12-04, after the runs of record; the record is `record/record_final.txt`)

B, S3, S4 pass. c03 Re s +3.0539e-8 on snap, own130 and new80 (spread 4.8e-14 and 7.8e-14 per grid, bar 1.02e-8); c04 Re s positive on 8 of 8
values (+2.4245e-9 to +2.4248e-9). 21 of 23 checks pass and 30 of 31 mutation rows fire. Failed: VR B on both stars (7 of 8 roots: `v:phi_cut`
cycles at |D| 5.8e-3 to 6.3e-3 from offset B, cause open). Missed: the registered FL mutation (new80's floor is 1.8e-10 at rtol 1e-10, 3.6e-10 at
1e-9, 6.6e-10 at 1e-8; S6's is 1.04e-8). The prediction of the `v:base` floor on new80 (1.9e-9) missed (2.4e-10). The Re s spread prediction for c04
was first scored over backgrounds and both grids and missed; it is scored per grid in the record and both numbers are printed. Compute 13104 s of
21600 s (5904 s from logs, 7200 s the unlogged estimate).
