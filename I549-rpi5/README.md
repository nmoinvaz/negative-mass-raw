# I549-rpi5: #6's |D| at c03 (noise floor, variant roots) and along c04 (profile), alpha_0 = 1.30, l = 3

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/549
Code: branch `wip/i549-c03` of negative-mass (base 1a73fcb), `phase2/nonradial/indep_ell3_549*`; run from the worktree
`~/Source/negative-mass-i549` only. Status word for everything below: *numerical evidence*.

This README is written before any run of record. The design runs are in `dev/` and are listed at the end; they set no bar, and no
point of record is a point of `dev/` (the c03 segments are offset by half a step; the c04 stages other than the shared centre use other
offsets).

## Question

#548 left two things. c03 = 3.05e-08 + 0.3877696 i: #501's solver finds it stable, #6's needle polish converges to a root and 4 of its 8
variant roots miss #512's |D| bar (1.3e-8 to 2.1e-8 against 1e-8). c04 = 2.42e-09 + 0.5126371 i: #6's solver does not find it on either
route. Work item 1: the noise floor of #6's |D| at Im s = 0.3878, and whether a tighter secant tolerance brings the four variant roots under
the bar. Work item 2: #6's |D| profile along Re s and Im s through c04, finer than #548's 4e-7 scan, at rtol 1e-12.

## What is run

Everything is #6's own solver (`polar_solver.PolarProblem` on `compact_polar.make_star("a1.3000", 1e-10)`, DOP853, #512's variants and
bars) on the snapshot star `needle/stars/snap/star_a1.3000.npz`, a copy of `I6-mac/stars/snap/star_a1.3000.npz` (sha256 checked at every
start, `indep_ell3_549_lib.py`). #6's and #548's scripts are imported unchanged. #501's solver is not used. The star, the equations and the
integrator are #6's throughout, so nothing here is independent of #6; the planted controls and the mutations are what make the checks able
to fail. The cell's rtol is set by assigning `compact_polar.RTOL` before a problem is built (how `compact_polar_track502.new_problem`
takes its default); the variant `v:rtol 1e-12` keeps its own.

| script | does |
|---|---|
| `indep_ell3_549_lib.py` | star check, problem builder, the two start values (C03 = #548's needle root, C04 = #548's start) |
| `indep_ell3_549_eval.py` | #6's D at the points of a file, JSONL, resumable; `--rtol`, `--variant`, `--mutate ell` |
| `indep_ell3_549_noise.py` | noise estimator, its planted controls, the segment writer, slope check N1 |
| `indep_ell3_549_profile.py` | stage points, profile finder, its planted controls |
| `indep_ell3_549_vcell.py` | the 8 variants' secant roots at one cell and the V bars |
| `indep_ell3_549_repro.py` | check R |

The job files are `scripts/jobs_A.txt` (c03 and the controls) and `scripts/jobs_B.txt` (c04), run by `scripts/run_stage.sh` as two detached
units. `profile.py analyze` writes `result.json` (zG = zfit(G)), which Z reads (`vcell.py --start-json`); N4's segment is centred on
Z's root (`noise.py --pts --centre-vcell`).

## Definitions

* **#512's bars** (`compact_polar_track502`): BAR_D = 1e-8 for |D| at an accepted root, BAR_STEP = 1e-10 for its last secant step.
  V adds: max |s_v - s_base| over the 8 variants < Re s_base / 10 (3.05e-9 at c03).
* **Variants:** the 8 of #548's `T.VAR_LIST`: `v:base`, `v:rtol 1e-12`, `v:phi_cut 1e-12`, `v:R x1.25`, `v:r0 = 3e-3`, `zerilli x2`,
  `zerilli x4`, `zerilli x8`. At the cell with rtol 1e-12, `v:base` and `v:rtol 1e-12` are the same problem; both are run.
* **Secant** (`indep_ell3_549_vcell.py`): #366's loop with `tol` and the first step as arguments, z0 = s0, z1 = s0 (1 + 1e-6) (or
  s0 + step0), `nmax` iterations, the last iterate and its |D| are the root (as #512's `find_root`). #548 used tol 1e-14, nmax 40; the
  cells here use nmax 20 to cap the compute, and the tol written below.
* **Noise floor** (`indep_ell3_549_noise.py`): on 21 points s_k = c + 1j H (k + 1/2), H = 1e-14, k = -10..10, fit D_k = a + b (s_k - mean s)
  by complex least squares; sigma_re, sigma_im = sqrt(SSR_component / (n - 2)); floor = sqrt(sigma_re^2 + sigma_im^2). It is what one
  evaluation of |D| at a root scatters by, the segment being far shorter than any structure of D (D' 1.6e5 gives 3e-8 across it).
  The bar is resolvable at an rtol when floor <= BAR_D / 3.
* **Profile** (`indep_ell3_549_profile.py`): four stages on both axes through a centre, 41 points each (k = -10..10, centre shared):
  W centre C04, h 4e-8; N centre C04, h 2e-10; F centre pick(N), h 1e-11; G centre pick(F), h 1e-12. pick(X) is the zero of the complex-linear
  fit D = a + b (s - c) to all of stage X when it lies within 10 h sqrt(2) of that stage's centre, else the stage's smallest-|D| point.
  S (the surroundings) = median |D| over the stage-W points other than the centre. **Found** iff min |D| over stages N, F, G <= 0.01 S.
  The profile is rtol 1e-12, `v:base`.
* **Growing** (#548's `classify`): every one of the 8 variant roots has Re s > 0.

## Checks

Every check has an input that is broken once on purpose, with the `--mutate` that does it; the mutation must make the check FAIL. A
mutation that does not fire is reported as a failed check. A check that fails is a result.

* **C1, noise estimator on planted data** (`noise.py --planted`): zero noise, and sigma (re, im) = (1e-10, 1e-8), n = 21, 20 seeds.
  Bar: zero noise gives floor < 1e-12 and the slope within 1e-6 relative of the planted one; with noise, the median over seeds of
  recovered/planted lies in [0.6, 1.5] for sigma_re, sigma_im and floor. Mutations: `--mutate nolin` (slope term dropped; the zero-noise
  control must FAIL), `--mutate double` (data noise doubled; the noise control must FAIL).
* **C2, profile finder on planted data** (`profile.py planted`): a needle A (s - z)/(s - q), A = 3e-3, z = C04 + (2e-10 - 4e-10 i),
  abs(z - q) = 1e-8, noise (3e-10, 3e-8), 5 seeds; a no-root (the same needle 1e-6 away, 5 seeds) and a plateau. Bar: needle found 5/5
  and max abs(zfit(G) - z) <= 1e-11; no root found 0/5 and not found on the plateau. Mutations: `--mutate shift` (needle moved 1e-6 out;
  the needle control must FAIL), `--mutate inject` (a zero planted at C04 + 3e-10 i in the no-root control; it must FAIL).
* **R, reproduction** (`repro.py`): #6's abs(D) at #548's 8 stored c03 variant roots (`I548-rpi5/needle/out/c03.json`, `rec.variants`),
  recomputed at #548's rtol 1e-10. Bar: abs(abs(D)_now - abs(D)_stored) <= 1e-9 for all 8. Mutations: `--mutate ell` (l = 4) and
  `--mutate shift` (s + 1e-12); both must FAIL.
* **N1, segment slope**: the slope b of each c03 segment against the slope b_ref fitted to #548's stored evals within 2e-8 of the root
  (`c03.json`, `evals`). Bar: abs(b - b_ref) <= 4 sigma_b + 0.05 abs(b_ref), applied when that tolerance is at most abs(b_ref)/2 (else the
  line says `not informative`). Mutation: `noise.py --n1 --mutate nolin` on the rtol 1e-12 segment must FAIL.
* **N, noise floor of #6's abs(D) at c03** at rtol 1e-10, 1e-12, 1e-13: three segments of record (`noise.py`). Reported: sigma_re, sigma_im,
  floor, floor/BAR_D, resolvable (floor <= BAR_D/3). The estimator is covered by C1, the segments by N1.
* **V, variant roots at a cell** (`vcell.py`): all abs(D) <= 1e-8 and spread < Re s_base/10 (#512's bars, Definitions). Mutation:
  `vcell.py --mutate ell --only v:base --nmax 6` must FAIL.
* **P, profile of c04** (`profile.py`, stages W, N, F, G at rtol 1e-12, `v:base`): found iff min abs(D) over N, F, G <= 0.01 S; found and
  none are both results. Mutation: the l = 4 chain (`eval.py --mutate ell`, rtol 1e-10, all four stages through the same `profile.py pts`)
  must give none.
* **Z, secant polish at c04** from zfit(G) (`vcell.py --cell Z --only v:base --rtol 1e-12 --tol 1e-14 --nmax 20 --step0 1e-11`). Bar:
  abs(D) <= 1e-8, last step <= 1e-10, abs(s - C04) <= 1e-8. Mutation: `vcell.py --mutate ell` from the same start must FAIL.
* **N4, noise floor at the Z root**, rtol 1e-12, 21 points (`noise.py --pts --centre`). Reported as N; covered by C1.
* **C4V (conditional)**: the 8 variant roots of c04 from the Z root, rtol 1e-12, tol 1e-14, nmax 15, step0 1e-11. Run only if Z meets its
  bars and the logged compute is below 9000 s. Bar: V's, with spread < Re s_base/10. Mutation: as Z.

V cells, in this order: **VA** rtol 1e-10, tol 1e-16, nmax 20 (#548's rtol and a tighter tol: the issue's question). **VB** rtol 1e-12,
tol 1e-14, nmax 20. **VC** rtol 1e-13, tol 1e-14, nmax 20: run only if VB fails V. The start is C03 = 3.053868421787564e-08 +
0.3877696008367554 i, as #548's variant runs. A cell that does not meet V is reported with its |D| per variant and the floor of N.
Acceptance V is the issue's: all 8 variant roots of a cell meet the |D| bar with spread below Re s/10; if no cell does, the miss is
reported with the floor. Acceptance P is the issue's: a minimum with |D| at least 100 times below its surroundings, or none.

## Predictions (written from the design runs, before any run of record)

* N: floor about 1.2e-8 at rtol 1e-10 (the bar), 2.3e-9 at rtol 1e-12; rtol 1e-13 not known. The noise sits in Im D (sigma_re about 1e-10).
* V: VA fails (tol cannot go under the floor: each last iterate is a draw from sigma about 1e-8, so about 3 of 8 miss); VB passes.
* P: found, at stage G, near C04 + (-3e-11 + 6.2e-10 i); #548's route failed at c04 because the secant's first step (5e-7) is 50 times the
  needle's width (about 1e-8), not because there is no root.

## Compute and process

At most 2 processes, `nice 10`, one BLAS thread each, started detached with `systemd-run --user --unit=nm-i549-<name>`, logs never
overwritten (`scripts/run_job.sh`), no stop on memory. The task stops at 14400 s of summed `[Ns]` times of the logs (`scripts/run_stage.sh`
gate). The time per D is about 4.5 s at rtol 1e-10, 8.5 s at 1e-12. Planned: R 1 min, N 9 min, P 17 + 9 (mutation) min, Z + N4 6 min,
VA 15 min, VB 25 min, VC up to 35 min, C4V up to 20 min.

## Layout

```
scripts/        run_job.sh, run_stage.sh, job files (jobs_A, jobs_B, jobs_B2a/b + chain_B2.sh for the rerun, jobs_C for C4V)
logs/failed1/   the logs of the jobs of the first c04 chain that failed (see Changes)
logs/<group>/   one log per job, `exit N` last; groups d (data), c (controls), m (mutations), v (variant cells), p (profile)
data/           JSONL of D, cell JSON, point files; c03/ (N segments, VA, VB, Vmut), c04p/ (profile stages, Z, N4, C4V), c04p_ell4/ (mutation chain), failed1/
graph/          figures and their data
dev/            design runs
needle/stars/   the star copy
```

## Changes

(no bar or criterion has changed; a bar changed after a run of record gets a dated entry here with the reason)

2026-12-04, script error, no criterion: the first run of the c04 chain (jobs_B.txt) failed at stage F. `profile.py pts` wrote a stage's
points with the numpy repr (`np.float64(...)`) once the centre came from `pick()`, which `eval.py` cannot read; stages W and N were
unaffected, F, G, the analysis, Z, Z_ell and N4 failed or ran on empty files and the chain went on. Fixed in wip/i549-c03 bd2a457 (points
written as plain floats). Their logs and files are kept in `logs/failed1/` and `data/failed1/`. The c04 chain from stage F on is rerun
from `scripts/chain_B2.sh` (jobs_B2a.txt, jobs_B2b.txt; it stops if the stage chain leaves no zG). Stages W and N of the first run
stand, and so does the l = 4 mutation chain (it ran stages W and N before the fix; its F and G ran after it).

2026-12-04, after the runs, no criterion: the note (`indep_ell3_549.md`), the output of record (`indep_ell3_549_output.txt`, 13 checks, 12 PASS,
1 FAIL = VA) and the graph are on wip/i549-c03 822065a (scripts at 6aa476f); `graph/indep_ell3_549.svg` is that graph. VC was not run (VB passed V);
C4V ran. Logged compute 4818 s of the 14400 s cap.

## Design runs (`dev/`, before this README)

`dev/` holds JSONL of #6's D at 17 points around C04 (centre and +-{1e-12, 1e-11, 1e-10, 1e-9} along Re and Im) at rtol 1e-12 and 1e-10,
and at 21 points C03 + 1j 1e-14 k (k = -10..10) at rtol 1e-10 and 1e-12 (`dev*_*.log`, 4 jobs, 473 s). They showed: the c03 floor sigma_im
1.16e-8 (rtol 1e-10) and 2.32e-9 (1e-12), sigma_re 1e-10 and 2.5e-11; D at c04 is a holomorphic line at 1e-12 scale with D' about
-6e5 i and a zero about 6e-10 above C04, where #548's round-5 fit put its estimate; |D(1e-10) - D(1e-12)| at c04 is 1e-9 to 6e-8. These
set the stage windows of P and the half-step offset of N; they set no bar except as written in the table above.
