**Answer.** s1 stays a growing zero of the physical-sheet D down to alpha_0 = 1.0128 (Im s 0.319315 = 1.0080 (1 - w), above the branch point) and then crosses the cut Re s = 0 onto the other sheet of k-: Re s is +2.10e-04 at 1.0128 and -5.97e-05 at 1.0125. It decays beyond (Re s -2.61e-02, Im s 0.3445 at 1.0100) and does not reach the dilute star alpha_c = 1.0095759485 as a growing zero. The physical-sheet boxes count +1 at 1.0128 and 0 at 1.0125 to 1.0100 (numerical evidence).

| id | check | result |
|---|---|---|
| P12 | planted continuation first | pass, 12 of 12 |
| F3 to F8' | frozen-D track 1.0175 to 1.0100 | 14 of 16 (F7 at 1.0131 fails 6.21e-06, NP-scan grid edges) |
| F3 to F8' | refinement 1.0131 to 1.0118, projected D | 13 of 14 (NP-scan at 1.0128 fails 1.53e-08 against 1e-08) |
| reroot | stored roots, noproj control | 8 of 8; max 1.8e-13; projected 1.5e-13 |
| X1 | old D at the ray root | pass at 1.0300, 1.0225, 1.0175, 1.0150, 1.0137, 1.0131, 1.0128; fail at 1.0118, 1.0112, 1.0100 (D_0 does not vanish: ratio 1.26, 1.03, 0.79) |
| K1 | Re(k- e^(-i theta)) > 0 | frozen 4 of 8, refinement 2 of 6; fails at every star with Re s < 0 (a reading) |
| B1, B3 | physical-sheet boxes | p_ 10 of 10, q_ 4 of 4; counts q_ CB 1.0125 0, 1.0122 0, 1.0119 0; p_ CB 1.0118 0, 1.0112 0, 1.0106 0, 1.0100 0; W 1.0118 and 1.0100 0, 0 |
| mutations | `cb_off`, `w_off`, `x1_shift`, `x1_ref`, `k_sign`, `read_shift` | fire: `cb_off` leaves p_ 3 of 10 and q_ 0 of 4, `w_off` leaves p_ 7 of 10; `x1_shift`, `x1_ref`, `k_sign` fail where declared; `read_shift` passes 0 of 8 |
| end state | the star where s1 leaves the physical sheet | between 1.0125 and 1.0128; no star lost, none given up |

**What ran** (rc from `done/*.rc`: 86 files, 42 rc 0 and 44 rc 1; every rc 1 is a mutation run, a declared outcome of a control, a failing check listed here, or `x1_1.0118_attempt0` (a KeyError at `roots[1.0118]` before any check ran, `logs/x1_1.0118_attempt0_keyerror.log`; rerun as `x1_1.0118`). `armB_track` 0, `np_A` 1 (grid edge at 1.0250), `refine_track` 0 (2 h 36 min), `refine_report` 1, `refine_kmin` 1, `x1_1.0128` 0 (24 min), `x1_1.0118`, `x1_1.0112`, `x1_1.0100` 1, 1, 1. q_ CB plain: 1.0128 0, 1.0125 0, 1.0122 0, 1.0119 0 (23 min, 18 min, 11 min, 9 min); their `misplant` and `reverse` runs rc [1]. The frozen-D track, its report and P12 have no `done/` rc file (run directly). `boxcheck` plain exits 0, each mutation 1.

**Failures and disagreements**, not loosened: F7 at 1.0131 of the frozen track (unprojected QR noise; the projected D agrees to 1.5e-13 on every stored root); NP-scan grid edges (frozen) and 1.53e-08 at 1.0128; X1 and K1 fail where Re s < 0 because the ray root is on the continued branch; two noise-probe sub-criteria failed as written (README part 4). A count of 0 excludes a zero with Re s >= 1e-4 only; the crossing is bracketed to 3e-4 in alpha_0.

**Recommended**
- Bisect (1.0125, 1.0128) at 1.01265.
- Continue the continued-sheet zero from 1.0100 to alpha_c (reading only).
- Count the strip Re s in [1e-6, 1e-4] at 1.0125 to 1.0119.
- Window the NP-scan around the predictor; make the projected D the default.

Raw: `nmoinvaz/negative-mass-raw` `I520-rpi5`, commit 0133f9b0. Code: `wip/i520-branch` 5c0f859; note `phase2/nonradial/compact_polar_branch520.md` (proposed text, not applied), output of record `compact_polar_branch520_output.txt`. Graph: [s1_vs_alpha.svg](https://github.com/nmoinvaz/negative-mass-raw/blob/0133f9b028037babeb67ff4e06771ea36003eecc/I520-rpi5/graph/s1_vs_alpha.svg), script [graph_s1.py](https://github.com/nmoinvaz/negative-mass-raw/blob/0133f9b028037babeb67ff4e06771ea36003eecc/I520-rpi5/graph/graph_s1.py) (not viewed on this machine).
