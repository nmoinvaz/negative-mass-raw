# I539-rpi5: why the contour first moment misplaces s₁ by 1e-4 at α₀ = 1.01265, and a moment fallback for the track (raw output)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB; at most 2 processes, nice 10, shared with another project).
Issue: https://github.com/nmoinvaz/negative-mass/issues/539 (follows #527 and #538). Branch `wip/i539-moment`.
Scripts: `phase2/nonradial/compact_polar_moment539.py` (subcommands `planted`, `predict`, later `real`) and
`compact_polar_moment539_winding.py` (winding2.py's text with the `Dc` block replaced in memory; it records the raw D, the start point R_s and
the log of every QR normalisation). They import #527's `compact_polar_cross527.py` and through it #520's scripts unchanged.

This file was written before any real reading. What ran before it: (a) the planted development runs (`dev/planted539_dev*_*`, synthetic data only);
(b) one `predict` run (`runs/predict539_h538.json`), which rebuilds G(s) from the star and #520's ray problem (eigenvalues only) and integrates it
over each box. It reads no cached D value and evaluates no D. Its result is quoted under "Predictions" below, and it was seen before this file was
written. No cached contour value of #527 was read, and no D was evaluated. A failed check is a result to report. No bar, box or mutation is changed
after data is seen, and no box is moved after its count is seen.

## Question

#527's first moment M = (1/2πi)∮ s dlog D of the cached contour D·exp(−i Im G) puts s₁ about 1.1e-4 from the polished root
z0 = 1.3568958792009093e-4 + 0.3210888257195005i (α₀ = 1.01265). #527's `momentdiag` showed the quadrature is exact on analytic data, that the
remainder moment of the rest has the same size on every step (strides 1, 2, 4 agree to 3e-7) and is additive over sub-boxes. #538 proposed
that exp(−i Im g) = e^(−g)·e^(Re g) is non-holomorphic and biases the moment. This task finds out whether that is the cause.

## Known before any prediction (disclosed)

From #527's notes, quoted before this file was written:

| box | count | #527 remainder moment (observed bias) |
|---|---|---|
| locR | 1 | 4.9e-4 |
| locR-B | 1 | 1.09e-4 |
| locR-BA | 1 | 1.06e-4 |

#527 also gave the plain moment of locR-BA as 1.8785e-4 + 0.3209965i (+5.2e-5 − 9.2e-5i from z0), and that its M0 failed on A and BB (count 0)
and M2 on locR and BA.

## The exact bias formula

For f = h·e^q with h holomorphic in the box with one simple zero z0 and q real and smooth, dlog f = dlog h + dq along the contour, so

    M(f) = z0 + (1/2πi)∮ s dq = z0 − (1/2πi)∮ q ds = z0 − (1/π)∬ ∂_s̄ q dA,     ∂_s̄ q = (q_x + i q_y)/2.

A constant q adds nothing. For a count-0 box the same holds with z0 dropped: M = Δ alone. Δ(q) := −(1/2πi)∮ q ds. On the nodes of a contour the chord
rule gives M_plain − M(f·e^(−q)) = Δ_nodes(q) = −(1/2πi) Σ ½(q_i + q_{i+1})(s_{i+1} − s_i) exactly (summation by parts), so what a real run tests is
whether f·e^(−q) is holomorphic (M = z0), not the identity itself.

## Two competing hypotheses and their predictions

The cached value is D_raw·exp(−i Im G), G = (k₊ + k₋)(R_s − r_m) + (k₊ + k₋ + s) r_m, k± = sqrt(1 + (s ∓ iw)²), R_s = R_c + T(s)·e^(−iθ), T = NSC / rate(s)
real and not holomorphic (#520's ray length). The star at 1.01265 has w = 0.6861522389431643, r_m = 22.8198, R_c = 60, NSC = 40, θ = 0.6.

- **P-B (#538, literal).** D_cached = h·e^(Re G). Bias Δ_B = Δ(Re G). The correction is D_cached·e^(−Re G).
  Computed before this file (`runs/predict539_h538.json`, from G alone, Gauss–Legendre 24 and 48 points per edge agree to 2e-14):

  | box | area | \|Δ_B\| |
  |---|---|---|
  | locR | 1.0e-5 | 7.1151e-2 |
  | locR-A | 5.0e-6 | 4.4505e-2 |
  | locR-B | 5.0e-6 | 2.6656e-2 |
  | locR-BA | 2.5e-6 | 1.4737e-2 |
  | locR-BB | 2.5e-6 | 1.1920e-2 |
  | S2 | 1.1e-6 | 8.0190e-3 |

  This is 145 times (locR), 245 times (locR-B) and 139 times (locR-BA) #527's observed bias. P-B is therefore expected to fail R1 by two orders of
  magnitude. Stated before the run: P-B is rejected by R1 if the ratio is outside [0.5, 2] on 2 or more of the boxes with an observed bias.
- **P-N (to test).** D is assembled from QR-normalised planes (`polar_solver._qr`: Y = QR, only the phase of diag R is kept), so |D| ≤ 1 and |D|
  carries none of the growth e^(Re G) that the trivial phase factor removes. The unnormalised determinant is F_un = D_raw·e^(lg), lg = Σ log|R_ii| over every
  `_qr` call of one `P.D(s)` (regular plane chunks, scalar `_path` chunks, the final Z QR). If F_un·e^(−G) is holomorphic in s (the scalar plane starts
  at the moving R_s, so this is an assumption of P-N), then D_cached = (F_un e^(−G))·e^(Re G − lg), q_N := Re G − lg is the only non-holomorphic
  factor, Δ_N = Δ(q_N), and the correction is D_cached·e^(lg − Re G). Size of q_N is not predicted before data: it is the residual of two
  large numbers. P-N predicts that q_N is small enough that Δ_N matches the observed bias, and that the corrected moment equals z0 to the quadrature floor.
  Residuals P-N does not cover (named so a miss can be read): a power-law term c·ln(R_s/r_m) through T(s), the O(M/R_s) term of the projector, #527's
  untested non-analytic error of order 1e-7, and the QR leak into the Zerilli rows after each chunk.

## What runs

1. **Planted** (`compact_polar_moment539.py planted [--mutate=NAME]`, synthetic data only). h = (s − z0), z0 = 1.3569e-4 + 0.32109i; box
   [1e-6, 2e-3] × [0.321, 0.32225] (locR-BA's); contour nodes by winding2's stepping rule at 0.1 rad (P1–P6) and at 0.4 rad (P7), then the same chord rule as
   #527's `moment`. Bias bar BAR_P = 2e-6 (floor of the rule at 0.1 rad: 5.6e-7).
2. **Real** (`compact_polar_moment539_winding.py` evaluations of the boxes below, then `compact_polar_moment539.py real`). Boxes, all new evaluations
   with (D, R_s, lg) recorded, the contour nodes of the winding run, nothing taken from #527's cache except for R3a:
   locR, locR-A, locR-B, locR-BA, locR-BB (α₀ = 1.01265; counts in #527: 1, 0, 1, 1, 0), S2 = [4e-5, 9e-4] × [0.3205, 0.3218] (α₀ = 1.01265, a second
   independent contour inside locR holding z0, nodes of its own), and strips 1.0125, 1.0122, 1.0119 (Re s in [1e-6, 1e-4], #527's Im s ranges, count 0, three
   other stars). The development box 1.0119 ([1e-4, 1.1e-4] × [0.33, 0.331], area 1e-9) is run first and serves only to compute each mutation's effect; it is not acceptance data.
   Cost: about 9.4 s per D, 11 to 23 min per box.

## Checks, bars and mutations

Planted (before any real reading; development logs `dev/planted539_dev3_*`, `dev/planted539_dev4_*`; official logs `logs/planted539_*.log`):

| id | check | bar | mutation effects computed in development |
|---|---|---|---|
| P1 | analytic h: winding 1, \|M − z0\| | 2e-6 | `reverse`, `z_off` fire (winding −1 / 0, error 0.64 / 0.32) |
| P2 | h·e^(Re h), h linear: M = z0 − conj(h')A/2π | \|M − prediction\| ≤ 2e-6 | `change_h` fires (1.1e-4), `drop_factor` fires (1.1e-4), `reverse`, `z_off` |
| P2b | contour and closed form of the predictor agree | 1e-9 relative | none (analytic) |
| P3 | h·e^q, q = c₁x + c₂y² + c₃xy not harmonic: M = z0 − (1/π)∬∂_s̄q | 2e-6 | `drop_factor` (1.0e-4), `reverse`, `z_off` |
| P3b | area and contour predictors agree | 1e-9 relative | none (analytic) |
| P4, P4b | factor removed: M = z0 | 2e-6 | `corr_off` (9.8e-6, 1.1e-5), `drop_factor`, `reverse`, `z_off` |
| P5 | count-0 box: winding 0 and M = Δ | 2e-6 | `change_h` (1.1e-4), `drop_factor`, `reverse` |
| P6 | stride 2 gives the same M to 0.1\|Δ\| (bias is not a step artifact) | 1.1e-5 | `stride_off` (stride 24: 3.6e-5) |
| P7 | floor of the rule at 0.4 rad on analytic data, three box positions | 0.2\|Δ\| = 2.2e-5 | `coarse_nodes` (tolerance 3.0: 5.2e-5), `reverse`, `z_off` |

The unmutated development run passes 10 of 10. Each of the seven mutations fails at least one check.

Real (code written after this file; every check can fail; the mutation is `--mutate=NAME` of `real`):

| id | check | bar | mutation, and its effect when written |
|---|---|---|---|
| R0 | G rebuilt from the star alone (`Gfac`) equals G of the winding run's recorded R_s at every node of every box | \|R_s − R_s'\| / \|R_s\| ≤ 1e-9 | `rate_off` (the other eigenvalue sets T), `g_const` (T frozen): fire by construction |
| R3a | the re-evaluation reproduces #527's cached D·exp(−i Im G) at every common node (locR boxes), same node set | relative 1e-8 (#527's W_BAR) | `old_off` (cached values × (1 + 1e-6)): fires by construction |
| R5 | floor of the rule on each box's real nodes: M of (s − z0) e^(cs) (c = 0.4 + 0.2i, analytic) | reported, floor_box | none |
| R5b | planted with the real residual: M of (s − z0)·e^(q_N) on the real nodes equals z0 + Δ_N, and the corrected one equals z0 | \|M − (z0 + Δ_N)\| ≤ floor_box (1 + 1e-6) + 1e-12 | `corr_off` (wrong sign of the correction): fires by construction |
| R1 | P-B: \|Δ_B\| / \|M_plain − z0\| in [0.5, 2] on 2 or more boxes of locR, A, B, BA, BB, S2, strips (count-0 boxes: \|M_plain\|) | factor 2 | `g_const`, `rate_off` change Δ_B |
| R2 | P-B correction D_cached·e^(−Re G) puts M within the bar of z0 (count 1) or of 0 (count 0) | bar_M = max(0.1\|M_plain − z0\|, 2 floor_box) | `z0_off` (z0 + 5e-5) |
| R3 | P-N: \|Δ_N\| / \|M_plain − z0\| in [0.5, 2] on 2 or more boxes; direction (angle of Δ_N / obs) reported | factor 2 | `lg_off` (lg = 0, which is P-B), `lg_90` (lg × 0.9) |
| R3c | P-N correction D_cached·e^(lg − Re G): \|M_N − z0\| (count 1) or \|M_N\| (count 0) | bar_M as in R2 | `lg_off`, `lg_90`, `z0_off`, `reverse` (winding −1), `stride_off` |
| R4 | second contour: R3c on S2 and on the three strips (other nodes, other stars) | bar_M | as R3c |

Acceptance of the issue: a named cause predicts the bias on two boxes within a factor 2 (R3 holds on 2 or more boxes, with R3c on those boxes), and a fallback recovers a planted
zero the scan misses. If R3 or R3c fails on the real boxes, no cause is named, step 4 does not run, and the closing comment reports R1 to R4. Direction
and ratio are both quoted. If R3 holds with R3c failing, the residual is read against the residual list above and no cause is named.

Mutation effects of the real checks are computed on the development box before the real boxes are read: the checks of R0, R3a, R5b and the
arithmetic of R1 to R3c run on it with every mutation (the box holds no zero and its area is 1e-9, so the bias there is far below the bars: R1 to R3c
are not acceptance data on it, only R0, R3a, R5b are).

Step 4 (conditional on the acceptance above; to be declared in an addendum to this file before it runs): F1 starts the secant of #527's polish route
(`attempt(2, A0, g, p, mut, limit, False, scan=False)`) from the corrected moment of locR-BA, scan off, and must reach z0 within 1e-8 in no more evaluations than #527's
polish route (14); the planted control `plant --noscan` must recover PLANT_MISS = −2.1e-4 + 5e-5i (scan off, a planted zero the scan misses) with the fallback
start. Mutations `fb_off` (start from the plain moment) and `start_other` (start 2.5e-5 away).

## Layout

```
README.md          this file
scripts/           env539.sh (environment)
cache_loc/ cache_strip/ cache_dev/   copies of I527-rpi5's contour caches (read-only inputs, sha256 in originals_I527.sha256)
runs/              history and polished root of I527 (inputs), predict539_h538.json, later the records of the runs
logs/ done/ lists/ one log and one exit status per job (a log is never overwritten)
dev/               development logs (planted dev3, dev4)
trash_dev1/ trash_dev2/   superseded development logs (kept, not used)
```

## Addendum 1 (written after the development box ran and before any real box was read)

Status at this point: official planted run done (`logs/planted539_*.log`, `done/planted539_*.rc`: unmutated 10 of 10, rc 0; each of the seven mutations
fails at least one check, rc 1; same numbers as the development logs). The wrapper's pilot is running on locR-BA (hardest case: the one #527 polished
from) and the development box. The development box finished with rc 0 and the stop condition (new value more than 1e-6 from #527's at a common node) did not fire.

`real --dev` on the development box (`dev/real539_dev_*.log`; a box with no zero inside and area 1e-9, so it is not acceptance data):

| mutation | result |
|---|---|
| none | R0 0.0, R3a 1.4e-14 (100 of 108 nodes in common), R5b 7.4e-13 (floor 7.4e-13): 3 of 3 |
| `rate_off` | R0 fires (6.7e-1, bar 1e-9) |
| `g_const` | R0 fires (1.25e-2) |
| `old_off` | R3a fires (1.0e-6, bar 1e-8) |
| `reverse` | R5b fires (4.7e-7) |
| `stride_off` | R5b fires (1.0e-7) |
| `corr_off` | R5b fires (4.7e-7) |
| `lg_off`, `lg_90` | no R0/R3a/R5b effect by design; the P-N correction error rises from 7.1e-8 to 8.0e-6 and 7.4e-7 (bar_M there 1.7e-8) |
| `z0_off` | no effect on this box (z0 is outside it); its effect is on the boxes holding z0 and is by construction |

A bug found in development and fixed before the log above (not after real data): R5b first removed the planted factor from a function that did not carry it.
The first log is kept in `dev/trash_real_dev0/`.

The development box also shows (quoted before the real boxes are read, so it is a prediction for them): Re G = 289 to 291 and lg = 325 to 328 on its contour, so lg
differs from Re G by a constant of about 36 and q_N = Re G − lg varies by 0.037 along it (Re G itself by 2). P-B overshoots the observed bias there 47 times.
P-N's Δ_N is 1.42 times the observed bias, 4.4° off in direction, and the corrected moment keeps 7.1e-8 of the observed 1.67e-7. P-N would pass R3 on this box and
fail R3c (bar_M 1.7e-8). Expected on the real boxes before reading them: R1 and R2 fail, R3 passes, R3c fails by a factor of the same order (the remainder
is then something outside P-N, read against the residual list above); R4 then reports not named. These expectations are hypotheses, not bars.

How the counts are quoted: every box has its plain run (`--plant`), and S2 (a new contour) also its `misplant` and `reverse` runs, on one cache. The old
boxes' counts are #527's and are reproduced by the same nodes (R3a). Order of the real runs: pilot pair (dev, locR-BA), then two queue workers (`lists/rA.txt`,
`lists/rB.txt`). `real` is run on a box only after its log shows rc 0 and `RESULT`/`PLANTED` lines.
