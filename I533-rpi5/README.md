# I533-rpi5: #501's independent polar solver on #529's own backgrounds at alpha_0 = 1.30 and 1.10

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/533

Written 2026-12-02 before any real clean-own-background zero or count was read. Status words: *numerical evidence*
throughout. Nothing here is proved or certified.

Code: branch `wip/i533-ownbg` of nmoinvaz/negative-mass.

| commit | what |
|---|---|
| d23ad09 | `indep_polar501_bg.py`: `SnapBG` hands an npz with key `Y` to the new `Star529BG`; the snapshot path is unchanged |
| 0d2087e | `indep_ownbg533.py`: `build`, `build-mini`, `zero`, `b1`, `diff` |
| 40d5a2f | `indep_ownbg533.py`: `cmp` (zero distances, the shift check A4, the box test); the code of stages 1 to 3 |
| dc19374 | `indep_ownbg533_graph.py`, `indep_ownbg533_record.sh`; the code of stage 4 (the driver is unchanged since 40d5a2f) |
| 7437331, 41918da | the record script prints stage 4; graph tick and callout fixes (the graph in `graph/` is from 41918da) |
| 199f2ea | the note `indep_ownbg533.md` and the output of record `indep_ownbg533_output.txt` |

The hash each log was made with is on its first line (`# code <hash>`) and in `logs/code_commit.txt`. The stage scripts
refuse to start on a dirty worktree and never overwrite a log or an npz.

## What is run

1. `build` regenerates #529's four levels of a star (N = 2000, 4000, 8000, 16000 cells; #529's stored N = 8000 profile
   only seeds Newton, because its raw error against its own extrapolated omega is 2e-7 to 1e-5), extrapolates the whole
   profile pointwise (Richardson, order 8) onto the 2001 nodes of the coarsest level, and writes it. `Star529BG` fits a
   degree-9 B-spline through it. No derivative from the star's ODE enters the spline, so `ode_residual` stays an
   independent test of the profile.
2. `zero` is #501's `Problem(bg, ell=2, N, L, rfar=2000)` with bordered Newton from `s0`, on that background.
3. `indep_polar501_count.py` (#528's counter, unchanged) counts zeros in a box with the own star as the background,
   through `I501_SNAP=<own npz>`.

**Outer radius.** The primary own stars use the snapshots' own outer radius (1.10: R = 60; 1.30: R = 72.43074006878437),
so the exterior continuation (u = -k - 1/r, the condition #529's solver shares with the snapshot solver) acts at the
same radius as in #501's runs. omega and M do not change with R (X3 below). The stars at #529's mesh radius (1.10: 47.62,
1.30: 64.18) are run too and reported as the diagnostic T1: the zero depends on the exterior of u (below).

**Interpretation of the pre-condition "the new option reproduces #501's base root in every digit when given the
snapshot".** Read as A1: with the option off, #501's command line on the snapshot reproduces its logged iterates and root
line by line (B1). The new reader itself is tested on a star with a known answer (P1, P2), not on the snapshot.

## Checks, bars, mutations

Every bar is fixed here. A check that fails is a result. No bar, box, (L, N) or start is changed after a real zero or
count is seen. `dev` is a development run before this README (`logs/dev`, `data/dev`; not evidence).

| id | check | bar | `--mutate=` and the dev effect |
|---|---|---|---|
| X0 | stored N = 8000 radii against the rebuilt mesh | 1e-12 relative | |
| X1 | omega, M, Komar M, N of each regenerated level against #529's stored values (only at the unmoved, unmutated build) | 1e-9 | |
| X2 | node radius of the finer levels at their stride against level 0 | 1e-12 relative | `nonest` (wrong node subset): fires |
| X3 | profile omega and m(R) against #529's stored extrapolated values | 1e-9 | |
| X4 | order 8 against order 6 of the extrapolated profile, per component | 1e-10 | `rich_odd` (extrapolation as if the error were odd in the step): fires at both phantom stars, not at the mini star |
| X5 | degree-9 spline on the level-0 nodes against the profile extrapolated from the finer levels at the midpoints | 1e-10 | `deg3` (cubic spline): fires |
| X6 | ODE residual of the spline at the node midpoints, largest component | 1e-7 | `qeps`, `lameps`, `deg3`, `nonest`: fire |
| P1 | mini profile (R = 60) against #501's own mini star at the nodes | 1e-8 | `nonest`: fires; `qeps`: fires barely (1.5e-8) |
| P2 | mini l = 2 zero through the new reader against #501's value from its own mini star, (L, N) = (50, 441) | 1e-7 | `roll` (profile rolled by one node): 6.6e-5, fires; `nonest`: 4.9e-6, fires; `qeps`: 1.0e-9, does not fire |
| B1 | #501's default path through its command line, all lines but the timing identical to its logs | exact | `snap2` (the other solve_bvp copy of the same star, #10's): fires at 1.10 (zero moves 2.8e-10) |
| A0 | #501's `indep_polar501_bgcheck.py --case=t10` on the own star | 1e-5 | `bgq`, `bglam`: not yet run |
| A2 | abs(s_own - s_501) at the same (L, N); Re s > 0. 1.30 at (60, 541) and (50, 451); 1.10 at (50, 451) and (60, 541) | 1e-6 | `lameps` (Lam 1e-6 relative off in the star): fires, 3.8e-6 at 1.10, 9.3e-6 at 1.30; `qeps` does not fire (5.5e-8, 5.8e-8) |
| A3 | the four boxes count +1 (phase count, `--lucheck 24`, #528's bars); the zeros of A2 lie in their boxes (C3); the two traces at (50, 451) give +1 within 0.02 | #528's | `orient` on B_130 (60, 541): expected -1, exit 1 |
| A4 | abs(s_mut - s_own) greater than abs(s_own - s_501) for `qeps` and `lameps`, at 1.30 (60, 541) and 1.10 (50, 451) | strict | identity mutation (mutated zero = own zero): must fail |

Boxes (the ones #528 used): B_130 = Re [5e-5, 1.5e-4] x Im [0.018, 0.020]; B_110 = Re [9.4e-5, 1.94e-4] x Im [0.0518,
0.0538]. Controls E130 = Re [5e-5, 1.5e-4] x Im [0.021, 0.023] and E110 = Re [9.4e-5, 1.94e-4] x Im [0.0558, 0.0578],
expected 0 (a diagnostic: a nonzero count there is reported, it is not a fault of the counter by itself).

References for A2: `I501-rpi5/logs/t10/G_L60_N541.log` 9.926838544073e-05 + 1.906807296608e-02i; `G_L50_N451.log`
9.926837643706e-05 + 1.906807286389e-02i; `H_L50_N451.log` 1.441502263494e-04 + 5.283094642579e-02i; `H_L60_N541.log`
1.441483971453e-04 + 5.283094349710e-02i. Reference for P2: `I501-rpi5/logs/noise/mini_L50_N441.log`, the eps = 0 line,
-5.353505141368e-05 + 1.195191192358e-01i.

Diagnostics (no bar, printed): D = raw 16000-cell profile instead of the extrapolated one; T1 = the stars on #529's mesh
radius against the primary ones, and at 1.10 the exterior continuations `flat` (m = 0 beyond R) and `nolog` (u = -k).
Dev effects: raw16000 moves s by 1.1e-7 (1.10) and 3.7e-7 (1.30); `flat` 1.5e-7 and `nolog` 1.4e-7 at the 1.10 star on
#529's radius.

## Predictions (written before any clean own-background zero or count was read)

| item | prediction | range |
|---|---|---|
| abs(s_own - s_501), 1.10 at (50, 451) | 5e-9 | 5e-10 to 5e-8 |
| abs(s_own - s_501), 1.30 at (60, 541) | 2e-9 | 2e-10 to 2e-8 |
| Re s | > 0 at all four zeros | |
| counts | +1 in all four boxes, 0 in E130 and E110 | |
| A4 | passes for `qeps` and `lameps` | |
| T1 (stored-radius star against primary), 1.10 | 1e-7 | 1e-8 to 1e-6 |
| T1, 1.30 | | 1e-8 to 1e-5 |

Basis: the snapshots' M is 2.7e-8 (1.10) and 5e-8 (1.30) from the own M; a 1e-6 relative change of Q moves s by 5.5e-8;
another solve_bvp copy of the same star moves s by 4e-10. Two zeros of #501 at one star differ between (50, 451) and
(60, 541) by 1.0e-10 (1.30) and 2.9e-9 (1.10) in Im s, so a difference below that is not resolved.

## Gate

Stage 1 is the planted run (`scripts/stage1_planted.sh`). It must give: `build-mini --R 60` all pass (X2, X4, X5, X6,
P1); B1 at (60, 541), (50, 451) for 1.30 and (50, 451), (60, 541) for 1.10 identical; P2 pass; the mutations `nonest`,
`qeps`, `deg3` (builds), `roll`, `nonest` (zero), `snap2` at both stars (B1) all exit 1. `rich_odd` at the mini star
and `qeps` at the mini zero are expected not to fire and are not in the gate. If any gate line differs from its expected
status, `logs/stage1/GATE` says FAIL, stage 2 does not start and the failure is reported.

Stage 2 (`stage2_real.sh`): builds, A0, the four zeros, mutated stars, D, T1, A4. Stage 3 (`stage3_counts.sh`): counts,
at most 3 processes (two traces in parallel with the phase counts). Expected exit status is recorded beside each line in
`logs/exits.txt`.

## What an error bar is here

A difference abs(s_own - s_501) is a shift between two backgrounds under one perturbation solver at one (L, N); the
solver's discretization error cancels to first order. It is neither a rigorous enclosure nor an estimator range. D and
T1 are spreads over a choice (extrapolated against raw profile; outer radius and exterior), not errors. The counts are
integers of a phase winding with the guards of #528.

## Independence record

Joined here: #501's perturbation equations and Newton (`indep_polar501.py`, `indep_polar501_count.py`) and #529's star
solver (`indep_star529.py`). The two share the model and its constants, the first-order formulation, and the outer
condition u = -k - 1/r with k = sqrt(1 - omega^2), which #529 read from the snapshot solver. The true tail is
u ~ -k - (1 - M (2 omega^2 - 1) / k) / r; the dev tail changes (`flat`, `nolog`) move s by 1.4e-7 at the 1.10 star, below
the A2 bar, so A2 does not test the outer condition. The weakly bound mini mode is far more sensitive (1e-2), which is why
the planted star is #501's own radius R = 60 and not 40. The snapshots (`I6-mac/stars/snap`) stay the reference.
`polar_solver.py`, `compact_polar*.py`, `winding2*.py`, `background.py` and `boson_star.py` were not opened or imported.

## Design changes made before this README (development runs only)

* X5 first compared a spline on every other node with the skipped nodes; that tested the doubled step and failed on
  clean data. It now tests the spline at the real spacing against the profile extrapolated from the finer levels at the
  midpoints.
* X4 and X5 were 1e-9. `rich_odd` did not fire at 1e-9; clean values are at most 7e-12, so both bars are 1e-10 and
  `rich_odd` fires at both phantom stars. Not at the mini star: the check cannot fire there.
* P1 applies only at equal R. At R = 40 the mini profile differs from #501's (R = 60) by construction (psi 6e-4, u 1.4e-2
  at the outer end), and the mini zero differs by 1.1e-2 (`yukawa`), 3.6e-2 (`flat`), 2.8e-2 (`nolog`). The planted star is
  therefore R = 60, and the mini tail cannot be validated by this run.
* `qeps` cannot fire P2 and barely fires P1; `lameps` cannot fire at the mini star (Lam = 0). Reported, not fixed.
* The real stars on #529's mesh radius became the diagnostic T1 and the snapshots' radius the primary, after the mini
  evidence above.

## Mistakes in the session

* A stray `rm -f /dev/null` in a bash command, twice (the second time after the first was noted; permission denied,
  nothing removed; it breaks the rule against `rm`).
* A `>` redirect overwrote the dev log `logs/dev/build_1.1000_R60_rich_odd.log` when a rebuild crashed on an existing
  output. The old npz and log went to Trash and the build was redone. The stage scripts refuse to overwrite.

## Layout

```
I533-rpi5/
├── README.md
├── scripts/      lib.sh, stage1_planted.sh, stage2_real.sh, stage3_counts.sh, stage4_posthoc.sh,
│                 indep_ownbg533_graph.py, indep_ownbg533_record.sh, data_graphs.py (copies of the repository's)
├── graph/        indep_ownbg533_shift.svg
├── data/
│   ├── dev/      development stars (not evidence)
│   ├── stage1/   mini stars
│   ├── real/     own110, own130, st110, st130, mutated stars, raw16000 profiles
│   └── zeros/    json of each zero
└── logs/         dev/ stage1/ stage2/ stage3/ stage4/ exits.txt code_commit.txt
```

## Results

Run 2026-12-02. Stage 1 gate PASS, stage 2 and stage 3 as registered above, every line of `logs/exits.txt` has
exit status equal to the one wanted. Every number is printed by `indep_ownbg533_record.sh` into
`phase2/nonradial/indep_ownbg533_output.txt` of the code repository.

| id | result |
|---|---|
| A1 / B1 | pass at the four settings (1.30 at (60, 541), (50, 451); 1.10 at (50, 451), (60, 541)); `snap2` fires at both stars |
| A0 | pass: residual at most 8.9e-11 (1.10) and 8.0e-10 (1.30); `bgq`, `bglam` fire at both |
| X0 to X6 | pass at both stars and at the mini star; X1 at the stored builds 7.9e-14 (1.10), 5.7e-11 (1.30); mutations `qeps`, `lameps`, `rich_odd`, `nonest`, `deg3` fire at both phantom stars |
| P1, P2 | pass; P2 7.4e-10; `roll` (6.6e-5) and `nonest` (4.9e-6) fire; mini `qeps` (7.4e-10) and `rich_odd` do not fire, as predicted |
| A2 | pass, abs shift 1.339e-9 (1.30, (60, 541)), 1.423e-9 (1.30, (50, 451)), 8.251e-10 (1.10, (50, 451)), 8.517e-10 (1.10, (60, 541)), Re s > 0 at all four; `lameps` fires (9.308e-6, 3.799e-6); `qeps` passes (5.799e-8, 5.545e-8) |
| A3 | four phase counts +1.000000 (max step 0.593 and 0.563, `--lucheck 24` within 2.5e-7 rad); traces +1.000000 - 1.83e-8i (1.30) and +1.000000 - 6.33e-11i (1.10); E130 and E110 0; `orient` -1, exit 1; C3 four pass |
| A4 | pass: `qeps` ratios 42.3 (1.30), 66.2 (1.10); `lameps` 6951 and 4603; identity fails at both |

Predictions: the A2 shifts are inside the registered ranges (1.10 at the low end); Re s > 0, counts and A4 as predicted.
**T1 missed**: 2.802e-10 (1.30) and 7.925e-10 (1.10), below the registered ranges (1e-8 and above). The basis (the `flat`
and `nolog` effect) was the wrong size for a radius effect; the cause was not investigated.

Diagnostics: D 3.707e-7 (1.30), 1.120e-7 (1.10); `flat` 1.456e-7, `nolog` 1.397e-7 at 1.10. The own star is 7.9e-8
(1.10) and 3.5e-8 (1.30) from the snapshot in max |du| / max |u| and 2.7e-8, 4.9e-8 in M.

Post hoc, not registered (stage 4, `scripts/stage4_posthoc.sh`): the raw 16000-cell star is 1.30e-6 (1.10) and 3.27e-6
(1.30) from the extrapolated one in max |du| / max |u|. Scaling D by the ratio to the snapshot distance predicts shifts
6.8e-9 and 3.9e-9, 8 and 3 times above those found. A max-norm distance carries no shape, so this is an
order-of-magnitude consistency only.

Error bars, as defined above: the A2 numbers are shifts between two backgrounds under one solver at one (L, N); D and T1
are spreads over a choice. Nothing here is an enclosure.

Failures and checks that cannot fire: no registered check failed. A2 cannot fire for `qeps`; the mini `qeps` at P2, mini
`rich_odd` and mini `lameps` cannot fire; A2 does not test the outer condition (the tail variants move s by 1.4e-7, below
its bar). The note `indep_ownbg533.md` lists them with the proposed text.
