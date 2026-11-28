**Pass 1 (development) done**: 48 of 48 jobs rc 0 (24 chains, 24 pairs; D = 5, 6, the two finest h of #246, δ = 1e-4, 1e-6, 1e-8, 1e-9, 1e-10, 1e-11), analysis exit 1 (10 of 20 checks fail, listed below). Raw `I298-dh610` at bb78842c (`dev/pass1`, `dev/analysis_pass1_1.log`); branch `wip/i298-settled-delta-d56` at aed7c6e. Criteria are not declared yet and no run of record has started; dh610 is about to be moved.

Finest h (k = 2); M is the plateau at e^{−f} = 4.0e8:

| D | δ | t_dep | r_th | γ₁ | M | M/r_th^(n−1) |
|---|---|---|---|---|---|---|
| 5 | 1e-6 | 7.63 | 1.0815 | 0.150 | 0.23498 | 0.2009 |
| 5 | 1e-8 | 10.76 | 1.1468 | 0.167 | 0.26392 | 0.2007 |
| 5 | 1e-9 | 12.40 | 1.1855 | 0.156 | 0.28006 | 0.1993 |
| 5 | 1e-10 | 14.08 | 1.2267 | 0.146 | 0.29716 | 0.1975 |
| 5 | 1e-11 | 15.83 | 1.2698 | 0.137 | 0.31504 | 0.1954 |
| 6 | 1e-6 | 7.26 | 1.2881 | 0.265 | 0.56745 | 0.2655 |
| 6 | 1e-8 | 10.78 | 1.5765 | 0.203 | 0.86218 | 0.2201 |
| 6 | 1e-9 | 12.79 | 1.7246 | 0.162 | 1.04186 | 0.2031 |
| 6 | 1e-10 | 14.95 | 1.8704 | 0.127 | 1.24041 | 0.1896 |
| 6 | 1e-11 | 17.36 | 2.0183 | 0.102 | 1.46242 | 0.1779 |

- **M is a single-valued, smooth function of r_th(dep)** over the five δ with a defined member (FUNC-a passes at both D and both h; the pair's mean r_th(t) is the same curve for every δ, to 1e-7: TRAJ). A quadratic in r_th^(n−1) describes both h to 3.7e-4 at D = 5 (declared bar 3.2e-4, FUNC-b fails by 13 %) and 4.4e-3 at D = 6 (bar 4.7e-3, met). **M does not scale as r_th^(n−1)**: M/r_th^(n−1) varies by 2.7 % (D = 5) and 41 % (D = 6), PROP fails.
- **Fails besides:** SIX (δ = 1e-4 has no stall: t_dep sits at the floor t = 6.0 at both D); HST (two-h agreement of the member to 1e-4: r_th 1.1e-4 to 1.5e-4 at D = 5, 0.8e-3 to 1.2e-3 at D = 6; γ₁ 1.1e-4 at D = 5 (δ = 1e-11), 1.1e-3 to 2.4e-3 at D = 6); SETT-6 (D = 6, δ = 1e-11: the chain ends at "columns exhausted" at e^{−f} = 3.4e8, 84 % of the limit, with dxp = 14; the plateau change is 9e-6). The static member's fit residual is 3e-3 (D = 5) and 3e-2 (D = 6): the stall member is not static (ṙ_th = +0.025 and +0.06 to +0.09 per unit proper time).
- **Reproduction:** the chain at δ = 1e-8, 1e-6 is bit-identical to #246's at both D and both h. The member reading reproduces #267's printed D = 4 values (δ = 1e-8, h = 0.01) to half a unit of the last digit.
- **Proposed for pass 2 (coordinator to rule):** add δ = 1e-7 so that six δ have a defined member; run D = 6, δ = 1e-11 with dxp = 18 (both h); optionally the coarsest h of #246 (k = 0) for the order in h of the member. Still to do before the runs of record: the planted Tangherlini through the chain at the δ range (4 runs of about an hour), the mutation effects on the development set, the README with the declared criteria.
- **Memory:** one rustc of another project (41 GB) and my two D = 6 chains drove dh610 into the OOM killer once (comment above); mine were not touched. D = 6, h = 0.00125 chains peak at 13.1 GB (e11), 11.6 GB (e10), 9.2 GB (e8) and run one at a time.
