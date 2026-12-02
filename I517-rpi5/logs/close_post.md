Closing report for #517 (rpi5; code `compact_polar_restart517.py` on `wip/i517-restart` b2c6aa0; raw `I517-rpi5` at c3138e1e). Every measured number below is generated from the raw logs by `scripts/post_close.py` (declared constants such as the bars and the 7200 s limit are quoted from the README). All results are numerical evidence from the single determinant D of #6's `polar_solver`.

**Answer.** s1 restarts at alpha_0 = 1.0550 inside #512's `ln2` and follows to alpha_0 = 1.0175 (s = +2.3144e-04 +0.253684i; 10 accepted stars, each CB box counting +1, F7 spread at most 1.21e-09); the next star 1.0125 is given up at the 7200 s limit, so the dilute star is not reached (F4 and F5 fail). The accepted Im s1 crosses 0.23, the top edge of #5's boxes, at alpha_0 = 1.0196, before the dilute star, so by extrapolation s1 lies outside #5's `n1_l2` and `n3_l2` there and #5's count of 0 is not in conflict, not confirmed either (s1 is not tracked to the dilute star; the quadratic predictor gives Im s1 = 0.377 there against 1 - w = 0.2397). The box sweep at 1.0175 (Re -1e-2 to 0.1, Im 0.01 to 0.23) counts +1 in `ALL`, all in tile `t02` (Re -1e-2 to -1e-3, Im 0.12 to 0.23): a zero of D that is not s1 and is not identified.

**Acceptance** (each declared in `README.md` before the runs; the checks are listed with what they read):

| id | check | result | status |
|---|---|---|---|
| P11 | planted restart (predictor, scan, secant, step rule, stars, window, exact end), run before any real track | 12 of 12 | pass |
| RS | scan-and-fit from s1 +- (2e-6 + 1e-3i) at 1.0575 and 1.08 returns #512's s1 | 12 of 12 (after the NP-fit amendment) | pass |
| S1, S2 | step-1 boxes with `misplant` and `reverse`; `PC_a1.0800` counts 1 | 4 of 4; counts PC 1, `A` at 1.0550 1, `A` at 1.0800 1 | pass |
| F7 | the root at 1.0550 and every later star: 8 variants | spread 6.88e-10 at 1.0550; max 1.21e-09 over 10 stars (bar 1e-8) | pass |
| T1', F3, F6, F8, P8 | anchor re-solved, window rule, star identity, window guard, predictor start | all pass | pass |
| F4 | reaches 1.0095759485 | reached 1.0175 | **FAIL** |
| F5 | no star given up at the limit | given up at 1.0125 (timeout) | **FAIL** |
| NP-scan | the secant moves the scan's estimate by at most 1e-8 | fails at 4 of 10 scanned stars (1.0300, 1.0250, 1.0225, 1.0200: grid edge) | **FAIL** |
| NP-fit | the model lands at most 0.5 times as far from the root as its grid point | 23 qualifying rounds, 11 excluded by the amendment | pass |
| `report` | all checks of the track | 16 of 19 | 3 fail |
| B1 | CB box at every accepted star: rc 0, count 1, planted difference 1 | 10 of 10 | pass |
| B3, B6 | #5's `n1_l2`, `n3_l2` (own star and chain star): planted, misplant, #5's count reproduced | 6 of 6; counts dil5_n1_l2 0, dil5_n3_l2 0, dils_n1_l2 0, dils_n3_l2 0 | pass |
| B4 | tracked s1 at the dilute star lies in a box of #5 that counted >= 1 | not evaluated: the track does not reach the dilute star | - |
| SW1-SW4 | sweep: every box and control; tile sum = `ALL`; `PC` counts the root; the root's tile (skipped: the root lies outside the region) | 16 of 16; tiles t00 0, t01 0, t02 1, t10 0, t11 0, t12 0, t20 0, t21 0, t22 0, t30 0, t31 0, t32 0; `PC` 1, `ALL` 1 | pass |

**What ran** (exit codes of the queue; a nonzero code of a control run is the declared outcome):

| job | count | exit codes |
|---|---|---|
| step-1 boxes (`s1_*`) | 3 | rc 0 |
| their `misplant` and `reverse` controls | 6 | rc 1 (declared) |
| `track_s1` (detached, 12-01 19:38 to 23:20, 3.7 h wall, 7200 s of it the 1.0125 limit) | 1 | rc 0 |
| `track_s1_report` | 1 | rc 1 (F4, F5, NP-scan fail) |
| CB boxes (`on_s1_*_CB`) | 10 | rc 0 |
| sweep boxes (`sw_*`, 23:24 to 23:56) | 14 | rc 0 |
| their `misplant` and `reverse` controls | 28 | rc 1 (declared) |
| readers on the real logs (`compact_polar_restart517_output.txt`): `step1`, `report`, `boxcheck`, `dilute`, `sweep`, `diag_threshold.py` | 6 | rc 0, 1, 0, 0, 0, 0 |

Raw output: `I517-rpi5` of negative-mass-raw at c3138e1e (logs, `done/*.rc`, track `runs/down_s1.json`, development runs in `dev/`). Output of record and note: `compact_polar_restart517_output.txt` and `compact_polar_restart517.md` on the branch (b2c6aa0); graph `compact_polar_restart517.svg`.

**Failures and disagreements.**
- F4 fails: the track ends at 1.0175, 0.0079 above the dilute star. F5 fails: 1.0125 given up at 7200 s, the record has 0 secant evaluations and no scan. NP-scan fails at 1.0300, 1.0250, 1.0225, 1.0200: the scan stopped on the edge of its grid, and the secant then converged to the root (accepted, F7 spread at most 1.21e-09). My reading, not tested: the quadratic predictor's start was further from the root than the scan's grid reaches.
- Two starts were rejected: 1.0200 (secant ended at -1.964e-02 +0.2953i, nonconv) and 1.0150 (window, -1.850e-02 +0.3139i). The step halved after each; 1.0200 and 1.0175 were accepted from the shorter step. These end points are not the tracked root and are not identified.
- Diagnosis of the 1.0125 timeout is a hypothesis, not a measurement (no D evaluation was timed there). The branch point of k_- is s = i (1 - w): the quadratic predictor meets Im s = 1 - w at alpha_0 = 1.0128 and the window 0.88 (1 - w) at 1.0141. At the 1.0125 guess Re k_- = 1.5e-03, so winding2's fixed start radius 40 / Re k_- is 27467 against 48 to 80 at the accepted stars.
- The sweep's net +1 in `t02` is not s1: s1 lies outside the region (Im 0.254 > 0.23). It may be the Re s < 0 zero near -8.7e-3 + 0.118i of step 1 (count +1 at 1.0550 and 1.0800), but that is not tracked or identified. A winding is signed: it does not exclude a cancelling pair.
- Amendment made after development data (bar unchanged): `02131ae` judged NP-fit on every round; round 1 of RS failed it at ratios 18.0381, 18.2953, 19.7395, 20.1909 (4 of 4 starts), so `fb8adce` counts a round only if its grid point is at least 3 residuals from the root. Declared in part 2 of the README before the step-1 counts and the track of record.
- The ETA in my plan post was too optimistic: it assumed equal cost per star; the track took 3.7 h because 1.0125 hit the 2 h limit.
- Controls that were inert and what replaced them: `no_window` changes nothing on any track here (the largest step ratio on the planted track is 2.3 against the rule's 10); F3's control is an edited track (`dev_P11_edit_f3_report` fails F3). `tile_off` is inert on the real logs (SW4 is skipped because s1 lies outside the region; 16 of 16 still pass); its control is the synthetic `dev/fake_sw_*` set. `sum_off` fires SW2 and `pc_off` fires SW3 on the real logs. `variant_noop` was measured by two development runs on the real 1.0550 star (`dev_s1055*`), which read D there before the step-1 counts; they are not of record.
- `report` crashed on an anchor-only development track (`logs/superseded/`, kept; fixed in the code of record) and on a track file written before the track finished (`KeyError: 'reached'`, `logs/track_s1_partial_1.0550.txt`, kept; in imported code, not fixed). The report of record reads the finished track.

**Recommended tasks.**
1. Track the Re s < 0 zero of tile `t02` in alpha_0 (1.0175 up to 1.0550) and compare it with step-1 box `A` (count +1 at 1.0550 and 1.0800): decides whether they are one zero.
2. Time one D evaluation at the 1.0125 guess and at 1.0150, then continue s1 past Im s = 1 - w (alpha_0 below 1.0128) with a start radius that does not scale as 40 / Re k_- (or on the other sheet of k_-). A method change, not a parameter change.
3. Repeat the steps 1.0300 to 1.0200 with a smaller step or a cubic predictor, to test whether the scan then stays inside its grid and NP-scan passes.
4. Decide #5's count at the dilute star by a route that does not extrapolate s1 (an independent code, as #501 is), since this track extrapolates Im s1 = 0.377 there, past 1 - w = 0.2397.

Issue left open for review.
