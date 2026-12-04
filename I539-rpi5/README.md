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

## Addendum 2 (written after the official real run was read; before P-X is computed on any box, and before N1 and N2 are evaluated)

### What the official run says (logs/real539_none.log, runs/real539_none.json, rc 1 as declared checks fail)

All nine contours are recorded (rc 0, planted difference +1 each; counts: locR 1, A 0, B 1, BA 1, BB 0, S2 1, strips 0, 0, 0).
R0, R3a (max 1.1e-13 over 9 boxes) and R5b pass. R1 and R2 fail: Δ_B is 61 to 412 times the observed bias. R3 passes on 9 of 9 boxes (|Δ_N| / obs 1.13 to 1.75).
R3c passes on 3 of 9 (the three strips, whose quadrature floor 6e-5 is as large as their bias; on every locR box and S2 the correction error is 0.5 to 2.2 of the bias).
R4 fails (S2). By the acceptance written above, **no cause is named: P-N gets the size and not the direction** (angle of Δ_N / obs: −33, −24, −68, −39, +163, −25 degrees on
locR, A, B, BA, BB, S2). Step 4 does not run on that basis. Mutations on the real boxes (logs/real539_<mut>.log): `rate_off`, `g_const` fire R0; `old_off` fires R3a;
`reverse`, `stride_off`, `corr_off` fire R5b; `lg_off`, `lg_90` fire R3 (0 of 9); `z0_off` changes numbers only (R3c fails unmutated, so it cannot flip). `stride_off` makes
ACC pass by inflating the floor to 3.8e-4, above the bias: a floor above the bias passes anything, which is the strips' situation too.

### Observed after reading (post hoc; not checks; script `compact_polar_moment539_describe.py`, log logs/describe539.log)

1. ρ := obs − Δ_N (what P-N leaves) is, per unit area, nearly one complex number on the six boxes at 1.01265: mean +30.6 + 11.0i, largest deviation 27% of it, argument 18° to 22°
   (Δ_N per unit area varies by 88%). Observed bias is additive over the bisection of locR to 3.4e-3 (A + B) and 2.3e-3 (BA + BB), by the contour construction.
2. ρ = c·Δ(ln R_s) with one complex c: c = ρ / Δ(ln R_s) is +2.03 − 0.24i on locR, A, B, BA, BB, S2 (largest deviation from the mean 0.024, 1%), and 1.89 to 2.01 (−0.1 to −0.27i)
   on the three strips of other stars. R_s = R_c + T(s) e^(−iθ) is the recorded start of the scalar plane; ln R_s is non-holomorphic only through T. This is the residual
   "power-law term c·ln(R_s/r_m) through T(s)" that the P-N paragraph above lists as not covered.
3. The vacuum Jacobian alone (no D, no fit; first run exploratory in the scratchpad, the log of record is `logs/asym539.log` from `compact_polar_moment539.py asym`) has decaying
   eigenvalues λ → −k₊ + a₁/r and λ → −k₋ + a₂/r with a₁ → −0.98 and a₂ → −1.00 + 0.20i at s = z0 (r = 3840 and 15360). Then c = −(a₁ + a₂) = 1.98 − 0.20i, which is
   3.1% from the fitted 2.03 − 0.24i. Seen before this declaration, so the exact-integral version below is a prediction only in the sense of the numbers it must reproduce.

### P-X (derivation; no fitted parameter)

The scalar plane starts from the decaying eigenvectors at R_s and is transported inward. Write F_un(s) = Φ(s, R_s(s)) with Φ holomorphic in both arguments, and
∂ ln Φ / ∂R = −(λ₁ + λ₂)(R; s) (the amplitude of a solution of unit start amplitude at R, carried to the match point). Then
ln F_un = ln Φ(s, R_c) + ∫_{R_c}^{R_s(s)} −(λ₁ + λ₂) dR, and with G = (k₊ + k₋)(R_s − R_c) + G_h(s), G_h holomorphic,

    D_cached = D e^(−i Im G) = [Φ(s, R_c) e^(−G_h)] · exp( Re G − lg + Ĩ ),     Ĩ(s) = −∫_{R_c}^{R_s(s)} (λ₁ + λ₂ + k₊ + k₋) dR  (complex).

The bracket is holomorphic. So q_X := Re G − lg + Ĩ is the whole non-holomorphic factor, Δ_X = Δ(q_X) = Δ_N + Δ(Ĩ), and the correction is D_cached · e^(−q_X). λ₁, λ₂ are the
eigenvalues of `P._Jvac(R, s)[2:,2:]` nearest −k₊ and −k₋, the integral is Gauss–Legendre (48 points, checked against 32) on the straight path R_c → R_s, R_s from the recorded node.
Asymptotically Ĩ → c ln(R_s / R_c) with c = −(a₁ + a₂). What P-X assumes (named so a miss can be read): the start eigenvectors' normalization and phase add no non-holomorphic factor
beyond what lg removes; the O(1/R) terms of λ are enough through the integral; Φ(s, R_c) has no zero or pole in a box beyond z0. What Ĩ shares with the code under test: `_Jvac`
(the exterior equations); it shares none of the transport, QR or determinant code.

Expected before the run (a hypothesis, not a bar): the exact integral differs from c_asym ln(R_s/R_c) only by O(1/R_s) terms, so errX / |ρ| of order 3% (the c_asym–c_fit difference),
i.e. errX below bar_M on all six boxes at 1.01265 (locR 1e-5 of 4.9e-5, A 6e-6 of 4.0e-5, B 4e-6 of 1.1e-5, BA 2e-6 of 1.1e-5, BB 2e-6 of 2.9e-6, S2 1e-6 of 7.0e-6).

### Held-out boxes (new evaluations; geometry fixed here, before any count of them)

α₀ = 1.01265, plain run with the planted zero at (x0 + 0.25 Δx, y1 − 0.25 Δy), the S2 recipe (`lists/rX.txt`, commands from `compact_polar_moment539.py jobs --new`):

| box | Re s | Im s | area | position |
|---|---|---|---|---|
| N1 | [1e-6, 2e-3] | [0.3235, 0.32475] | 2.5e-6 | above locR |
| N2 | [1e-6, 2e-3] | [0.31725, 0.3185] | 2.5e-6 | below locR (above the k₋ branch point, Im s = 0.3138) |

Neither is read before both are recorded. Count expected 0 (no zero is known there); a count other than 0 is a finding, reported, and removes that box from X2.

### Checks X0 to X5 (code written after this addendum; `real --box ... --px`, and `planted_x` for X0)

| id | check | bar | mutation, effect when written |
|---|---|---|---|
| X0 | Ĩ by the routine on synthetic λ_j = −k_j + a_j/R (a₁ = −0.98, a₂ = −1.0 + 0.2i, complex R_s) equals (1.98 − 0.2i) ln(R_s/R_c) | 1e-10 relative | `x_sign` (Ĩ → −Ĩ): fires by construction |
| X0b | quadrature converged: 32 against 48 points on every node of every real box | 1e-9 relative on Ĩ | none |
| X5 | planted on the real nodes: M of (s − z0) e^(q_X) = z0 + Δ_X, and the corrected one = z0 (as R5b, with the complex q_X) | floor_box (1 + 1e-6) + 1e-12 | `corr_off`: fires by construction |
| X1 | P-X correction D_cached · e^(−q_X) puts M within bar_M of z0 (count 1) or 0 (count 0) on each of locR, A, B, BA, BB, S2 | bar_M = max(0.1 obs, 2 floor_box) | `x_off` (Ĩ = 0, which is P-N): fails as R3c did, 0 of 6; `x_sign`: error 2|Δ(Ĩ)|, 0 of 6; `x_c80` (Ĩ × 0.8): error 0.2|ρ|, from the table above 5 or 6 of 6 fail |
| X2 | the same on N1 and N2 (held out; boxes with count 0) | bar_M | as X1 |
| X4 | the same on the three strips: reported, not acceptance (floor 6e-5 as large as the bias) | bar_M | as X1 |

Acceptance of P-X (named cause): X0, X0b, X5 pass, X1 holds on all six boxes, X2 holds on every held-out box with count 0 (at least one). Direction and the ratio |Δ_X| / obs are quoted.
If it holds, step 4 is declared in an addendum 3 before it runs; if X1 or X2 fails, no cause is named and step 4 does not run. The status of a pass: numerical evidence, the *form*
of Ĩ suggested by the data read before this addendum, no parameter fitted, N1 and N2 not read when it was declared.

Mutation effects are computed on the development box (X0, X5; X1 arithmetic) before the held-out boxes are read; the effects quoted for X1 above are from the numbers of the official run.

## Addendum 3 (written after run 1 of addendum 2 was read; before any run with the changed integrator)

### Run 1 as declared (logs/real539x_*.log, runs/real539x_*.json, logs/planted539x_*.log; code `compact_polar_moment539.py` at the commit named in the notes)

N1 and N2 were evaluated first (rc 0 each, 18 and 15 min, count 0 and 0, planted difference +1 each; `logs/N1_a1.01265.log`, `logs/N2_a1.01265.log`), then read together.

| check | run 1 | note |
|---|---|---|
| X0 (`planted_x`, 5 complex R_s) | PASS, worst 6.7e-15 (bar 1e-10) | `x_sign`: FAIL, 2.0, as declared |
| X0b (32 against 48 points) | **FAIL**, max 2.36e-06 (bar 1e-9) on strip 1.0125 | the next box is 8.8e-12 (N2); the six boxes of 1.01265 and N1 are at most 1.5e-13 |
| X5 | PASS | `corr_off`: FAIL (max 9.8e-4 against floors of at most 6e-5) |
| X1, six boxes of 1.01265 | PASS 6 of 6, error 0.08e-6 to 0.75e-6 against bars 2.9e-6 to 4.9e-5; ratio \|Δ_X\|/obs 0.995 to 1.000, angle ≤ 0.2° | `x_off` 0 of 6, `x_sign` 0 of 6, `x_c80` 0 of 6 |
| X2, held out N1, N2 (count 0) | PASS 2 of 2: N1 error 1.9e-7 (obs 2.17e-5, bar 2.2e-6, ratio 1.003, 0.5°), N2 error 6.4e-7 (obs 2.16e-4, bar 2.2e-5, ratio 1.000, −0.2°) | `x_off`, `x_sign`, `x_c80` 0 of 2 each; P-N alone on N1: ratio 2.76, angle 71° |
| X4, strips (not acceptance) | errors 2.8e-6, 1.4e-6, 4.9e-8 against floors 6.1e-5, 6.1e-5, 3.3e-5 | ratios 0.987, 0.981, 0.999 |

**By the acceptance declared in addendum 2, P-X is not named: X0b fails.** The failure is the integrator, not the physics (below), and it is reported as a failure.

### Why X0b failed (scripts/x0b_diag539.py, logs/x0b_diag539.log)

On strip 1.0125 the start R_s of the scalar plane runs to |R_s| = 1553 while R_c = 60. At the worst node the 48-point rule differs from a 96-point rule by 2.75e-8 (relative),
so 48 points are not converged to 1e-9 there; the 32-against-48 difference 2.36e-6 is the 32-point rule's error. f·R varies on the scale of R_c at the start of the path
(−2.05 + 2.04i at R_c, −2.12 + 0.63i at u = 0.125) and a straight-path Gauss–Legendre rule of fixed order resolves that slowly when |R_s − R_c| / R_c is 25.
The eigenvalue order is not at fault: along the path the two decaying Re(e λ) stay at −0.77 and −0.03, the third eigenvalue crosses zero but is not selected.

### Change, declared now (an integrator, not a bar)

Ĩ is integrated by Gauss–Legendre on dyadic panels in u (breakpoints 0, 2^-8, 2^-7, …, 1/2, 1: nine panels) of the same straight path, 16 points per panel; X0b compares it
with 12 points per panel. **The bar stays 1e-9, on every node of every real box (strips included); no box, bar or other check changes.** Development numbers
(scripts/comp_dev539.py, dev/comp_dev539.log, six strip-1.0125 nodes with the largest run-1 differences): 12 against 16 points differ by 1.1e-13 (error against a 40-point,
12-breakpoint reference 1.1e-13). Development run on the development box and strip 1.0125 (dev/real539y_dev_*.log): X0b 3.5e-13, X5 PASS, errors of P-X unchanged
(strip 1.0125: 2.839e-06 as in run 1); mutation `quad_coarse` (3 against 4 points per panel) fires X0b, 1.4e-5. The `--quad gl` default reproduces run 1 line for line.

Run 2 = `scripts/real_px2.sh`: `real --px --quad comp` plain, `x_off`, `x_sign`, `x_c80`, `corr_off`, `quad_coarse` (logs/real539y_*.log) and `planted_x --quad comp` plain and `x_sign`
(logs/planted539y_*.log). Acceptance of run 2 is the acceptance of addendum 2 unchanged (X0, X0b, X5, X1 on the six, X2 on the count-0 held-out boxes). Both runs are reported: run 1 failed
X0b, run 2 passing is a pass of the same check with a different integrator, declared after run 1's failure. If run 2 passes, step 4 is declared in an addendum 4 before it runs.

### Observations after reading run 1 (post hoc; not checks)

1. c_fit = (obs − Δ_N)/Δ(ln R_s) is +2.028 − 0.244i, +2.040 − 0.260i, +2.035 − 0.227i, +2.039 − 0.241i, +2.031 − 0.217i, +2.022 − 0.239i on the six boxes, +2.030 − 0.208i on N1 and
   +2.058 − 0.304i on N2: the exact integral gives −R_s f(R_s) at the local R_s, not c_asym = 1.984 − 0.195i (exact Ĩ / ln(R_s/R_c) at z0 is 2.044 − 0.383i; the effective c at |R_s| ≈ 580 is ≈ 2.0 − 0.24i
   because a₂ = r(λ₂ + k₋) is 0.2 + 29/r · i).
2. On the development box (star 1.0119, never used for the form of Ĩ) P-X predicts the bias to 0.1 % (ratio 1.001) and corrects the moment to 2.4e-10 against obs 1.7e-7 and floor 7.4e-13.
3. Corrected errors sit at 1e-7 to 7.5e-7, about the box floors (floor locR 2.1e-6, BA 3.3e-7, S2 1.1e-7): P-X removes the bias to the level the quadrature can measure.

## Addendum 4 (written after run 2 of addendum 3 passed and after the development runs below; before any official run of the fallback)

### Run 2 (addendum 3), as read

All 7 real checks pass (X0b 3.5e-13, X5, X1 6 of 6 with errors 0.08e-6 to 0.75e-6, X2 2 of 2 with N1 1.9e-7 and N2 6.4e-7); `planted_x --quad comp` passes (1.7e-16), `x_sign` fails (2.0); `x_off`, `x_sign`
and `x_c80` fail X1 (0 of 6) and X2 (0 of 2), `corr_off` fails X5, `quad_coarse` fails X0b (1.4e-5). Logs `logs/real539y_*.log`, `logs/planted539y_*.log`, exit statuses `done/*539y_*.rc`.
Run 1 of addendum 2 failed X0b (addendum 3). **The named cause is P-X, accepted on run 2 (same checks as run 1 with the integrator of addendum 3).**

### Step 4: what is declared

Code: `compact_polar_moment539_fallback.py` (branch commit named in the notes), importing #527's script, hence #517's `attempt`, unchanged. The track is not edited.

- **Wrapper** `with_fallback`: run `R.attempt(2, A0, g_scan, plant, None, limit, False, scan=True)`. The attempt *fails* (the track's own acceptance of a scanned star: #517's bars and NP-scan and NP-fit) if its status is not
  converged, its bars fail, the scan stopped on the grid's edge, the secant moved the scan's estimate by more than 1e-8, or a qualifying round's fit ratio exceeds 0.5. A failed attempt has no accepted root; the
  fallback replaces it by `R.attempt(2, A0, g, plant, None, limit, False, scan=False)`, the secant alone, from `g` = the corrected moment MX of the count-1 box locR-BA (`runs/real539y_none.json`, from D exp(-q_X) alone; z0 does not enter).
- **F1 (real zero, 1.01265)**: the secant alone from MX of locR-BA. F1a the root equals #527's polished root 1.3568958792009093e-4 + 0.3210888257195005i within 1e-8, converged, bars; F1b at most 14 evaluations; F1c the star is the one labeled.
  Not independent of #527's root in the track and the D (same secant, same D); independent in its start: #527's polish started from the uncorrected moment. Mutation `start_other` (start 6e-3 i above the corrected moment): must fail F1a and F1b.
- **F2 (planted zero the scan misses)**: #527's `make_plant(+)` at 1.01265 (p = +3e-5 + 0.32721001524i), the scan started 2.5e-3 *i* below p (miss `0,-2.5e-3`; the scan reaches 1.2e-3 by six recentrings) and, as a second geometry, 2.5e-3 *i* above (`0,+2.5e-3`).
  F2a the first attempt fails the acceptance above; F2b the accepted root is the fallback's and equals p within 1e-9 (converged, bars); F2c the fallback secant needs at most 14 evaluations; F2d the star is the one labeled.
  The fallback's start is p + eps, eps = MX(locR-BA) - polished root = 5.98e-7: the planted analog of the corrected moment's error, **not a moment of the planted function** (no contour of it is run); the moment correction itself is X1 and X2.
  Mutations (run on the `-` miss, reusing its first attempt through `--first`, since a mutation of the fallback does not change the attempt before it): `fb_off` (no fallback: no accepted root) must fail F2b, F2c;
  `start_other` (fallback start 6e-3 i from p + eps) must fail F2b, F2c.
- **F3 (comparison, real and planted `-`)**: the secant from the corrected start needs fewer evaluations than from the uncorrected moment (`start_raw`, 1.06e-4 from the root); both arms converged within the bars. Mutation `same` (the corrected arm replaced by the raw one) must fail.

### Development runs of step 4 (before this declaration; dev/fb539_dev_*.log, scripts/fb_dev.sh; none is an acceptance run)

| run | result |
|---|---|
| real, corrected start (5.98e-7 from the root) | s = z0 to 6.1e-16, 6 evaluations, 54 s |
| real, `start_raw` (1.06e-4) | s = z0 to 5.0e-16, 14 evaluations |
| real, `start_other` (6e-3) | 42 evaluations, not converged within the bars, 7.7e-3 from z0: F1a, F1b fail |
| planted, scan miss `2.5e-3, 0` | the scan stops on the edge (105 evaluations, 730 s), the secant from the scan's end reaches p (32 evaluations, error 7e-21): the attempt fails the acceptance but recovers p: **not used** |
| planted, miss `0, -2.5e-3` | edge, 98 scan evaluations, 783 s; secant ends 1.52e-3 from p, bars False; fallback p to 0, 6 evaluations |
| planted, miss `0, +2.5e-3` | edge, 114 scan evaluations, 818 s; secant ends 3.66e-3 from p, bars False; fallback p to 0, 6 evaluations |
| planted `-`, `fb_off` | F2b, F2c fail |
| planted `-`, `start_other` | 42 evaluations, 8.9e-3 from p: F2b, F2c fail |
| planted `-`, `start_raw` | p to 0, 10 evaluations: passes F2b, F2c (14), F3 compares 6 against 10 |
| `compare`, plain and `same` | plain 2 of 2 (6 against 14, 6 against 10); `same` 0 of 2 |

The two misses used are the ones whose first attempt ends far from p, as #527's real scan restart did (edge, 42 evaluations, not converged). `start_raw` does not fail F1b or F2c (it reaches the root in 14 and 10 evaluations): it is the comparison arm of F3, not a mutation of F1 or F2.

### Acceptance of step 4

F1a to F1c; F2a to F2d on both misses; F3 on both zeros; each named mutation fails the checks written above. Official runs: `scripts/run_fb.sh A` and `B` (logs `logs/fb539_*.log`, records `runs/fb539_*.json`, `done/fb539_*.rc`),
then `compare` on the plain and `same` records (logs `logs/fb539_compare.log`, `logs/fb539_compare_same.log`).

### Proposed change to the track (a diff for the note; not applied)

At the step that today ends in `GIVEN UP/LOST ... nonconv`, call `with_fallback` and treat its accepted root as the star's root; the wrapper is the only new code.

## Result of addendum 4 (official runs of `scripts/run_fb.sh A` and `B`, `compare`; written after they finished)

All declared checks of step 4 hold as declared. Logs `logs/fb539_*.log`, records `runs/fb539_*.json`, exit statuses `done/fb539_*.rc`.

| run | result | rc |
|---|---|---|
| real, corrected start (`fb539_real`) | F1a to F1c 3 of 3: root = z0 to 6.1e-16, 6 evaluations | 0 |
| real, `start_other` | 1 of 3: F1a (7.7e-3 off) and F1b (42 evaluations) fire | 1 |
| real, `start_raw` (comparison arm) | 3 of 3, 14 evaluations (meets the bar, as written in addendum 4) | 0 |
| planted, miss (0, -2.5e-3) | F2a to F2d 4 of 4: first attempt 1.52e-3 off on the edge, fallback p to 0 in 6 evaluations | 0 |
| planted (0, -2.5e-3), `fb_off`, `start_other` | 2 of 4 each (F2b, F2c fire) | 1, 1 |
| planted (0, -2.5e-3), `start_raw` | 4 of 4, 10 evaluations | 0 |
| planted, miss (0, +2.5e-3) | 4 of 4: first attempt 3.66e-3 off on the edge, fallback p to 0 in 6 evaluations | 0 |
| `compare` plain, `same` | F3 2 of 2 (6 against 14, 6 against 10); `same` 0 of 2 | 0, 1 |

`scripts/repro539.py` (not declared in the addenda; written after run 2): the nine boxes common to run 0 and run 2 hold identical M, obs_c, dN and wind (difference 0, bar 0); `--mutate=perturb` fires.
`scripts/record539.sh` collates every log into the output of record; `graph/graph_ratios539.py` draws the ratios |Delta| / obs of P-B, P-N and P-X (`graph/ratios539.svg`, parsed as XML, not viewed).
`scripts/run_fb.sh` and `scripts/fb_dev.sh` are the launchers of step 4; `scripts/launch_I539.sh`, `real_*.sh`, `planted_all.sh` those of the earlier steps.
Elapsed 16:11 to about 20:10 PST on 2026-12-03, at most two processes, nice 10; no contour past 23 min.
