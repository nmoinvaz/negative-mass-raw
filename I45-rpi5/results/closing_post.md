**Answer.** At D = 4 a ghost admixture of B = 0.04, 0.08, 0.12 moves p* by 0.0025, 0.0096, 0.0204 but leaves γ and Δ equal to the B = 0 run's
within the error bars (largest differences 5.2e-04 in γ and 0.010 in Δ at dx = 5e-5, against bars
0.012 and 0.075), as the linear analysis predicts. The boost-orthogonal ghost energy relative to the black hole's falls with
slope 0.20 ± 0.14, 0.20 ± 0.14, 0.20 ± 0.15 (B as above, dx = 5e-5) against 2|μ|γ = 0.27308, consistent but weak (1.4 bars from no fade); the
raw ratio rides the boost mode and does not fall (slope -0.0184 ± 0.0123 at B = 0.04). R2 (B = 0 Δ against choptuik-large-d's) and one planted
exact-p* point are not met, so D = 5 was not run and #617 stays blocked on its D = 5 stage.

Design commit 1c9f59c, pushed before any run. Solver adapted from choptuik-large-d `solver/matter/ell_collapse.py` at commit
8524d1aedb531563682f0efda6ad9eb5dd640714 (read-only). Branch `wip/i45-ghost-admixture` at 01e22b3; results and tables in
`notes/ghost_admixture/admix.md` §11 and §12; dated update in `notes/critical_ghost.md` §4 item 3. Raw output:
negative-mass-raw `I45-rpi5/` at 973587e34 (all results); the script that wrote this comment, `results/closing_post.py`,
is in the folder at the next commit.

**Pilot.** B = 0, dx = 1e-4, 36 evaluations, 0.65 CPU h, 48.0 s per collapsing and 86.9 s per
non-collapsing evaluation. Projected 18.1 CPU h for the four families and 7.1 for the planted check; observed
19.47 (+7.6%) and 6.30 (-11.3%). Total 25.77 CPU h (`results/cost.md`).

### Acceptance

| item | status | exit code | numbers |
|---|---|---|---|
| R1 γ(B = 0) against choptuik-large-d | **MET** | 1 (report of all rules) | dx = 5e-5: 0.3816 ± 0.0084 against 0.3740, difference 0.0077; 5.60 decades |
| R2 Δ(B = 0) against choptuik-large-d | **NOT MET** | 1 | dx = 5e-5: 3.3835 ± 0.058 against 3.4455, difference 0.062 (1.8%); dx = 1e-4: 3.3831 ± 0.058 |
| R3 γ(B), Δ(B) equal the B = 0 values | **MET** | 1 | 12 of 12; largest γ difference 5.2e-04 (dx = 5e-5), 0.0053 (1e-4); largest Δ difference 0.010, 0.011; bars 0.012 and 0.075 at 5e-5 |
| R4 fade slope within its bar of 0.27308 | **MET**, weak | 1 | slopes 0.20 ± 0.14, 0.20 ± 0.14, 0.20 ± 0.15; zero lies 1.4 bars away |
| R5 T₊₊ > 0 at the first marginally trapped sphere | **MET** | 1 | 403 collapsing runs, 1206 thresholds, 0 not positive |
| planted hyperbola and circle, p* to 5e-8 | **not met** (5 of 6) | 1 | circle B = 0.15: 5.16e-08 against 5e-08 |
| planted mutations `ghostsign_ham`, `ghostdrop_slice` | fire, as required | 1, 1 | 0 of 2 and 0 of 2 points pass |
| check and mutation table of the design | 36 of 39 as predicted | 1 (`admix_controls_md.py`) | 2 MISMATCH: `equiv` with lapse_coeff and `equiv` with ham_coeff fire where §6 predicted silence; 1 planted miss above |
| post hoc: same p′, ghost against one field | status and step count equal in 12 of 12 | 1 | t and peak equal to 1e-9 in 1 of 12 |
| post hoc: one-ulp change of p′ | within 10 times in 12 of 12 | 0 | largest ratio 3.69 (t), 6.53 (peak) |
| post hoc: wrong map p′² = p² − ε_G B² (must fail) | fails 10 of 10; one-ulp test fails 10 of 10 | 1, 1 | 2 points skipped (p′² < 0) |
| D = 5 | not run | | R2 not met (§8 of the design); #617 stays blocked on it |

What ran: 12 D = 4 jobs (B = 0, 0.04, 0.08, 0.12 at dx = 2e-4, 1e-4, 5e-5), exit codes all 0 except B0.08_dx1e-4
(1: a ladder rung at δ = −1e-8 collapsed, outside the resolved window of dx = 1e-4, left out of every
fit); the planted check at dx = 1e-4 (7 bisections) and its two mutations on the B = 0.1 hyperbola and circle
(4 bisections); the 39-row check and mutation table; the post hoc tests above. All finished, nothing of mine is running.

### Results

p*, γ and Δ per family and dx. The error bar of γ is the larger of the least-squares standard error and the spread over fit
windows; of Δ the larger of the spread over runs and the estimator half-range. None is a rigorous enclosure. R2's value is the
CLD rule (mean of triples 2 and 3).

| B | dx | p* | bracket width | evals | γ periodic | γ plain | γ from R_h | Δ | decades |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5e-05 | 0.185025937666 | 1.7e-11 | 70 | 0.3816 ± 0.0084 | 0.3821 ± 0.0079 | 0.3749 ± 0.0020 | 3.3835 ± 0.0582 | 5.60 |
| 0 | 0.0001 | 0.185025941036 | 1.7e-11 | 70 | 0.3841 ± 0.0835 | 0.3840 ± 0.0159 | 0.3732 ± 0.0067 | 3.3831 ± 0.0578 | 4.80 |
| 0 | 0.0002 | 0.185025942521 | 1.7e-11 | 62 | 0.4017 ± 0.1087 | 0.3954 ± 0.0235 | 0.3781 ± 0.0081 | 3.1585 ± 0.3200 | 4.00 |
| 0.04 | 5e-05 | 0.187537533251 | 1.7e-11 | 70 | 0.3817 ± 0.0084 | 0.3822 ± 0.0079 | 0.3752 ± 0.0031 | 3.3850 ± 0.0567 | 5.60 |
| 0.04 | 0.0001 | 0.187537533636 | 1.7e-11 | 70 | 0.3788 ± 0.0395 | 0.3788 ± 0.0162 | 0.3749 ± 0.0078 | 3.3839 ± 0.0557 | 5.20 |
| 0.04 | 0.0002 | 0.187537538211 | 1.7e-11 | 62 | 0.4019 ± 0.1086 | 0.3956 ± 0.0235 | 0.3754 ± 0.0094 | 3.1606 ± 0.3189 | 4.00 |
| 0.08 | 5e-05 | 0.194664357728 | 1.7e-11 | 70 | 0.3819 ± 0.0084 | 0.3824 ± 0.0080 | 0.3758 ± 0.0024 | 3.3887 ± 0.0526 | 5.60 |
| 0.08 | 0.0001 | 0.194664361430 | 1.7e-11 | 70 | 0.3845 ± 0.0832 | 0.3843 ± 0.0160 | 0.3738 ± 0.0067 | 3.3811 ± 0.0479 | 4.80 |
| 0.08 | 0.0002 | 0.194664360172 | 1.7e-11 | 62 | 0.4024 ± 0.1075 | 0.3958 ± 0.0235 | 0.3779 ± 0.0065 | 3.1636 ± 0.3156 | 4.00 |
| 0.12 | 5e-05 | 0.205424315881 | 1.7e-11 | 70 | 0.3821 ± 0.0084 | 0.3827 ± 0.0080 | 0.3757 ± 0.0031 | 3.3938 ± 0.0474 | 5.60 |
| 0.12 | 0.0001 | 0.205424320037 | 1.7e-11 | 70 | 0.3848 ± 0.0841 | 0.3845 ± 0.0160 | 0.3742 ± 0.0072 | 3.3936 ± 0.0473 | 4.80 |
| 0.12 | 0.0002 | 0.205424319129 | 1.7e-11 | 62 | 0.4032 ± 0.1067 | 0.3962 ± 0.0237 | 0.3771 ± 0.0086 | 3.1709 ± 0.3123 | 4.00 |

Fade of W_ψ / w against δ, the raw W_G / w, the boost parameter t_b and the T₊₊ sign (the list holds the signs seen; [1] is
positive):

| B | dx | fade slope of W_ψ/w | fit error | decades | raw W_G/w slope | t_b first, last | W_G/w first, last | T++ signs |
|---|---|---|---|---|---|---|---|---|
| 0.04 | 5e-05 | 0.2029 | 0.1425 | 5.60 | -0.0184 ± 0.0123 | -0.0265, -0.0311 | 0.0008, 0.0010 | [1] |
| 0.04 | 0.0001 | 0.1916 | 0.4789 | 4.80 | -0.0172 ± 0.0891 | -0.0263, -0.0326 | 0.0008, 0.0011 | [1] |
| 0.04 | 0.0002 | 0.1576 | 0.3331 | 4.40 | -0.0130 ± 0.1408 | -0.0265, -0.0318 | 0.0008, 0.0010 | [1] |
| 0.08 | 5e-05 | 0.2026 | 0.1410 | 5.60 | -0.0185 ± 0.0123 | -0.0495, -0.0579 | 0.0029, 0.0034 | [1] |
| 0.08 | 0.0001 | 0.1731 | 0.2835 | 5.20 | -0.0203 ± 0.0397 | -0.0491, -0.0603 | 0.0028, 0.0038 | [1] |
| 0.08 | 0.0002 | 0.1716 | 0.3428 | 4.40 | -0.0126 ± 0.1441 | -0.0494, -0.0595 | 0.0028, 0.0036 | [1] |
| 0.12 | 5e-05 | 0.1959 | 0.1499 | 5.60 | -0.0198 ± 0.0138 | -0.0665, -0.0789 | 0.0051, 0.0063 | [1] |
| 0.12 | 0.0001 | 0.1767 | 0.2954 | 5.20 | -0.0207 ± 0.0408 | -0.0660, -0.0817 | 0.0050, 0.0069 | [1] |
| 0.12 | 0.0002 | 0.1623 | 0.3510 | 4.40 | -0.0142 ± 0.1489 | -0.0665, -0.0807 | 0.0051, 0.0067 | [1] |

Shift against B = 0 at the same dx (paired by side and δ for Δ and its triples):

| B | dx | p* - p*(B=0) | (p* - p*(B=0)) / B² | γ(B) - γ(0) | runs in common | Δ(B) - Δ(0) | triple 2 | triple 3 |
|---|---|---|---|---|---|---|---|---|
| 0.04 | 5e-05 | 0.002511596 | 1.5697 | +0.00009 | 6 | +0.0014 | +0.0030 | -0.0001 |
| 0.04 | 0.0001 | 0.002511593 | 1.5697 | -0.00535 | 5 | -0.0034 | +0.0029 | -0.0097 |
| 0.04 | 0.0002 | 0.002511596 | 1.5697 | +0.00023 | 3 | +0.0020 | +0.0030 | +0.0011 |
| 0.08 | 5e-05 | 0.009638420 | 1.5060 | +0.00025 | 6 | +0.0052 | +0.0108 | -0.0003 |
| 0.08 | 0.0001 | 0.009638420 | 1.5060 | +0.00036 | 4 | +0.0053 | +0.0108 | -0.0002 |
| 0.08 | 0.0002 | 0.009638418 | 1.5060 | +0.00064 | 3 | +0.0051 | +0.0108 | -0.0006 |
| 0.12 | 5e-05 | 0.020398378 | 1.4166 | +0.00052 | 6 | +0.0102 | +0.0211 | -0.0006 |
| 0.12 | 0.0001 | 0.020398379 | 1.4166 | +0.00070 | 5 | +0.0105 | +0.0211 | -0.0000 |
| 0.12 | 0.0002 | 0.020398377 | 1.4166 | +0.00148 | 3 | +0.0124 | +0.0212 | +0.0035 |

- p* moves with B² by about 1.4 to 1.6 and the shift is the same to 1e-8 at the three dx. γ(B) − γ(0) and Δ(B) − Δ(0) are within
  their bars at every dx.
- Triple 2 of Δ moves with B by +0.0030, +0.0108, +0.0211 at all three dx; triple 3 by less than 1e-3 at dx = 5e-5. The data cannot say
  whether that is the leading irrelevant ghost mode or the dependence of the approach on the initial data. Neither is claimed.
- R2: at B = 0 triple 2 is 3.3253 and triple 3 is 3.4417 (rule value 3.3835; CLD 3.4455). The rule averages them, so the transient in
  triple 2 is why R2 fails. The rule, estimator and bar are unchanged (post hoc reading).
- R4 power (post hoc, `results/r4_power.txt`): with planted slopes and the real scatter, the pass test passes 1734 of 2000
  at the true slope and 8 of 2000 at zero (B = 0.04, dx = 5e-5), and 608 of 2000 at zero for B = 0.04 at dx = 1e-4.
  The real scatter is structured, so these rates flatter the test.
- Planted miss: over the pilot, B = 0 and the 7 planted bisections, mapped to the equivalent normal amplitude, the lowest p′
  that collapsed is -1.4391e-08 (relative to p*₀) and the highest that dispersed is -4.7189e-11; the sets overlap
  (INVERTED). The ghost run and the one-field run at the same p′ end with equal status and step count in
  every pair, and their differences are within 10 times a one-ulp change of p′ (12 of 12).

### Status words

| claim | status |
|---|---|
| γ and Δ with a ghost admixture equal the B = 0 run's (D = 4, B ≤ 0.12, dx 5e-5 and 1e-4) | *numerical evidence* |
| γ at B = 0 equals choptuik-large-d's within its bar | *numerical evidence* |
| Δ at B = 0 equals choptuik-large-d's | not met (R2) |
| ghost energy fades like δ^(2\|μ\|γ) | *numerical evidence*, weak; the raw ratio does not fade (boost mode) |
| the first marginally trapped sphere is a horizon (T₊₊ > 0) | *numerical evidence* |
| a ghost admixture is irrelevant at Choptuik's threshold in D = 5 | not tested |

### Discrepancies

1. §6 predicted `equiv` silent under `lapse_coeff` and `ham_coeff`; both fire, because the reference run is not mutated. The
   prediction was wrong, the check is unchanged.
2. Cost 25.8 CPU h against about 20 projected in §7.
3. The planted check misses at one of six points (5.16e-08 against 5e-08); not moved, not loosened.
4. R2 not met; the B > 0 jobs started after the per-triple table of B = 0 showed the cause.
5. One ladder rung (B = 0.08, dx = 1e-4, δ = −1e-8) was misclassified outside the resolved window; that job exited 1.
6. The first run of the wrong-map control crashed on p′² < 0; the script now skips those points and the control was rerun.
7. Two runs show 103 and 95 late extrema of χ_N(0, t) against 5 to 9 elsewhere; the cause was not investigated.
8. The planted noise of the fade check (5e-4) is far below the real scatter (residual rms about 0.7 in ln units).
9. Earlier in this thread a partial B = 0 report was posted as "all MET"; it was corrected, and every report since takes all files.

### Recommended tasks

1. Fix Δ's estimator before D = 5: plant a transient of the size seen here (triple 2 at -3.5%, triple 3 at -0.1% against CLD's Δ), show the
   CLD rule misses it and an estimator from triples 3 and later does not, then rerun D = 4 B = 0 at dx = 5e-5.
2. Run D = 5 (n = 3): dev scan for the bracket and the B list at dx = 1e-3, committed first; B = 0 at dx = 2e-4, 1e-4, then the
   families. #617 waits on this.
3. Test the fade with a larger signal: larger B, or a ghost profile with a smaller projection on the normal field, and a longer
   resolved δ range from a finer dx.
4. Scan the classification at dx = 1e-4 and 5e-5 near p*₀ (the islands were scanned only at 2e-4 and coarser); a bisection that
   keeps the lowest collapse and highest dispersal gives p* with a defined error.
5. A second ghost geometry and an ℓ = 1 perturbation: this covers one profile and ℓ = 0 only.

The issue stays open for review.

