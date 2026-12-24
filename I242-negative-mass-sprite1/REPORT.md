# Report on #242: polar modes of the black universes in the complex W plane

Worktree `~/w242` (main at 3879bec). Run 2026-12-23 23:26 to 2026-12-24 00:56 UTC on the sprite, 4 processes at most, `nice -n 10`.
Nothing committed or pushed. Raw folder `~/out242/raw/I242-negative-mass-sprite1/` (README first). Design: `~/out242/DESIGN.md`, saved
at 23:42 UTC, before the planted and member runs; `DESIGN_with_amendments.md` has A1 to A3, the note A1 to A7.

## Answer

**No zero of the polar ℓ = 1 or ℓ = 2 determinant lies in Re W in [0.01, 8], |Im W| ≤ 8, at any of the 20 black universes.** The
argument-principle winding is 0 at both contour resolutions for all 40 problems at R1, and at R2 for the declared subset (c = −10, −3,
−1.5, −1, −0.5, −0.3, −0.1, −0.01, both ℓ). It equals #218's real-root count (0). The Ellis row (c = 0) is also 0, and so are six R1 problems at
|Im W| ≤ 16. c = −1 is a separate row, conditional on the horizon condition (#249). *Numerical evidence.*

**The issue's control is not met as stated.** Under #218's `L_sign` at c = −0.3, ℓ = 2 the winding is **12**, not ≥ 23. The 12 are the six
flagged dips of #218 (W = 0.026517, 0.091131, 0.273660, 0.660853, 1.285586, 2.121052), each a double zero (winding 2 in a ±3 % rectangle);
no zero with Im W > 0.02. The other 11 of #218's 23 are sign changes of `polar.py`'s determinant at which it does not vanish (|D| = 0.007 to 0.64, ten of them). I did not
loosen anything; the discrepancy is in `polar_complex.md` 2.4 and 2.5.

Two findings that change how #218's determinant should be read (neither alters #218's real counts, which the complex count confirms):
`polar.py` normalizes the ℓ = 2 ingoing vector of exponent −1 + μ by a component that is exactly zero, and that vector's frame has a **simple pole at W = κ = A′(ρ_h)/2**
(inside the contour for every member). Both are handled here and not changed in `polar.py`.

## Acceptance criteria

| criterion | result |
|---|---|
| Reproduce a stored #218 count through `polar.py` unchanged; `polar.py planted`; one control | R0: determinants at W = 0.01, 0.1, 1, 3, 8, c = −0.3, ℓ = 1, 2, R2, equal to the stored ones exactly. `polar.py planted`: 7 PASS (exit 0). The control `L_sign` through `polar.py` R1: 23 (11 sign changes + 6 dips x 2), as in #218 |
| Planted: Ellis QNMs in a left half-plane contour | P-QNM, rotated contour, ±0.2 around W = −iω: ℓ = 2, 3, 4: N = 2 (degenerate pair) at both levels, 0 when shifted by +0.6; ℓ = 1: N = 1 and 0 (θ = 1.1, A5). Pass |
| Planted: the right-half-plane code | P-AP (synthetic, zeros and a pole): 5 against 5. P-RHP (Ellis, L = −1) **as declared: FAIL** (8 against 4: the declared truth used #218's P4, which searches W ≥ 0.2; the finite-difference code gives four bound states ≥ 0.01, 8). P-RHP2 (8): pass |
| Winding = real-root count (0) at two contour resolutions | 40 of 40 problems at R1 (levels 1 and 2), all N = 0, margin ≤ 8e-14, step ≤ 0.39 rad. R2 at 8 members (16 problems) and Ellis: N = 0. **First runs: 4 problems failed** (aliasing at c = −10, −0.01), fixed by A4, all 42 re-run |
| Control L < 0 changes the winding to #218's count | **Changes it (0 to 12), not to 23** (see Answer). 12 = 2 x the 6 flagged dips; no complex pair found. Not met as worded |
| R1 at 20 members, ℓ = 1, 2; R2 at ≥ 6 declared | 20 and 7 (+ c = −1 separately) |
| Divisor / pole inside the contour | Found: simple pole at W = κ of the ℓ = 2 ingoing frame, multiplied out; `no_divisor` gives N = −1. No pole for ℓ = 1 |
| c = −1 separately | own row, N = 0 both ℓ, R1 and R2, conditional on #249 |
| Every check can fail: mutations run once | 9 mutations: 7 fire (`ap_conj`, `ap_open`, `ap_coarse`, `qnm_L`, `no_divisor`, `rand_start`, `L_sign`); **2 do not**: `no_fastphase` (silent, N unchanged), `scale_sign` (no result in 600 s). `rand_start` first exited 0 until rule (e) was changed (A7) |

## Commands and exit codes

All from `notes/black_universe`, `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python -I`.

| command | exit |
|---|---|
| `polar.py planted` (unchanged) | 0 |
| inline: `polar.py` D at five W against `I218-dh610/results/polar_l{1,2}_-0.3_R2.json` | 0 (relative difference 0) |
| `polar_complex.py repro` | 0 |
| `polar_complex.py planted` | **1** (P-RHP as declared; 47 PASS, 1 FAIL) |
| `polar_complex.py checks` | 0 (28 PASS) |
| 42 jobs of `run_jobs.sh` (`count ELL c --res=both` at 8 members and Ellis, `--res=R1` at the rest) | all 0 |
| first-run jobs (before A4), `first_run/` | 38 x 0, 4 x **1** |
| `polar_complex.py report results/` | 0 |
| `polar_complex.py controls` | **1** (7 fire, `no_fastphase` and `scale_sign` do not) |
| `count 2 -0.3 --res=both --mutate=L_sign` | 1 (N = 12) |
| `dips 2 -0.3`, `locate 2 -0.3`, `lsign_compare` (all `--mutate=L_sign` except the last) | 0, 0, 0 |
| `count ELL c --res=R1 --height=16` at c = −10, −0.3, −0.01, ℓ = 1, 2 | 0 x 6 |

## What failed or disagrees

1. **#218's `L_sign` count of 23 is not reproduced** (12). Ten of its sign changes are discontinuities of `polar.py`'s determinant, one is noise at a double zero (7e-24). Cause not isolated;
   a random start frame and an unsigned final QR are the candidates, and a random start in the new code (`rand_start`) shows the same kind of sign change at the Ellis wormhole. For L = +6 the signs agree
   (D-SIGN, 8 problems), so #218's real counts stand.
2. **`polar.py` normalizes the ingoing exponent −1 + μ vector (ℓ = 2) by its K component, identically zero** (eigenvector (A′μ, 1, 0, 0)). Not corrected.
3. **Simple pole of the ℓ = 2 ingoing frame at W = κ** (μ = 1/2); not in `polar.md`. Multiplied out here.
4. **P-RHP, declared N = 4, fails**: the declared truth was wrong (A1). Both lines are in the output.
5. **First member runs failed rule (b)** at four problems (c = −10, −0.01; the phase z0^(nμ) was left in D); fixed by A4, all 42 re-run. The first runs are in `first_run/`.
6. **Design deviations**: D-START was run at 8 problems, not all 42; the design's `no_fastphase` and `scale_sign` predictions missed (silent; no result); the first planted ℓ = 1 contour (θ = 0.9) never finished
   (A5); the first `L_sign` control was inconsistent (A6, discarded); rule (e) was changed after `rand_start` exited 0 (A7). Section 1 of the note equals `DESIGN.md` except two cross-references and the κ range.

## Files (diff for review)

- new `notes/black_universe/polar_complex.md` (design first, then results), `polar_complex.py` (785 lines, imports `polar.py` and `stability.py` unchanged), `polar_complex_output.txt`
- one line added at the end of `polar.md` §7 (pointer, and the 12 against 23)
- `polar.py`, `bounce_complex.py` and everything else untouched. No tool or model is named in any file.

## Recommended follow-ups

1. **Correct #218's record**: the `L_sign` control count (23) and its description (`polar.md` Sec. 4), and the normalizing component of the −1 + μ vector in `polar.py`. Decide whether to re-run #218's counts through `polar_complex.py`'s determinant (cheap: 20 to 90 s per problem at R1).
2. **Widen the contour** if the claim is to be "no growing mode": the strip 0 < Re W < 0.01 (the continuum edge), Re W > 8 and |Im W| > 16 are not covered; a larger contour at R1 costs about the same per node.
3. **#249**: the c = −1 row depends on the horizon condition at ρ_h = 0; once #249 settles it, the row can join the tally or be redone.
4. **Isolate the cause of the sign changes** of `polar.py`'s determinant under `L_sign` (random start against unsigned QR) with the same seed pair, to say whether `polar.py` can give false negatives, not only false positives.
5. **Independent cross-check** of one count by a method that shares no code (a Chebyshev or complex-scaled eigenvalue problem for the ℓ = 2 system at one member), as was done for the M-AdS modes in #218. Not done here.
6. Apply the same start-frame and divisor analysis to #236's determinants if they share the random start.
