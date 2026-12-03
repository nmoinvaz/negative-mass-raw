# I535-rpi5: the true Yukawa tail as the outer condition of the star solver and the polar zero solver

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/535

Written 2026-12-03 before any run of the stages below and before any real-star zero with the true tail. Status words:
*numerical evidence* for every zero and shift, *checked symbolically* for the tail form (C1). Nothing here is proved or
certified.

Code: branch `wip/i535-tail` of nmoinvaz/negative-mass.

| commit | what |
|---|---|
| 21702d7 | `indep_star529.py`, `indep_polar501.py`, `indep_polar501_bg.py`, `indep_ownbg533.py`: the tail as an option (`yukawa` default, `true1`, `true2`, and the wrong forms `msign`, `nok`); the default path is unchanged |
| dea0f6a | `indep_tail535.py`: `sym`, `ricc`, `ode`, `jac`, `default`, `starbc`, `scan`, `same` |
| 23003cb, 9169212 | `scan`: floor and spread factor against #6's s6, then the ratio mode for the star-radius sweep |

Later commits (the record script, the note, the graph) change no driver; the hash each log was made with is on its first
line (`# code <hash>`) and in `logs/code_commit.txt`. The stage scripts refuse to start on a dirty worktree and never
overwrite a log or a data file.

## The tail

The scalar of frequency Om and multipole l on Schwarzschild (f = 1 - 2 M / r) gives, with u = Phi' / Phi and
k = sqrt(1 - Om^2),

    u = -k + c1 / r + c2 / r^2 + ...,   c1 = -(2 M k^2 - M + k) / k = -(1 - M (2 Om^2 - 1) / k),

so c1 is the issue's tail coefficient (2 k^2 - 1 = 1 - 2 Om^2). c2 = -(8 M^2 k^4 - 4 M^2 k^2 - M^2 + M k + l (l + 1) k^2) /
(2 k^3). Forms: `yukawa` is c1 = -1, c2 = 0 (the condition of #501 and #529); `true1` is c1 only (the form the issue asks
for, the primary); `true2` adds c2 (a diagnostic with no bar). The star solver takes l = 0, M = m(R), Om = omega. The polar
solver takes l = 2, M the background's, and the Robin row of the relative perturbation a = delta phi / phi0 is
a' + (u_bg - rho) a = 0 with rho = -k_p + c1_p / r for Om_p = omega + i s and rho_q for Om_q = omega - i s. The two coded
forms (`indep_star529.tail_u`, `indep_polar501_bg.tail_coef`) are written separately.

Wrong forms used as mutations: `msign` (M -> -M in c1 and c2) and `nok` (the M term loses its 1 / k).

## What is run

1. **Stage 1, planted** (`scripts/stage1_planted.sh a|b|c`, then `stage1_gate.sh`): the tail checks and their mutations, B1,
   B3 on the mini star, and the planted mini zero against the polar outer radius L (C6) and the star outer radius R (C7).
   Three lanes, so at most three processes, all `nice -n 10`, started detached with `systemd-run --user`.
2. **Stage 2, real** (`stage2_real.sh a|b|c`, then `stage2_post.sh`), only if `logs/stage1/GATE` says PASS: the stars at
   the snapshots' outer radius (1.10: R = 60; 1.30: R = 72.43074006878437) with `yukawa` (must equal #533's bit for bit),
   `true1` and `true2`; five zeros per setting (below) at 1.30 (60, 541), (50, 451) and 1.10 (50, 451), (60, 541); the
   stars at #529's mesh radius (1.10: 47.62, 1.30: 64.18) for F1 and T1.

Zero names: `_yy` old tail on star and polar condition (the default path, must equal #533's zero), `_tt` primary (`true1`
on both), `_ty` star only, `_yt` polar condition only, `_22` `true2` on both, `_msign` the primary with the wrong sign
of M in the polar condition. For L <= R (all four settings) the analytic exterior of the profile is not reached, so `_ty`
isolates the star's right boundary condition and `_yt` the polar one.

## Checks, bars, mutations

Every bar is fixed here. A check that fails is a result. No bar, box, (L, N) or start is changed after a real zero is
read. `dev` is a development run before this README (`logs/dev`, `data/dev`; not evidence); the bars below were chosen
from dev data on the planted star and the tail integrals only, never from a real zero.

| id | check | bar | `--mutate=` and the dev effect |
|---|---|---|---|
| C1 | sympy series of the equation against the two coded c1, c2 at 12 random complex (M, k, l) | 1e-13 relative | `sym_eq` (Om^2 / f^2 -> Om^2 / f in the equation): fires C1, C1b; `msign`, `nok`: fire. Dev 4.8e-16 (polar form), 4.8e-15 (star form) |
| C1b | the sympy c1 equals -(2 M k^2 - M + k) / k, the issue's form | exact | `sym_eq` fires |
| C2 | inward Riccati integration against the truncations, nine cases (mini l = 0, l = 2 p and q; 1.10 and 1.30 the same): c1 within 1e-5 absolute, c2 within 1e-3 relative to max(1, abs c2), error slopes of true1, true2 in r of -2, -3 within 0.3, errors ordered yukawa > true1 > true2 on r in [40, 160] | as stated | `ric_f` (f = 1 + 2 M / r), `msign`, `nok`: fire on all nine. Dev: c1 within 2.3e-7, c2 within 3.0e-5, slopes -1.92 to -2.08 and -2.92 to -3.16 |
| C3 | the star solver's own ODE (generated from the action) against the Riccati form at 8 exterior states | 1e-9 | `ode_om` (Riccati with Om = 1.01 omega): fires. Dev 2.8e-16 |
| C4 | analytic Jacobian rows of the star's right boundary condition against central differences, three tails | 1e-7 relative | `jac_dm` (difference quotient of the msign residual): fires on true1, true2. Dev 4.9e-11 |
| B2 | with the default tail the star residual, its Jacobian and the polar matrix are bit-identical to commit 6df592d | exact | `default_true1` fires on both |
| C5 | planted mini star on R = 40 against R = 120 (tail true2): error of true1 over that of yukawa, and of true2 over true1 | 0.1 and < 1 | `msign` (ratio 0.50), `nok` (1.96): fire. Dev 4.28e-2 and 4.21e-2 |
| B1 | #501's default path through its command line, all lines but the timing identical to its logs (after the option edits) | exact | `snap2` at both stars: fires (as in #533) |
| B3 | the default mini star (`build-mini --R 60`, plus its raw 16000-cell profile) and its zero at (L, N) = (50, 441), rebuilt, bit for bit equal to #533's | exact | `same_ulp` (one ulp added): fires |
| C6 | planted mini zero (R = 60 star) against the polar outer radius L in {20, 25, 30, 35, 40, 45, 50}, N = 9 L (+1 if even), Robin tail yukawa, true1, true2. For each true tail: (a) the distance to #6's s6 does not rise with L beyond 1e-8, (b) the distance at L = 50 is at most 1e-8, (c) the spread over L, times 30, is at most the old tail's | 1e-8, 30 | `scan_flip` (s6 moved by 1e-4 i): fires a, b. The Robin tail with `msign` or `nok`: fires b, c (L = 50: 6.6e-8 and 3.2e-8 against 3.9e-8 yukawa and 5.0e-9 true1). Dev true1 7.8e-6 at L = 20 to 5.0e-9 at L = 50, spread ratio 118 |
| C7 | planted mini zero at L = 50 against the star's outer radius R in {30, 35, 40, 45, 50, 55, 60}, tail t on the star and in the polar condition and the analytic exterior (L > R). For each true tail: (a) where the old tail's distance to s6 exceeds 1e-7, the true tail's is at most 0.15 times it, (b) the distance at R = 60 is at most 1e-8, (c) the spread over R, times 10, is at most the old tail's | 0.15, 1e-8, 10 | `scan_flip`: fires a, b. `msign` star and polar tail: fires a, b, c (ratios 1.45, 2.45, 0.99, 1.04). `nok`: fires a, b, c (ratios 0.62 to 0.69, 0.47). Dev ratios true1 0.088, 0.098, 0.051, 0.041; true2 0.002 to 0.005; true1 4.97e-9, true2 4.92e-9 at R = 60 |
| B3r | the default stars (own110, own130, st110), the four default zeros and #533's stored-radius zeros (yukawa, `flat`, `nolog` at 1.10, (50, 451)) rebuilt bit for bit equal to #533's | exact | `same_ulp`: fires |
| A0 | #501's `indep_polar501_bgcheck.py --case=t10` on the primary star | 1e-5 (its own) | `bgq`, `bglam`: fire (as in #533) |
| A2p | Re s > 0 at the primary zero of each setting | > 0 | the box Re s in [-1, 0]: must fail (control) |
| A2t | abs(s_tt - s_yy), against #533's zero at the same (L, N), four settings | 1e-6 | #533's `lameps` zero against its own zero (3.8e-6 at 1.10 (50, 451), 9.3e-6 at 1.30 (60, 541)): fires, control |
| A2s | abs(s_tt - s_501), against #501's logged zero at the same (L, N) | 1e-6 | the same `lameps` zero against #501: fires, control |
| A5 | abs(s_msign - s_tt) > abs(s_tt - s_yy), four settings | strict | `identity` (mutated zero = primary zero): must fail |
| F1 | at 1.10 on #529's mesh radius, L = 50 > R = 47.62 so the analytic exterior acts: with the true tail as baseline, the `flat` (m = 0 beyond R) and `nolog` (u = -k, the c terms dropped) variants each move s | > 1e-8 | met when each `le` line with bar 1e-8 FAILS (exit 1); the baseline against itself must pass (exit 0) |

C1 to C5 and B1, B2, B3 are gating; so is every mutation above them (expected exit 1). C6 and C7 are gating (their lines
and the mutated sweeps). Stage 2 lines are not gating. Per-zero log lines of a mutated sweep (`zero --tmut`) print
`MUTATION ...: NOT FIRED` because that run has no check; the firing is in the `scan` line that uses its file.

`nok` is not used in A5. Its c1 is closer to the true c1 than yukawa's is (1.10: -0.403 against true -0.338 and yukawa
-1; 1.30: 3.07 against 3.51), so a zero moved by it does not exceed the shift found. `msign` has c1 = -1.66 (1.10) and
-5.51 (1.30), twice the yukawa distance from the true value, so the linear estimate of the A5 ratio is 2.

References. #6's mini mode s6 = -5.35350e-5 + 0.11951908 i (printed to six digits: Re within 5e-10, Im within 5e-9, so
1e-8 is the resolution of C6b and C7b). #501's own mini star: -5.353505141368e-05 + 1.195191192358e-01 i
(`I501-rpi5/logs/noise/mini_L50_N441.log`). #501's zeros at the real stars: `I501-rpi5/logs/t10/G_L60_N541.log`,
`G_L50_N451.log` (1.30), `H_L50_N451.log`, `H_L60_N541.log` (1.10). #533's zeros: `I533-rpi5/data/zeros/`. #533's `flat`
and `nolog` shifts of the 1.10 stored-radius zero: 1.456e-7 and 1.397e-7. #533's A2 shifts: 1.339e-9, 1.423e-9 (1.30),
8.251e-10, 8.517e-10 (1.10). Starts: 1.30 9.926839e-5 + 0.01906807 i, 1.10 1.441502e-4 + 0.05283095 i, mini
-5.35e-5 + 0.11952 i.

Diagnostics (no bar, printed): `_ty`, `_yt`, `_22`, `_msign` against `_yy` or `_tt` (D lines); T1 = the stored-radius star
against the snapshot-radius star with the true tail on both, at 1.10 (50, 451) and 1.30 (60, 541), and the true-tail shift
on the stored-radius star.

## Predictions (written before any real zero with the true tail was read)

| item | prediction | range |
|---|---|---|
| abs(s_tt - s_yy), 1.10 at (50, 451) and (60, 541) | 1e-7 | 1e-8 to 1e-6 |
| abs(s_tt - s_yy), 1.30 at (60, 541) and (50, 451) | 3e-7 | 3e-8 to 1e-5 |
| Re s | > 0 at all four | |
| abs(s_ty - s_yy) (star side only, L <= R) | 1e-10 | 1e-12 to 1e-8 |
| abs(s_yt - s_yy) | within 10 % of abs(s_tt - s_yy) | |
| A5 ratio abs(s_msign - s_tt) / abs(s_tt - s_yy) | 2 | 1.2 to 4 |
| F1 `flat` shift against the true baseline | 1.5e-7 | 5e-8 to 5e-7 |
| F1 `nolog` shift against the true baseline | 5e-8 | 1e-8 to 3e-7 |
| T1 (stored-radius against snapshot-radius star, true tail), 1.10 and 1.30 | 1e-9 | 1e-11 to 1e-8 |

Basis. The Robin tail acts on the relative perturbation a, whose condition has rho - u_bg = (k_p - k_bg) + (c1_p - c1_bg) / r.
Under yukawa c1_p = c1_bg = -1, so the c1 term cancels; under the true tail c1_p - c1_bg is +0.071 (1.10) and +0.186 (1.30)
(p branch; the q branch -0.085 and -0.198). That is the only place the real zeros see the tail at L <= R, hence the star-side
prediction near zero. The size 1e-7 comes from scaling #533's `nolog` (1.4e-7, which removes a c1 term of 1) by the size of
the surviving difference, with no better basis; the ranges are wide on purpose. The A5 estimate is the linear one above.

## Gate

Stage 1 gate: every line of `scripts/stage1_planted.sh` and `stage1_gate.sh` ends with its expected exit status (0 for a
check, 1 for a mutation that must fire). `stage1_gate.sh` writes `logs/stage1/GATE` PASS or FAIL from `logs/exits.txt`. If it
says FAIL, stage 2 does not start and the failure is reported. Stage 2 and `stage2_post.sh` record each line's expected
status beside it in `logs/exits.txt`; a line that differs is a result and does not stop the stage. Expected statuses of
stage 2: 0 everywhere except the lines named `*_ctrl`, `*_ulp`, `*_identity`, `bgcheck_*_bgq`, `bgcheck_*_bglam` (1) and
`F1_flat`, `F1_nolog` (1 means met); `F1_self` is 0.

## What an error bar is here

A difference abs(s_a - s_b) of two zeros is a shift between two outer conditions under one solver at one (L, N); the
discretization error cancels to first order. It is neither an estimator range nor a rigorous enclosure. The C6 and C7 distances to
s6 are distances to a value printed to six digits, limited by #6's own outer condition: they are tested at the resolution
of that print (1e-8), which does not show agreement with the exact #6 value below about 5e-9. The spreads in C6c and C7c
are spreads over a choice (L, R), not errors.

## Independence record

Joined: #501's perturbation equations and Newton (`indep_polar501.py`) and #529's star solver (`indep_star529.py`). The tail
is derived here by sympy from the Schwarzschild scalar equation (C1) and written twice, once per solver; C1 tests each coded
form against sympy and C2 tests the coded c1, c2 against a numerical integration of the equation; C3 compares the star
solver's action-generated ODE with the Riccati form. What the two solvers share is the model and its constants, the
first-order formulation, and the scalar's field equation in the exterior, which is the equation the tail solves. `polar_solver.py`, `compact_polar*.py`,
`winding2*.py`, `background.py` and `boson_star.py` were not opened or imported. #6's s6 is a printed number used as the
reference, not run.

## Design changes made during the dev phase (development runs only)

* C2 first took c1 from a two-radius extrapolation; at 1.30 (M = -6.5) its truncation error was 3.4e-5 to 9.0e-5, above the
  bar. It now takes c1 from three radii (1000, 2000, 4000) and c2 from three (200, 400, 800); the bars are unchanged.
* C7 first assumed the distance to s6 falls with R. Dev data falsified it (below R = L the exterior continuation acts and the
  distance rises with R). It is now the ratio form (a), with the ratio 0.15 above the dev maximum 0.098, and (b), (c) as in
  C6.
* `scan_flip` first moved s6 by 1e-4 in Re, which fires no C6a (the distances all exceed 1e-4 together); it moves it in Im.
* C6 first used N = 9 L + 1, which is even at odd L and fails the Chebyshev grid's odd-N requirement (an `AssertionError`);
  N = 9 L, +1 if even. The even-N logs are kept as `*_evenN.log` in `logs/dev/lscan`.
* `starbc` printed a change of omega; the mini star pins omega, so the print was removed.
* C5, C6 and C7 bars and factors were fixed from the dev effects of the planted star (above), never from a real zero.

## Mistakes in the session

* A stray `rm -f /tmp/x` (a constant path, no file existed; it still breaks the rule against `rm`).
* A dev launcher waited for a file that its own sweep makes only later; I stopped my own process by its PID and relaunched
  without the wait. Nothing else was touched.
* The first dev L-scan ran at even N and crashed at odd L (above).

## Layout

```
I535-rpi5/
├── README.md
├── scripts/   lib.sh, dev_effects.sh, stage1_planted.sh, stage1_gate.sh, stage2_real.sh, stage2_post.sh,
│              stage2_extra.sh (post hoc), data_graphs.py
├── graph/     indep_tail535_planted.svg
├── data/
│   ├── dev/      development zero files (not evidence): lscan, rscan, rscan_mut, zero_*
│   ├── stage1/   mini stars, lscan/ and rscan/ zero files
│   ├── real/     the stars of stage 2
│   └── zeros/    json of each zero
└── logs/         dev/ stage1/ stage2/ exits.txt code_commit.txt
```

## Results

Run 2026-12-03. Code commit 9169212 for every stage line (`logs/code_commit.txt`). Status word: *numerical evidence*, and
*checked symbolically* for the tail form. The record script `phase2/nonradial/indep_tail535_record.sh` (code branch
`wip/i535-tail`) prints every number below into `indep_tail535_output.txt`.

Stage 1 gate: PASS, 144 lines, every one with its expected status. Stage 2: 123 lines (110 from `stage2_real.sh`, 9 from
`stage2_post.sh`, 4 from the post hoc `stage2_extra.sh`); the only lines that differ from the expected status are three of
the four A5 lines.

| acceptance | result |
|---|---|
| tail form checked symbolically | met: C1 4.8e-16 over 12 points (bar 1e-13), C1b residual 0; the numerical Riccati integration agrees (C2, c1 within 2.3e-7); all mutations fire |
| planted mini zero moves toward #6's as R grows, and moves less with the true tail | met: C7 true1/yukawa 0.088, 0.098, 0.051, 0.041 (bar 0.15); at R = 60 4.97e-9 (bar 1e-8); spread over R 1.75e-3 against 4.29e-2 |
| the real zeros move by at most 1e-6 with Re s > 0 | met: A2t 9.2e-16, 3.5e-13, 1.8e-13, 4.0e-15; A2s 8.3e-10 to 1.4e-9; Re s > 0 at all four (1.4415e-4 at 1.10, 9.927e-5 at 1.30) |
| `flat` and `nolog` still fire | met: F1 flat 1.449e-7, nolog 4.755e-8 against the bar 1e-8 (old tail: 1.456e-7, 1.397e-7) |
| registered A5 (wrong sign of M moves the zero further than the true tail) | NOT MET at three of four settings: ratios 0.63, 0.59, 0.00 where both shifts are at most 3.5e-13; met at 1.30 (50, 451), ratio 1.90 |

The true tail does not move the real zeros at the snapshot radii: abs(s_tt - s_yy) is 9.2e-16 and 3.5e-13 at 1.10, 1.8e-13
and 4.0e-15 at 1.30 (prediction 1e-7 and 3e-7, range floor 1e-8 and 3e-8: missed by five to six orders). The last Newton step
is 7e-16 at 1.10 (50, 451). At those settings the star ends at R = 60
(1.10) and 72.43 (1.30), at or beyond L (50 and 60), so the analytic exterior is not used (the star-side change `ty` is 0 to 3.5e-13, the largest at 1.10 (60, 541), R = L) and the tail
enters only through the Robin row of the perturbation; the wrong sign of M moves the zero by 5e-16 to 3.3e-13. Which shifts are
real and which rounding was not separated, except that `ty` or `yt` reproduces `tt` where one side is the whole effect
(1.30 (50, 451), 1.10 (60, 541)). The prediction scaled #533's `nolog` shift, which is a star-exterior effect (L > R), as if it were a Robin-row
effect. That is why A5 cannot fire there: its premise, a true-tail shift in the row above the resolution, does not hold, and at 1.10 (60, 541)
abs(tt - yy) = 3.49e-13 is a star-side change (`ty` equals it, R = L) while the row's own shifts are `yt` 4.7e-16 and
`msign` 1.3e-15 (ratio 2.8, at a size where rounding may dominate). The criterion was not changed.

Where the star's exterior acts (the stored-radius 1.10 star, R = 47.62 < L = 50) the true tail moves the zero by 8.690e-10
(d Re -7.852e-10, so Re s stays 1.4415e-4), within the predicted 1e-9 (1e-11 to 1e-8). T1: the stored-radius star against
the snapshot-radius star with the true tail on both is 2.476e-10 (1.10) and 2.802e-10 (1.30), within 1e-11 to 1e-8; with the
old tail the 1.10 figure is 7.925e-10. Post hoc (`stage2_extra.sh`, added after A5 failed, no bar, not part of the
acceptance): on that stored-radius star the wrong sign of M moves the zero by 1.739e-9 from the true-tail zero and by
8.695e-10 from the old-tail zero, so the ratio to the true tail's 8.690e-10 is 2.00, the registered linear estimate. The shift is
linear in c1: yukawa c1 = -1, true -0.338, msign -1.66 (1.10), the last two at equal distance from yukawa on opposite sides.

F1: the true baseline moves `flat` by 1.449e-7 (predicted 1.5e-7, range 5e-8 to 5e-7) and `nolog` by 4.755e-8 (predicted
5e-8, range 1e-8 to 3e-7). The nolog shift is 0.34 of the old tail's 1.397e-7, consistent with a shift linear in the dropped
c1 term (true -0.338 against yukawa -1); that reading was not tested.

Other predictions: abs(s_ty - s_yy) 0 to 3.5e-13 against 1e-10 (range floor 1e-12): below the range at all four, exactly 0
at 1.30 (50, 451). abs(s_yt - s_yy) within 10 % of abs(s_tt - s_yy): at two of four settings (1.30 (50, 451) equal; 1.10
(50, 451) 7 %), not at the other two, where both are at the resolution.

Controls: B3r bit for bit at three stars, four zeros and three stored-radius zeros, each with its one-ulp control firing;
A0 residual at most 8.9e-11 (1.10) and 8.0e-10 (1.30) with `bgq` and `bglam` firing; A2t and A2s controls (#533's `lameps`
zero, 3.8e-6 at 1.10 and 9.3e-6 at 1.30) fire; the A2p box control fires at all four settings; the A5 identity control
fires.

Mistakes this segment: the lane scripts were not executable and the scratch test of them first failed with permission
denied; the A2p box control had been written `--box -1,0,-1,1`, which the argument parser reads as options, found by testing
it on stored zeros before stage 2 and changed to `--box=-1,0,-1,1`; the progress post on the issue gave 1.45 to 2.45 for the
star-radius ratios of the wrong sign of M, where the log has 0.99 to 2.45, corrected in place with a note. The graph was first rendered
only after the results were written (an earlier headless Firefox run timed out; the snap Firefox needs its profile and the
file under `~`). In light mode a callout overlapped two series, so it was moved and the footnote gained the machine; dark
mode was not viewed.

Files: `graph/indep_tail535_planted.svg` (distance of the planted mini zero from #6's against the star's outer radius, five
tails), `scripts/stage2_extra.sh`, `data/zeros/z110_st_msign.json`, `data/real/st110_ms.npz`.
