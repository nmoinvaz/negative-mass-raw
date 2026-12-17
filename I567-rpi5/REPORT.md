# I567-rpi5: c03 through the branch point on the k sheet (report)

Machine rpi5-ubuntu, issue https://github.com/nmoinvaz/negative-mass/issues/567. Code: branch `wip/i567-ksheet`, commit 18fa50d (the run of record used
`ksheet567.py` at 318571c and `ksheet567_box.py` at 2f79795). Every number below is in `REPORT_tables.md` (written by `ksheet567_report.py` from `runs/`);
the graph is `ksheet567.svg` (`ksheet567_graph.py`). The checks, bars and `--mutate=` names were written in `README.md` before each run; the amendments
(1 to 5) say what changed and why. Status words: *numerical evidence* throughout (one determinant D, #6's code), no theorem.

## Answer

c03 passes through the branch point k = 0 (x = a^2 - b^2 = 0 at alpha_0 = 1.124788, Im s = 1 - omega) with Re s > 0 and no sign change there.
Re s then changes sign by a flip of a = Re k at b > 0 between alpha_0 = 1.11556 and 1.11557, at Im s / (1 - omega) = 1.0431, above the threshold.
P4 is supported (11 of 11 determinate stars below 1 - omega are growing) and P2 is consistent (one bracket, both ends above 1 - omega).

## Acceptance

| check | bar | result | verdict |
|---|---|---|---|
| Planted T1 to T8, clean selftest | all pass | 8 of 8 | PASS |
| Planted mutations (8: `eta_sign` `swap_ab` `no_theta` `s_plane` `start_shift` `variant_noop` `no_cone` `no_retry`) | each fires its listed checks | 8 of 8 fired | PASS |
| Control C1 (s1 roots at 1.0128, 1.0125, 1.0122 against #520) | abs(s - stored) <= 1e-7 | 1.6e-15, 3.4e-16, 1.2e-15 | PASS |
| Control C2 (s1 bracket inside (1.0125, 1.0126)) | width <= 2e-5 | [1.01253, 1.01254], 1.0e-5 | PASS |
| Control C3 (flip of a, above 1 - omega) | ratio > 1 at both ends | 1.034217 / 1.035235 | PASS |
| Control mutations `ctrl_offset`, `swap_ab` | fire C1, C3 | both fired | PASS |
| R0 start of c03 at 1.1281 | abs(s - stored) <= 1e-8 | 8.1e-14 | PASS |
| R0 start of the extension at 1.11741 (Amendment 4 route) | abs(s - stored) <= 1e-8 | 3.2e-14 | PASS |
| R1 to R4 at each of 38 accepted stars (the anchor 1.11741 re-solved once more, not counted twice) | abs(D) <= 1e-8, variants <= 1e-9, star identity ok | max abs(D) 2.6e-10, max variant spread 4.6e-14, identity ok at all | PASS |
| c03 reaches 1.115 | no LOST | reached 1.11500 (Amendment 4 needed, see Failures) | PASS |
| Box selftest N1a, N1b, N1c, N2, N0, NP | counts 1, 1, 1, 2, 0, 0 | all as planted | PASS |
| Box mutations `box_shift`, `box_coarse` | fire N1a N1b N1c N2; N2 | both fired (`box_coarse` after one redefinition, see Failures) | PASS |
| B1 box counts at both ends of the bracket | count 1, max step <= pi/3 | +1.000000 at 1.11556 and 1.11557, steps 1.033 and 1.046 | PASS |
| **P4** (Re s > 0 until Im s reaches 1 - omega) | no decaying star below 1 - omega | 11 growing, 0 decaying, 0 undetermined | **SUPPORTED** |
| **P2** (a sign change only at or above 1 - omega) | bracket above 1 - omega | [1.11556, 1.11557], ratios 1.043117 / 1.043067 | **consistent (R-A)** |
| T agrees with the root rule below 1 - omega | same class | 5 of 5 growing (tau -1); T did not run at the other 6 (gap < 3e-4) | PASS on 5, NOT RUN on 6 |
| E energy balance (E1 within 5 %, settled spread <= 0.01) | per star | PASS at 1.12810 only; fail or no claim at 1.12640, 1.12558, 1.12518; crash 1.12498; blocked at 6 | **FAIL at 4 of 5 run, 6 blocked** |
| C (#556 R1 record) | PASS | PASS at 5 (1.12810 to 1.12498); exit 1 at 6 (1.12488 to 1.12479) | PASS on 5, FAIL on 6 |

## Stars (full table in `REPORT_tables.md`)

| Im s / (1 - omega) | stars | Re s | class |
|---|---|---|---|
| 0.9859 to 0.99999 (11 stars, alpha_0 1.12810 to 1.12479) | 11 | +3.8e-8 to +4.6e-8 | growing |
| 1.00003 to 1.0401 (19 stars, 1.12478 to 1.11617, through x = 0 at 1.124788) | 19 | +4.6e-8 to +6.9e-8, falling to +5.3e-8 at 1.11617 | growing |
| 1.04297 to 1.04307 (1.11559 to 1.11557) | 3 | +4.1e-9, +2.7e-9, +1.2e-9 | growing |
| 1.04312 to 1.04591 (1.11556 to 1.11500) | 5 | -2.3e-10, -6.4e-9, -1.8e-8, -4.9e-8, -1.4e-7 | decaying |

Re s varies smoothly through x = 0: +4.5992e-8 at 1.12479 (x +1.1e-5) and +4.6019e-8 at 1.12478 (x -3.9e-5). The sign change is a flip of a (a from +5.7e-9
to -1.1e-9 over 1e-5 in alpha_0, b = 0.2235), so Re s (= a b to leading order, eta = 2 a b = 2 Re s) changes sign with a, while x = a^2 - b^2 stays at -0.05. For comparison s1's crossing sat at 1.0342
to 1.0352 (the control, same flip of a).

## The sign change

- Kind: flip of `a` at b > 0 (the zero crosses the imaginary k axis at b = 0.2236, above k = 0), the kind the read-before-run rule R-A assigns to "above 1 - omega".
- Location: between 1.11556 (Re s -2.33e-10) and 1.11557 (Re s +1.235e-9). Over the five stars near it Re s is linear in alpha_0 with d(Re s) / d(alpha_0) = +1.4e-4 to +1.5e-4, so the
  zero of Re s lies near 1.115562 (a linear interpolation between the two ends, not a measurement).
- Box counts (Amendment 5): the winding number of D on a square of half-width 5e-4 about the root is +1.000000 at both ends, with 61 and 62 nodes, largest phase step
  1.033 and 1.046 against the bar 1.0472, one refinement pass. So one net zero (zeros minus poles) lies inside the box at both ends. The count does not exclude a
  zero-pole pair inside the box (the planted NP shows a pair counts 0), and it is not the R and L half-box count of #565 (Amendment 5 says why).
- Error bar: the variant spread of s at the bracket stars is 1e-15 to 4e-15 (a spread over numerical choices of the ray: theta, nsc, tolerances, R, r0), not a
  rigorous enclosure and not a star-to-star or truncation error. The location of the sign change in alpha_0 also carries the error of the star itself (one star
  per label; a second background solve, as #550 did for Re s at 1.30, was not run here). An error of 1e-9 in Re s moves the crossing by
  about 1e-9 / 1.47e-4 = 7e-6 in alpha_0 (an estimate from the slope), about the label width. The verdict on P2 does not depend on it: the crossing sits 0.043 in the
  ratio above 1, which is 0.0092 in alpha_0 (x = 0 at 1.124788), over 1000 times that estimate.

## What the delay sign (T) can and cannot say

T (#554's job, #501's independent code) runs a real-sigma scan whose exterior wave number is kq = sqrt(1 - (omega + sigma)^2). It starts at sigma_root + 3e-4 and
needs 1 - omega - Im s > 3e-4.

| region | T |
|---|---|
| Im s < 1 - omega - 3e-4 (5 stars, 1.12810 to 1.12498) | runs: tau = -1 at all, eta -3.8e-8 to -4.5e-8, growing; agrees with the root rule at 5 of 5 |
| 1 - omega - 3e-4 < Im s < 1 - omega (6 stars, 1.12488 to 1.12479) | crashes (exit 2, `LinAlgError`): the scan window reaches 1 - omega, kq goes imaginary |
| Im s > 1 - omega (27 stars above, T run at 18 of them) | crashes, exit 2, at every one run: kq is already imaginary at sigma_root + 3e-4 > 1 - omega |

So T says nothing about the sign of Re s above 1 - omega and nothing within 3e-4 below it. The sign change of Re s above the threshold rests on the root rule alone (and on
the box count, which shares D with it). T was not run at the other 9 stars above 1 - omega (it exits 2 at all 18 that were run, including both ends of the bracket and 1.11500).

## Energy (E)

E ran at 5 stars below 1 - omega whose C passed. The energy balance holds only at the first: the registered reading R_E = r_edge + max(12, ln(1e3) / (2 kappa)) lies at
44.9, 56.2, 72.4, 95.4 (and 128.7 > rfar = 110 at 1.12498, a crash) as kappa falls.

| alpha_0 | E1 ratio | settled spread | R0 | result |
|---|---|---|---|---|
| 1.12810 | 1.0000 | 9.1e-4 | 8.7e-9 | PASS |
| 1.12640 | 0.0150 | 1.3e3 | 1.0 | *E unsettled*, no energy claim, `Ecut3` not scored |
| 1.12558 | 0.0327 | 4.1e-6 | 0.92 | FAIL (E1) |
| 1.12518 | 0.0002 | 1.0e-7 | 0.86 | FAIL (E1) |
| 1.12498 | - | - | - | crash: R_E needed 128.7 > rfar |

Post hoc and not scored (labelled so in the tables): reading E at r_edge + 27.16, the offset of the star that passed, from the stored cumulative E(r), the golden-rule
ratio is 1.0000 at 1.12640, 1.12558 and 1.12518. That points at the registered radius R_E (E at R_E is -0.169, -0.075 and -11.5 against -2.5e-3 at r_edge + 27.16), not at the physics; it needs a registered radius rule before it counts.

## Failures and disagreements

1. **The tracker failed twice before the run of record**: the s1 control timed out at its first forced star (Amendment 2: the cone stage; s1's D is a cone with a turning phase, the
   sign bracket of #565 followed the phase), then a star build ran out of mesh nodes at 1.01258 (Amendment 3: neighbour build). Both were failures of the code under test, found by
   runs, fixed before the next run, with new checks and mutations written first.
2. **c03 was lost at 1.11581** (`track_c03_v3`: 1500 s, 103 evaluations, a bracket on a phase flip of a saturated doublet; Amendment 4). The fix (second cone probe at 4e-6) was checked on
   planted case G (T8, mutation `no_retry`) and on the anchor 1.11741 (3.2e-14). **1.11581 itself was not re-solved**: the extension's step schedule (`d_prev` restarts at 2 labels)
   went 1.11737, 1.11729, ... and never landed on it. The retry is therefore shown on the real data by 13 new stars, not on the star that failed. Planted G has a phase rate 100 times what was
   measured at 1.1281, and the rate at 1.11581 was not measured.
3. **The first `box_coarse` mutation (2 nodes per side) did not fire**: steps of 2.75 rad do not alias at this phase rate (`dev/amend5/`). It was replaced by 1 node per side in
   Amendment 5, before any run of record; it fires N2 only (N1a to N1c still count 1 at 4 nodes).
4. **C failed at 6 stars** (1.12488 to 1.12479, exit 1, "a fit failed"), so E was blocked there (rc 4). These are the 6 stars within 2.3e-4 of 1 - omega.
5. **E does not pass at 1.12640, 1.12558 and 1.12518** (declared fail, one of them *E unsettled*) and crashes at 1.12498 (see Energy). The cause is the registered radius, from the post hoc reading, not demonstrated.
6. **No box count at R and L halves** (Amendment 5): one whole square, because a half-box edge at a = 0 passes 3e-7 to 6e-7 from the zero. The question the halves answer in #565 is answered by
   the single ring: no zero created or lost net across the crossing.
7. **Graph not looked at**: no SVG renderer on this machine, and the instructions skip `open` for agents off the coordinator's machine; the file parses as XML.
8. **Dev-note mistake**: `s_plane` was expected to fire T1; it fires T2 and T4 (README, dev notes). The expectation was corrected after the run and recorded as a mistaken prediction.
9. **Counted compute** 5.54 h of the 8 h bound (`scripts/compute_used.py queue.log`, queue jobs only; the dev runs sit in the 2.0 h allowance of the launcher). The two box jobs took 13 min each, in parallel.

## What the codes share

| job | shares with the tracker | independent of it |
|---|---|---|
| c03 root (D ray, `RayProblem2` through `compact_polar_cross527`) | the star snapshots of #565 (#6's background), the interior solve, #502's identity | nothing: the code under test; #565 used the same D in the s plane |
| box count (`ksheet567_box.py`, `box_winding` of #565 imported unchanged) | the same D, the same star, `KD` | the root finding (cone stage, secant, predictor, class rule): the count uses only D on a ring |
| T (#554, #501's code) | the star snapshot, the root s as input | the exterior solve and the delay computation |
| E (#557, `mut568_energy.py`) | the star snapshot, the root s | the energy functional |
| control (s1) | D and the tracker | the star family (l = 2, `snap_s1`), #520's stored roots |

## Proposed text for the notes (not applied)

In `phase2/nonradial/ksheet567.md`.

## Recommended tasks

1. **Re-solve c03 at 1.11581 and a second star family at the bracket.** What: run the tracker at the label 1.11581 from the stored predictor, and at 1.11556 and 1.11557 with a second background solve (as #550 did)
   in place of the own build. Why: the retry of Amendment 4 is untested on the star that failed, and the crossing location carries an unmeasured star error. Accept: the root at 1.11581 within
   1e-8 of the interpolated track (can fail), and a-sign at the bracket stars equal on both stars; a disagreement in sign at either end fails it. Depends on: none.
2. **Open-channel delay sign above 1 - omega.** What: an exterior solve with imaginary kq (decaying outer branch) for the delay or flux at Im s > 1 - omega. Why: T is mute at all 18 stars run above the threshold, so the sign
   change rests on the root rule and the box count, which share D. Accept: an independent sign of Re s at 1.11500 and at 1.11617 that agrees with the root rule, with a planted case whose sign is known and a mutation that
   flips it. Depends on: a derivation of the open-channel reading (not written).
3. **E at a registered plateau radius.** What: register a radius rule from the plateau of E(r) and a larger `rfar`, then rerun E at 1.12640 to 1.12498. Why: 4 of 5 E runs fail at R_E, and the post hoc plateau
   reading gives 1.0000 at three of them. Accept: E1 within 5 % and settled spread <= 0.01 at each of the 5 stars, with the rule written before the run and a mutation that moves the radius out. Depends on: none.
4. **R and L half-box counts at the bracket.** What: the #565 boxes split at Re s = 0, in the k plane about the zero. Why: whole-box count 1 does not give the halves. Accept: counts (1, 0) at the lower end and (0, 1)
   at the upper (zero on the other side), with the edge-node check from #565. Depends on: the node budget (about 4 times the 13 min of one ring).
5. **Why Re s falls below 1.1173.** What: Re s rises from +3.8e-8 (1.1281) to a peak of +6.93e-8 near 1.1173 and then falls to zero at 1.115562; measure the phase rate and the pole of D near the doublet at 1.1158 and 1.1156. Why:
   the doublet's phase rate at the crossing was not measured and bears on the retry's reach. Accept: the phase rate and doublet width at 4 stars, compared with the planted G values. Depends on: none.
