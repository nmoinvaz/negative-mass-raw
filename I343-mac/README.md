# I343-mac: refit of the settled-mass form P4 over all 24 members and leave-one-route-out predictions (stored runs only)

Machine: the coordinator's Mac (Apple M5, macOS, shared), at most 2 processes, `NUMBA_NUM_THREADS=1 nice -n 10`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/343 (from #323's recommended task 1; related #305, #313, #314, #317, #318, #323).
Code: negative-mass branch `wip/i343-refit-24`, `notes/wormhole_evolution/settled_mass_refit24.py` at b450e9a for the record (note and output at ba31087) (imports `settled_mass_eps_scan.py` (#323), through it `settled_mass_speed.py` (#314)
and `settled_mass_eps.py` (#296), unchanged). Nothing is evolved; every number is read from the stored runs of #266, #267, #283, #295, #305, #313.

## Stage 1: the controls and the planted cases (before any refit over a set that holds X)

`dev/controls_record.1.log` (`settled_mass_refit24.py controls --part=record`, exit 0, 14 s): the fifteen's refit at eps = 1e-3 reproduces #323's printed table (REF, WJ, REF-V3, WJ-V3):
the coefficients, the in-sample and leave-one-out maxima (20 numbers, CTRL323) and the residuals at N1 to N3, X1 to X3, Y1 to Y3 (36 numbers, CTRL323R), each to half a unit of the last
printed digit. #314's PPRED planted data (15 members following P4 exactly, an X-like row, a point displaced by 1e-4) pass through this code with #314's criterion unchanged. 24 planted
members (P4's form with planted coefficients) return those coefficients to 6.6e-15 and zero residuals (5.6e-17) in all 18 fits; with planted offsets (X +9.0e-5, +2.13e-4, +1.98e-4 and
e12 +1.5e-4) all 18 fits equal an independent implementation (normal equations, hat matrix) to 2.7e-14, and the fits that leave out X and e12 return the offsets. The planted minimax
(linear program against an exhaustive search) agrees to 1e-9 (7.687241e-05 against a least-squares in-sample maximum of 9.914727e-05).
No refit over a set that holds X, and no leave-one-route-out prediction, had been read by any code of this issue when these logs were written.

## Stage 2: criteria declared

The record (`analyze --part=record`) refuses to run until this file, with this heading, is committed and pushed. Before this section was committed no code of this issue had fitted any set that
holds N, X or Y and read a residual of the nine (the control above fits the fifteen only, as #323 did). Development (`dev/`) read the fifteen and B0 only: `--part=dev` does not load N, X, Y.

Seen before this section, and not used to choose any criterion or code: (1) #323's printed rows, at eps = 1e-3 the fifteen's refit predicts X1 to X3 to +9.00e-05, +2.13e-04, +1.98e-04 (REF),
its in-sample maximum is 5.51e-05 (at e12); the coordinator's qualifier in #323's note: over the fourteen (no e12) X2 and X3 are 1.77e-4 and 1.44e-4 at 1e-3 and fall steadily to 7.4e-5 and 7.8e-5
at 1e-2. (2) The development logs (the fifteen only): leaving the delta route out predicts e12 to +1.41e-04, leaving W out predicts W3 to +8.6e-05 (REF, with e12); the fifteen's minimax is 4.2e-5
(3.4e-5 without e12). (3) The auto-memory line of #317: "a 17-point V3 refit with X has in-sample 2.3e-5" (V3 at eps = 1e-2, fifteen minus e12 plus X1 to X3), a parallel runner's post hoc finding at a
different eps and fit set.
Prior (not a criterion): X1 to X3 from the 21 (20) stay beyond 6e-5 under every reading (X2, X3 above 1e-4); the in-sample maximum over the 24 exceeds 6e-5 with e12, and probably without it;
leaving out delta (e12 lies off the form) or W misses by more than 6e-5; leaving out B, C, N, Y stays within it.

### What is read, and the fits

Readings at eps = 1e-3 (the departure of |odd|/r = 1e-3), per member, from `settled_mass_eps_scan.reading_sets` (imported unchanged): REF (#266's `member_at`, #267's `speed_at`), WJ (#314's joint
fit of (r_th, s_th), the speed REF's), and each with B0's reading at the same eps subtracted (V3: r_th - (r_th(B0) - 1) and rdot_th - rdot_th(B0), #296). The headline is REF; the other three
show whether the reading matters (the answer is called reading-independent only if the pass or fail of each check below agrees across the four).

Form (P4 of #295, frozen definition): y = M / r_th - M_0 = a gamma_1 + b gamma_1^2 + c rdot_th, M_0 = 0.223086 fixed, plain least squares, no intercept, no weights, `s3.fit`; the residual is
M - r_th (M_0 + a gamma_1 + b gamma_1^2 + c rdot_th). Bar 6e-5.

Members (24) by route: B = B0.025, B0.05, B0.1, B0.125; delta = e7, e9, e10, e11, e12 (delta = 1e-7, 1e-9 to 1e-12 at B = 0.1); W = W1 to W3; C = C1 to C3 (these 15 are #295's fifteen);
N = N1 to N3 (#295); X = X1 to X3 (#305); Y = Y1 to Y3 (#313). e12 is the delta = 1e-12 member at B = 0.1.

Fits (every one with e12 in the fit set, "with", and without it, "noe12"; e12's own residual is printed from every fit that leaves it out; 18 fits per reading, 72 in all):

| fit | fit set (with / noe12) | residual reported at |
|---|---|---|
| ALL | all 24 (24 / 23) | in-sample and leave-one-out over the fit set, the maximum and per member |
| X21 | the 21 members that are not X1 to X3 (21 / 20) | X1 to X3 |
| LO_B, LO_delta, LO_W, LO_C, LO_N, LO_X, LO_Y | the members outside the route (20, 19, 21, 21, 21, 21, 21 / 19, 19, 20, 20, 20, 20, 20) | the route's members |

X21 and LO_X are the same fit (the issue lists both): both are printed, and PLAN asserts the identity. LO_delta with and without e12 is the same fit (e12 is in the route left out): it is printed
twice and PLAN asserts it. The development partition has the fifteen only: ALL = the fifteen, "X21" = the eleven that are not B0.05, e9, W2, C2 predicting these four stand-ins, and LO over B, delta, W, C.

Reported besides the residuals (gate nothing, not criteria): the coefficients, the design's condition number, the leverage of the predicted members, the minimax (the smallest possible largest
|M - predicted| at any coefficients, over the ALL fit set and over the X21 fit set, with X's residual at those coefficients; linear program and an exhaustive search over four-member active
sets, which share nothing).

### Declared verdicts (each can fail; a failure is a result, not something to fix; no criterion is changed after the data)

| id | statement | count |
|---|---|---|
| `P24_<reading>_<var>` | the refit over the ALL fit set describes every member of it within 6e-5 (in-sample maximum) | 8 |
| `PX21_<reading>_<var>` | the refit over the 21 (20) predicts X1 to X3 within 6e-5 | 8 |
| `PLO_<route>_<reading>_<var>` | the refit over the members outside the route predicts the route within 6e-5 | 56 |

The issue's acceptance reads: in-sample maximum over the 24 at most 6e-5 and X predicted from the 21 within 6e-5, or the residuals reported, with and without e12. It is "met as stated" if P24 and PX21
pass for REF with and without e12, and "met (residuals reported)" otherwise. The 72 outcome checks are results: the script exits 1 when any fails, by design.

Controls and planted checks (11, gating; each has a `--mutate=` below):

| id | what |
|---|---|
| CFG | M_0, P4, bar, route sizes 4, 5, 3, 3, 3, 3, 3, the four readings, eps |
| PLAN, PLAN_PLANTED | the plan's fit and predicted sets (real data and the planted 24): disjoint, covering, X21 predicts X (and equals LO_X), LO predicts its route, e12 where it belongs, sizes as declared |
| FRZ | the fifteen's REF refit at 1e-3 returns #295's frozen (a, b, c) to 1e-9 |
| CTRL323 | the fifteen's refit at 1e-3 reproduces #323's printed (a, b, c), in-sample and LOO maxima, four readings, 20 numbers, half a unit of the last digit |
| CTRL323R | the same fit's residuals at N, X, Y reproduce #323's printed ones, four readings, 36 numbers (record only) |
| PPRED | #314's planted data through this code's fit, prediction and LOO with #314's criterion unchanged |
| PL_EXACT | 24 planted members on P4's form with planted coefficients (0.2296, 0.2834, 0.7658): all 18 fits return them to 1e-9 and have residuals at most 1e-12 |
| PL_OFF | the same 24 with planted offsets in M (X +9.0e-5, +2.13e-4, +1.98e-4; e12 +1.5e-4): all 18 fits equal an independent implementation (normal equations, hat matrix) to 1e-9, with their summary maxima, and the fits that leave out X and e12 return the offsets to 1e-12 |
| MMX, MMX_REAL | the minimax by linear programming equals an exhaustive search to 1e-9 (planted: 0 for exact data; offsets: LP 7.687241e-05, search 7.687241e-05, least squares 9.914727e-05; real: the eight ALL sets and the eight X21 sets) |

Stage 1 results (already read, `dev/controls_record.1.log`): all of CFG, PLAN, PLAN_PLANTED, FRZ, CTRL323, CTRL323R, PPRED, PL_EXACT, PL_OFF, MMX pass.

### Post hoc (declared here, gates nothing)

The coefficients of the 24 and the 21 against the fifteen's; the ALL and X21 fits at eps = 2e-3, 5e-3, 1e-2 (the other thresholds of #323's grid), all four readings, with and without e12; the per-member
in-sample table; the leverage table; the in-sample maxima of the ALL fit by route; the minimax block.

### Mutations (15)

One breakage of an input or a rule each, `--mutate=NAME`. The effect on the controls and planted checks was computed on the development partition (`dev/mut_final/`, every mutation MATCH) before this section
was written; outcome checks flip under some mutations (printed apart, not part of MATCH). Record-only controls are declared by reasoning: CTRL323R compares the fifteen's signed residuals at N, X, Y, so
it fires under every mutation that changes those residuals (a coefficient, M_0, the r_th factor, the sign, the reading, the fifteen's fit set) and under none that changes only the plan, the maximum or
the minimax.

| mutation | what it breaks | newly fires (computed in development) | record-only (declared) |
|---|---|---|---|
| `coef_c` | c x 0.8 in every prediction | CTRL323, PL_EXACT, PL_OFF, PPRED | CTRL323R |
| `m0_shift` | M_0 = 0.223095 | CTRL323, FRZ, PL_EXACT, PL_OFF, PPRED | CTRL323R |
| `no_rscale` | prediction without the r_th factor | CTRL323, PL_EXACT, PL_OFF, PPRED | CTRL323R |
| `keep_e12` | the without-e12 fits keep e12 | PLAN, PLAN_PLANTED, PL_OFF | none |
| `x_leak` | X1 in the X21 fit set | PLAN, PLAN_PLANTED, PL_OFF | none |
| `route_off1` | each leave-out keeps the route's first member | PLAN, PLAN_PLANTED, PL_OFF | none |
| `e12_move` | e12 filed under route B | CFG, PLAN, PLAN_PLANTED | none |
| `sign_res` | residual = predicted - M | PL_OFF | CTRL323R |
| `max_skip` | the maxima skip the last member | PL_OFF | none |
| `wj_as_ref` | WJ and WJ-V3 read as REF and REF-V3 | CTRL323 | CTRL323R |
| `v3_off` | V3 readings without the subtraction | CTRL323 | CTRL323R |
| `drop_e12_ctrl` | the control's fifteen drops e12 | CTRL323, FRZ | CTRL323R |
| `bar_loose` | bar 6e-4 | CFG, PPRED | none |
| `mmx_l2` | the minimax replaced by the least-squares maximum | MMX, MMX_REAL | none |
| `loo_no_refit` | leave-one-out = in-sample residual | CTRL323, PL_OFF | none |

The driver was edited once after the first development pass (PLAN gained the X21 = LO_X identity, and the output gained the ALL fit's in-sample maxima by route and the minimax over the X21 set; no
check id was added or removed): the development baseline (`dev/analyze_dev.2.log`), the 15 development mutations (`dev/mut_final_2/`, all MATCH, equal to `dev/mut_final/`) and the controls
(`dev/controls_record.2.log`) were rerun on the final code; `dev/*.1.log` and `dev/mut_final/`, `dev/mut_1/` are the earlier passes. A first dry-run mutation pass was stopped by its PID before the edit
(`dev/mut_dryrun_stopped_1/`). The mutations were also run on the dry-run path (`--part=dryrun`, the record's code path, post hoc block included, with nine of the fifteen duplicated under the names of N, X, Y;
`dev/analyze_dryrun.2.log`, `dev/mut_dryrun_2/`: 15 of 15 MATCH, no traceback) to catch crashes before the record (#323's mutated record runs crashed in a post hoc block).

### Limits declared

D = 4, delta = 1e-8, family G with its ghost pulse unchanged, the stored points at h = 0.005 only; eps = 1e-3 for the gating (the other thresholds are post hoc); the frozen form with M_0 = 0.223086;
the reference reading and WJ and their V3 variants. Not read: eps below 1e-3 (#344), the first-order mode projected out (#341), a fourth departure quantity in the residual (#306), the prediction along
each member's trajectory (#332), a blind route at leverage 0.4 to 1.0 (#342).

## Stage 3: the record and its results

`record/analyze_record.1.log` (`settled_mass_refit24.py analyze --part=record`, code b450e9a, exit 1 by design, 57 s): 83 checks, the 11 controls and planted checks pass (CTRL323R: all 36 printed
numbers of #323 reproduced), 33 of the 72 outcome checks fail. No criterion, threshold, fit set or code was changed after the record was read. The record ran once; there is no `.2`.

Largest |M - predicted| at eps = 1e-3 (bar 6e-5; ALL is the in-sample maximum over its fit set; X21 and LO_X are the same fit; LO_delta with and without e12 is the same fit):

| reading | e12 | ALL | X21 = LO_X | LO_B | LO_delta | LO_W | LO_C | LO_N | LO_Y |
|---|---|---|---|---|---|---|---|---|---|
| REF | with | 9.93e-05 | 1.78e-04 | 3.12e-05 | 1.48e-04 | 2.86e-05 | 5.88e-05 | 3.83e-05 | 6.02e-05 |
| REF | without | 5.99e-05 | 1.54e-04 | 4.44e-05 | 1.48e-04 | 3.15e-05 | 4.91e-05 | 2.92e-05 | 6.42e-05 |
| WJ | with | 8.95e-05 | 1.63e-04 | 2.36e-05 | 1.37e-04 | 2.97e-05 | 5.29e-05 | 2.56e-05 | 5.45e-05 |
| WJ | without | 5.20e-05 | 1.32e-04 | 2.13e-05 | 1.37e-04 | 3.23e-05 | 4.66e-05 | 1.72e-05 | 5.81e-05 |
| REF-V3 | with | 9.95e-05 | 1.79e-04 | 3.09e-05 | 1.49e-04 | 2.82e-05 | 5.84e-05 | 3.79e-05 | 6.04e-05 |
| REF-V3 | without | 6.06e-05 | 1.56e-04 | 4.38e-05 | 1.49e-04 | 3.12e-05 | 4.86e-05 | 2.87e-05 | 6.44e-05 |
| WJ-V3 | with | 8.97e-05 | 1.64e-04 | 2.33e-05 | 1.37e-04 | 2.94e-05 | 5.33e-05 | 2.52e-05 | 5.46e-05 |
| WJ-V3 | without | 5.23e-05 | 1.32e-04 | 2.08e-05 | 1.37e-04 | 3.19e-05 | 4.70e-05 | 1.68e-05 | 5.83e-05 |

Outcome checks (72): P24 5 of 8 fail (all four with e12; REF-V3 without it, 6.06e-5), PX21 8 of 8 fail, PLO 20 of 56 fail (delta 8, X 8, Y 4: REF and REF-V3, with and without e12).
Minimax over the 24: 7.003e-05 (REF, REF-V3), 6.044e-05 (WJ, WJ-V3); over the 23 without e12: 5.066e-05, 4.229e-05; the LP equals the exhaustive search on all 16 sets (6.5e-18).
Coefficients (a, b, c), REF with e12: ALL (0.22917, 0.29798, 0.71565); X21 (0.22966, 0.28509, 0.75462); the fifteen's (0.22963, 0.28342, 0.76577). Without e12: ALL (0.22849, 0.30721, 0.70870); X21 (0.22903, 0.29504, 0.74313).
Prior (stage 2) against the outcome: X from the 21 beyond 6e-5 with X2, X3 above 1e-4 (met: 1.78e-4, 1.60e-4; WJ 1.26e-4, 1.63e-4); the 24 in-sample above 6e-5 with e12 (met, 9.93e-5)
and "probably without" (not met for REF, WJ, WJ-V3: 5.99e-5, 5.20e-5, 5.23e-5; met for REF-V3, 6.06e-5); leaving out delta or W misses by more than 6e-5 (delta met, 1.48e-4; **W not met, 2.9e-5**: the
development partition's leave-W-out miss of the fifteen alone, 8.6e-5 at W3, falls to 2.9e-5 once N, X, Y are in the fit); B, C, N, Y stay within it (B, C, N met; Y not met under REF and REF-V3: 6.02e-5 to 6.44e-5).
Three verdicts lie within 1.2e-6 of the bar, less than the roundoff realization of M (<= 2.1e-6, #283, #295, not remeasured): P24_REF_noe12 (5.988e-5, passes), PLO_Y_REF_with (6.02e-5, fails),
PLO_C_REF_with (5.88e-5, passes); they stand as declared.

### Mutations on the record (15)

| mutation | newly fires (declared, computed in development) | record-only CTRL323R (declared) | result on the record |
|---|---|---|---|
| `coef_c` | CTRL323, PL_EXACT, PL_OFF, PPRED | fires | MATCH (exit 0) |
| `m0_shift` | CTRL323, FRZ, PL_EXACT, PL_OFF, PPRED | fires | MATCH (exit 0) |
| `no_rscale` | CTRL323, PL_EXACT, PL_OFF, PPRED | fires | MATCH (exit 0) |
| `keep_e12` | PLAN, PLAN_PLANTED, PL_OFF | none | MATCH (exit 0) |
| `x_leak` | PLAN, PLAN_PLANTED, PL_OFF | none | MATCH (exit 0) |
| `route_off1` | PLAN, PLAN_PLANTED, PL_OFF | none | MATCH (exit 0) |
| `e12_move` | CFG, PLAN, PLAN_PLANTED | none | MATCH (exit 0) |
| `sign_res` | PL_OFF | fires | MATCH (exit 0) |
| `max_skip` | PL_OFF | none | MATCH (exit 0) |
| `wj_as_ref` | CTRL323 | fires | MATCH (exit 0) |
| `v3_off` | CTRL323 | fires | MATCH (exit 0) |
| `drop_e12_ctrl` | CTRL323, FRZ | fires | MATCH (exit 0) |
| `bar_loose` | CFG, PPRED | none | MATCH (exit 0) |
| `mmx_l2` | MMX, MMX_REAL | none | MATCH (exit 0) |
| `loo_no_refit` | CTRL323, PL_OFF | none | MATCH (exit 0) |

15 of 15 MATCH on the record: `record/mut_lane1/` (coef_c, m0_shift, no_rscale, keep_e12, x_leak, route_off1, e12_move, sign_res) and `record/mut_lane2/` (max_skip, wj_as_ref, v3_off, drop_e12_ctrl, bar_loose, mmx_l2, loo_no_refit),
baseline `record/analyze_record.1.log`; no traceback in any log; two lanes, nice 10, the Mac at load 20 to 45 from other sessions.

### Defects and discrepancies (mine)

- The first issue post called the Y verdict "within 4e-6 of the bar"; the numbers are 6.02e-5 to 6.44e-5 (largest excess 4.4e-6 at REF-V3 without e12).
- X21 and LO_X are the same 21-member fit: the issue lists both, the plan carries both, PLAN asserts the identity. I added that assertion after the first development pass (no check id changed) and reran the
  development baseline and mutations on the final code; the first dry-run mutation pass was stopped by its PID before the edit.
- The prior for W was wrong (above). No discrepancy with #323 or #314: CTRL323R reproduces #323's printed residuals at N, X, Y for four readings, and FRZ reproduces #295's coefficients.
