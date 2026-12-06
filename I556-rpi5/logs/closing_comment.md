Re s does not fall with l: at 1.30 the l = 4 rates are 2.2e-05, 1.8e-06, 2.1e-08, 1.5e-08, and a step in l changes Re s by a factor 0.19 to 6.1 (12 of 13 steps; the other is 108) where (sigma R)^2 is 1.6 to 313. The issue's law fails (pooled F1 over l = 2, 3 misses by e^22.1 at 1.30 and e^15.8 at 1.10 against a bar of ln 10; F1 holds at 0 of 8 predicted modes, FR at 4, FS at 5), and all nine #555 modes at l = 4, 5 are growing (numerical evidence). float64 resolves every 1.30 l = 4 mode (|eta| >= 1.48e-08, variant range <= 5.45e-12) and #6's D finds the two largest roots, so l = 4 does not need binary128.

| Acceptance | Result | Status |
|---|---|---|
| S: l = 2, 3 rates fit the stated law with one constant | pooled F1 max abs(ln resid) 22.07 (1.30), 15.80 (1.10), bar ln 10 = 2.30; F2 20.13, 14.82. One constant per series over l = 2, 3 (bar ln 3 = 1.10): F1 passes in 1 of 5 series, F2 in 4 of 5 (two points each) | fails (numerical evidence) |
| l = 4 prediction registered before any l = 4 complex-plane search | PRED.json sha256 eb3e35bae43f20ae, comment 7447256130; every R1, D1 start after it | met |
| Depends on #554 | real-axis code used for all 21 modes; its l = 2, 3 rates reproduce the known values at 11 of 12 modes (130l2n1 fails, README A1) | met, one failure |
| Fit ln Re s against l, one law with one constant (field 2) | l = 2 to 5, max abs(ln resid) per series: F1 3.6 to 10.4, F2 1.5 to 3.7 (bar ln 3 = 1.10); FR (c and R_eff free per series, 1 or 2 degrees of freedom) 0.06 to 1.06 with R_eff 0.73 to 6.72 against r_edge 31.5 and 14.9, so no common size; FS slope -0.91 to 3.25 | no single law with one constant |
| Two l = 4 zeros of D at 1.30 (field 3) | n1: Re s 2.191116e-05, n2: Re s 1.810663e-06, both FOUND at rtol 1e-12, six starts each, variants range 9.1e-11 and 5.6e-12 | met |
| #555 predictions scored (field 4) | 9 of 9 confirmed (1.30: 4 and 3, 1.10: 1 and 1), 0 below the 1e-11 floor, 0 missed | met |
| Precision verdict | PV1 predicted unresolved: none; PV2 resolved: all nine; PV3: both D roots resolved. l = 4 needs binary128: no | float64 suffices |

| mode | sigma_T | Re s (#554 ladder) | sigma0 - sigma_T | variant range | F1 predicted | FR predicted | FS predicted |
|---|---|---|---|---|---|---|---|
| 130l4n1 | 0.0622308 | 2.1911e-05 | -5.3e-06 | 5.4e-12 | 1.0e-01 | 1.9e-05 | 1.8e-05 |
| 130l4n2 | 0.3010179 | 1.8107e-06 | +1.7e-06 | 1.0e-13 | 4.1e-03 | 4.1e-06 | 2.7e-06 |
| 130l4n3 | 0.4344454 | 2.1399e-08 | +6.4e-09 | 5.3e-15 | 2.2e-04 | 6.1e-08 | 4.3e-08 |
| 130l4n4 | 0.5619226 | 1.4793e-08 | +6.5e-09 | 8.2e-16 | 3.4e-06 | 3.5e-07 | 2.6e-07 |
| 130l5n1 | 0.0861876 | 1.3196e-05 | -4.5e-06 | 4.8e-14 | 1.9e+01 | 1.2e-05 | 7.4e-06 |
| 130l5n2 | 0.3426170 | 2.0164e-06 | -9.9e-07 | 1.0e-13 | 1.7e+00 | 1.7e-05 | 5.3e-06 |
| 130l5n3 | 0.4800598 | 5.6855e-09 | +6.8e-09 | 3.0e-16 | 1.3e-01 | 1.6e-07 | 6.1e-08 |
| 110l4n1 | 0.5072332 | 5.1713e-08 | +8.2e-10 | 4.4e-15 | 6.9e-04 | 3.5e-07 | 2.3e-07 |
| 110l5n1 | 0.1998379 | 2.1692e-05 | -1.2e-05 | 1.3e-13 | none | none | none |

Delay sign is negative (growing) at all nine. D and the real-axis code agree on Re s to 3.9e-06 (n1) and 2.6e-06 (n2) relative.

**What ran** (exit codes; the expected one is in the last column).

| job | exit codes | expected |
|---|---|---|
| I, I_plant | 0, 1 | 0, 1 |
| FP and mutations exp, sign, cshift, noise | 0, 1, 1, 1, 1 | 0, 1, 1, 1, 1 |
| DFP, nolin, double | 0, 1, 1 | 0, 1, 1 |
| DP2, p3_registered | 0, 1 | 0, 1 |
| DC3 (first run), DC3b, c_shift, ell | 1, 0, 1, 1 | 0, 0, 1, 1 (first run 1, A2) |
| RP at l = 4, 5 | 1, 1 | 0, 0 (both 1, FAILED, A3) |
| RP mutations conj, rate2, noise (l = 4) | 1, 1, 1 | 1, 1, 1 |
| RP-L, conj, rate2, noise, dropagree | 0, 1, 1, 1, 1 | 0, 1, 1, 1, 1 |
| FL, floor_off | 0, 1 | 0, 1 |
| R1 at the 12 known l = 2, 3 modes | 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0 | all 0 (130l2n1 1, A1) |
| R1 mutations c_shift, ell, qsign on 130l3n2 and 130l2n2 | 1, 1, 1, 1, 1, 1 | all 1 |
| REG_pre, REG_missing | 3, 3 | 3, 3 |
| R1 at the 9 l = 4, 5 modes | 0, 0, 0, 0, 0, 0, 0, 0, 0 | all 0 |
| R1 ell, qsign on 130l4n2 | 1, 1 | 1, 1 |
| LAW | 0 | 0 |
| SC sigma_shift, count_plus | 1, 1 | 1, 1 |
| D1 130l4n1, ell, p3_registered | 0, 1, 0 | 0, 1, 1 (p3_registered 0, FAILED) |
| D1 130l4n2, ell, p3_registered | 0, 1, 0 | 0, 1, 1 (p3_registered 0, FAILED) |

Raw: negative-mass-raw `I556-rpi5` at b167330a (README with amendments A1 to A4, runs/, logs/, `ellscale556_output.txt`, `ellscale556_rates.svg`). Scripts: branch `wip/i556-ell-scaling` at c123128, `phase2/nonradial/ellscale556*`.

**Failures and disagreements.**
- RP (the planted check of the estimator at l = 4, 5, every ladder member right) FAILED as declared: 10 of 480 barred l = 4 cases and 8 of 384 at l = 5, all at width 1e-13, variant neighbor, guess 1e-6. Not fixed in the instrument. A3 adds RP-L (ladder rule of R1) and the 1e-11 floor; RP-L passes (432 ladders, 0 accepted and wrong) with four firing mutations. The coordinator accepted A3 and added A4.
- RC: 130l2n1 fails R1 (the 300 w window crosses sigma = 0), so its known Re s 9.9268e-5 enters the l = 2 data (A1; `LAW-nofallback` in logs/LAW.log is the fit without it).
- D1 mutation `p3_registered` exits 0 at both modes (should be 1). With route 3 off, D1 finds the same roots at both: Re s 1.8e-6 and 2.2e-5 need no route 3. The planted DP2 `p3_registered` does fire (384 barred runs pass, mutation rc 1). The two D1-mut checks FAIL as declared; `ell` fires at both. No bar changed.
- DC3 failed its first run (reference sigma_T instead of the stored zero, A2); DC3b with the stored #548 zeros passes, diff 3.7e-10 and 3.8e-10, both mutations fire.
- The premise of the law fails for most modes: sigma R < 1 holds for 2 of 21 modes (110l2n1, 130l2n1); the others have sigma R from 1.2 to 17.7.

**Recommended tasks.**
1. *Leakage rate from the exterior flux.* What: compute the energy flux through a sphere outside the star per mode from the open-system eigenfunction at the real-axis sigma0, in units of the stored energy, for the 12 known l = 2, 3 modes and the nine l = 4, 5 modes. Why: sigma R is above 1 for 19 of 21 modes, so (sigma R)^(2l+2) has no reason to apply and Re s does not fall with l. Acceptance: ratio flux to stored energy matches the observed Re s within a factor 3 at 11 of the 12 known modes, decided before any l = 4, 5 comparison; fails otherwise. Depends on #554.
2. *D at the remaining l = 4 modes and route 3 at small Re s.* What: D1 at 130l4n3 and 130l4n4 (Re s 2.1e-08 and 1.5e-08), then a planted needle at Re s 1e-10 and 1e-12 at the same sigma_T. Why: `p3_registered` did not fire on the two real roots, so route 3 is untested on real data at l = 4. Acceptance: roots FOUND within the box and `p3_registered` exits 1 on at least one real mode, or the report says route 3 is not exercised. Depends on #556.
3. *Series by eigenfunction, not by sigma.* What: link modes of neighboring l by overlap of the radial profile instead of nearest sigma within 0.10. Why: series 1.30-C4 jumps by a factor 108 from l = 2 to 3 and chains of nearest sigma may join different families. Acceptance: with the new chains the per-series FS slope has one sign at 1.30 (fails otherwise). Depends on #556 and #548.

Graph: [ellscale556_rates.svg](https://github.com/nmoinvaz/negative-mass-raw/blob/b167330a/I556-rpi5/ellscale556_rates.svg) (Re s against l, the rate of record against the registered F1 and FR predictions), generated by `ellscale556_graph.py` beside it.
