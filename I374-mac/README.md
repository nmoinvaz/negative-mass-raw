# I374-mac: logs of notes/warp/conical_degeneration.py (where the analytic conical members degenerate, and S along them)

Machine: the coordinator's Mac (Apple M5, macOS, shared with other agents), Python 3.14 of `~/Source/negative-mass/.venv` (numpy,
scipy, sympy 1.14.0, mpmath 1.3.0), the crate `notes/warp/conical_global/` built in the worktree (`cargo build --release -j 2`), nice 10,
at most 2 processes. Issue: https://github.com/nmoinvaz/negative-mass/issues/374. Branch `wip/i374-conical-degeneration` at a8099d6
(main plus #349), worktree `~/Source/negative-mass-i374`. Written 2026-11-28, before the runs of record and before any scratch run on a
member of #167 or on the grid. Stop condition: a single run not finished after 1 h of wall time is stopped and reported. Memory is
reported, never a stop condition.

## Question

#349 (`conical_closure_eta0.md`): on every conical shift u = F(x/rho) through eta = 0 with F(0) = f not in {0, +-1}, F'(0) = g != 0
(the analytic two-parameter family, F''(0) = -g^2/f), the sum S = O+ + O- = 4 h E of the Frobenius coefficients of the null pair is a
real-analytic function near eta = 0 with the leading term -8 g (f^2 - 1)/eta, so closure fails on 0 < |eta| < eta_1, and by the identity
theorem on every open subset of (0, eta_a), eta_a the first eta where the member degenerates. Here: find eta_a on each member
(on both sides), track S up to it and beyond, and say whether closure can hold beyond.

Degenerations (the issue's list), at rho = 1, in the own-Ricci hats of `conical_closure.py`:

| name | condition | note |
|---|---|---|
| `F'=0` | F'(eta) = 0 (h = eta^2 F'^2/2 = 0) | k, m = u_rho (L2 +- w L1) lose their normalization |
| `S11=0` | Sigma = 4 h S11 = 0 (a polynomial in the jets), a sign change | w^2 = -S11/h = -Sigma/(4 h^2): w^2 <= 0 where Sigma >= 0, the pair is not real |
| `fold` | dN/dF'' = 0 on the member | F'' has a square-root branch point; the real member ends |
| `F->0` | F -> 0 with F' -> infinity, F ~ c (eta* - eta)^alpha | F is not analytic; the real member ends |
| `a3->0` | F^2 - eta^2 - 1 = 0 | NOT a degeneration if F'' stays finite (#185 section 5); recorded as `kappa=0` |
| other blow-up | max(|F'|, |F''|) > 1e12 with neither of the two kinds | an end of the real member |

eta_a := the smallest |eta| of the first four kinds (F'=0, S11=0 as the first sign change, fold, F->0, other blow-up). eta_F :=
the end of the member's real-analytic domain: the first fold, F->0 or other blow-up, or "> 200" if there is none to |eta| = 200.

## What was explored before this README (not of record)

1. By hand, from the notes. S = 4 h E, E = Wd(L2, L2) + w^2 Wd(L1, L1), is a RATIONAL function of (eta, F, F', F'', F''') (w enters
   E only as w^2 = -S11/h; B, which has w, is not in S). F''' is -(N_eta + F' N_F + F'' N_F')/N_F'', analytic where N_F'' != 0. So on
   the maximal interval where F is real-analytic with N_F'' != 0, S is MEROMORPHIC, with poles possible only where h = 0 or S11 = 0.
   The identity theorem for meromorphic functions then carries #349's "S is not identically zero near eta = 0" across F' = 0 and
   S11 = 0: closure fails on every open subset of (0, eta_F) on which the pair is real, and the poles at F' = 0 and S11 = 0 do not
   stop the argument. This is a hypothesis for the runs to test (numerically: S has isolated zeros and poles at the F'=0 and S11=0
   points and nowhere else; it does not vanish on an interval), and a statement for the note to prove by hand. It makes the issue's
   eta_a the end of the REAL pair (w^2 > 0 can fail beyond S11 = 0) and eta_F the end of the member.
2. The planted code was written and run first (as the issue orders): the flow, its events, `scan_S`, `analyze_S` on planted
   shifts (polynomial shifts F = f0 + g0 eta + a2 eta^2 + a3 eta^3 with N = F'' - F''(eta), whose F'=0 and Sigma=0 places and S are
   exact in sympy; a planted fold, a planted F -> 0, a planted crossing of F^2 = eta^2 + 1; constructed arrays for the analyzer).
   `dev/planted_baseline_*.log`, the controls `dev/planted_ctl_*.log`. Their pass criteria were chosen on the planted data, which is
   allowed (exact references). No member of #167 and no grid member was integrated, and no S of a real member was computed, before
   this README. What I know about the members is #167 section 4 as printed: the class counts of the 200 walks (F->0 50, fold 56,
   a3->0 40 of which 18 with overflow, other 6, log-log 30), none FAMILY.

## Members

- M100: #167's forward map. F(0) = f in {0.1, 0.25, 0.5, 0.75, 1.5, 2, 3, 5, -0.5, -2}, F'(0) = g in +-{0.01, 0.1, 1, 10, 100},
  F''(0) = -g^2/f (100 members).
- MG: a grid off M100's values. f in {0.2, 0.4, 0.6, 0.8, 0.9, 1.1, 1.25, 1.75, 2.5, 4, 8}, g in +-{0.03, 0.3, 3, 30}
  (88 members).
- Both sides: each member on eta > 0 and on eta < 0 (|eta| <= 200). 188 members, 376 member-sides.
- f, g are the doubles of the decimal literals; both routes start from the same doubles and F''(0) = -g^2/f.
- Symmetries (exact in N): (eta, g) -> (-eta, -g) (the minus side of (f, g) is the plus side of (f, -g)); (F, g) -> (-F, -g) (the
  member (-f, -g) has the same events at the same eta). S is invariant under the first and changes sign under the second.

## Routes

- A (`flow`, scipy DOP853, rtol 1e-13, atol 1e-16, max step 0.01 in the parameter): N = 0 as a curve in (eta, F, F', F''), the flow
  d eta/ds = N2, dF/ds = F' N2, dF'/ds = F'' N2, dF''/ds = -(N_eta + F' N_F + F'' N_F') (N2 = dN/dF''), normalized to unit weighted
  speed. N is a first integral, the flow is regular at N2 = 0 (a fold turns eta back), and it needs no root tracking. Events: F' = 0
  and Sigma = 0 (non-terminal, all recorded), F = 0 and F^2 - eta^2 - 1 = 0 (non-terminal), fold = N2 changes sign, blow-up
  max(|F'|, |F''|) > 1e12, |eta| = 200 (terminal). A blow-up end is classified and located: F -> 0 by the zero of F/F' extrapolated
  (linear in eta for any power), a3 -> 0 / other by the zero of 1/F''' (a pole of F''').
- C (the crate `conical_global`, double-double Taylor steps, called through `walkstate`, its Domb-Sykes locator for singular ends with
  its bar): states on a geometric grid eta_j = 1e-3 * 1.02^j (|eta| <= 200 or the singular end), chained from the last state; sign
  changes of F' and Sigma bracketed by the grid and bisected to 1e-13 relative; the crate's end (Singular x* with bar, NonFinite,
  End). S at 40 digits on the crate's states (S_at: `pair` and `EB` of conical_closure, F''' from N).
- Independence: A and C share N (conical_closure's hats, checked equal to det_classify's N in `geom`), the formula of Sigma and S
  (`pair`, `EB`), and nothing in the integrators (a scipy flow of an equation that carries no root tracking, against double-double Taylor
  steps of the implicit cubic). The S formula is checked independently by `planted_S` (exact sympy derivatives of u(x, rho)), `near0`
  (#349's Laurent series, a different derivation) and `coord_s` (k built from u(x, rho) and differentiated numerically at 40 digits,
  no E, no B, no `Deta`).

## Checks and criteria (each can fail; frozen by this README)

Planted (run first; reference values exact in sympy or mpmath):

| check | criterion (pass iff) |
|---|---|
| `geom` | N of the hats equals det_classify.conical_N() identically; Sigma = 4 h S11 is a polynomial |
| `planted_f1` | on P1b, P1c, P4 (planted shifts, eta <= 3) the zeros of F' found by `flow` equal the exact roots in count and to 1e-10; the member runs to eta_max |
| `planted_sig` | on P1a the two zeros of Sigma (a window of w^2 < 0 between them) equal the exact roots to 1e-10 |
| `planted_fold` | the fold of N = F''^2 - c^2 (eta* - eta) is found at eta* = 7/5 to 1e-10 |
| `planted_f0` | the F -> 0 end of alpha F F'' = (alpha - 1) F'^2 (alpha = 7/20, eta* = 13/10) is classified `F->0` and located to 1e-9 |
| `planted_kappa` | on P4 every crossing of F^2 = eta^2 + 1 on (0, 3) is recorded to 1e-10 and none ends the member |
| `planted_S` | on P1a, P1b, P1c: S at 8 points equals the exact S (sympy derivatives in (x, rho)) to 1e-9 of the scale of its terms; `scan_S` on (1e-3, 3) finds exactly the zeros of the exact numerator (to 1e-9) and no pole outside the exact denominator's roots; no flat run |
| `planted_analyzer` | `analyze_S` counts the 2 simple zeros of sin(7 eta), and flags the constructed interval of zeros and 1e-13 noise on [0.5, 1] as flat |

Members (after this README; thresholds are fixed here):

| check | criterion (pass iff) |
|---|---|
| `members_A` | on all 376 member-sides, route A (i) ends at a terminal event with solver status 0 or 1 (no step failure), (ii) |N|/sum|terms of N| <= 1e-9 at 50 points before the end with |F''| <= 1e6, (iii) `symmetry`: the end kind and eta_a, eta_F, and every F'=0, S11=0 event of side - of (f, g) equal those of side + of (f, -g) to 1e-9 relative, and (F, g) -> (-F, -g) on the M100 pairs (-0.5, g)/(0.5, -g), (-2, g)/(2, -g) to 1e-9 |
| `members_C` | on all 376 member-sides, route C against route A: (i) the same events F'=0 and S11=0 up to eta_F: the same count, each within 1e-8 (absolute for |eta| < 1, relative above); (ii) the same end kind under the map fold-fold, F->0-F->0, End-eta_max, a3->0 or NonFinite-kappa with `kappa=0` or a `blowup` of kind a3->0, other-other, F->inf-other; (iii) the end eta* within 1e-8 + 3 bar of the crate's bar (the crate's own bar, not an enclosure); at an a3->0 end of the crate the continuation beyond is not compared and is counted; (iv) F, F', F'' of A and C at 20 grid points up to 0.9 eta_F agree to 1e-7 relative (F'' to 1e-6) |
| `S_scan` | on the C states of each member-side on (0, eta_F), the grid above plus closing points eta_F (1 - d), d = 1e-2, 1e-3, 1e-4: (i) `analyze_S` flat is False (|S|/scale <= 1e-9 at 3 consecutive points never occurs); (ii) every sign change of S is located by bisection to 1e-12 relative and classified a zero (|S|/scale <= 1e-6 there) or a pole; (iii) every pole lies within 1e-6 relative of an F'=0 or S11=0 event or of eta_F; (iv) the number of zeros and poles is recorded on (0, eta_a) and on (0, eta_F) |
| `near0` | on the + side of each of the 188 members at eta_p = 1e-5/(1 + |g|): |S - S2|/|S| <= 1e-6, S2 = -8 g (f^2 - 1)/eta - 4 g^2 (3 f^2 + 5)/f (#349's series, in which O+ = O(eta^3) is negligible) |
| `coord_s` | at 3 points (0.1, 0.4, 0.8 of min(eta_a, 50)) of 12 members (6 of M100, 6 of MG, listed in the script) S from `coord_O` (k built numerically from u(x, rho) = cubic Taylor polynomial of F, mpmath numerical derivatives at 40 digits, rho = 1) equals S from E to 1e-8 of the scale |
| the acceptance of the issue | S nonzero before eta_a except at isolated points: `S_scan` (i) and (iv) on (0, eta_a) hold for every member-side; the task FAILS if S vanishes on an interval of any member-side |

`geom`, `members_*`, `S_scan`, `near0`, `coord_s` are the checks of record. A check that fails is a result and is reported. No
threshold or point is changed after data. If route A cannot integrate a member (status -1) the member is reported as failing (i), not
dropped.

## Controls (`--mutate=NAME`, each local to its target check; effects computed in a development run, appended below before the runs of record)

| name | target | change |
|---|---|---|
| `geom-sig` | `geom` | Sigma with the coefficient 2 of the F1^2 eta term in the square replaced by 1 |
| `geom-n` | `geom` | N compared against `conical_N(c33=3)` |
| `ev-f1` | `planted_f1` | the F'=0 event is F' - 1e-3 |
| `ev-sig` | `planted_sig` | the Sigma event with the square's 2 F'^2 eta replaced by F'^2 eta |
| `ev-fold` | `planted_fold` | the fold event is N2 - 0.05 sign(N2 at the start) |
| `loc-q` | `planted_f0` | the F -> 0 locator extrapolates F in place of F/F' |
| `ev-kappa` | `planted_kappa` | the kappa event is F^2 - eta^2 - 1.01 |
| `s-f3` | `planted_S` | the sign of F''' in S |
| `an-run` | `planted_analyzer` | the flat run length is infinite |
| real-data controls | | named and their effects computed after the real code is run once (appended as A1, before the runs of record) |

## Run plan

`scripts/run_record.sh`-style: planted checks (about 1 minute), then the members in a detached run (nohup, nice 10), logs numbered, rc
files, one process; the crate scan of 376 sides is chained per side and writes `record/members_<side>.json` incrementally.

## Computed effects of the planted controls (development run 02, before any member run; logs `dev/planted_ctl_*.02.log`)

Baseline `dev/planted_baseline_02.log`: 8 of 8 planted checks pass (errors against the exact places: F'=0 at most 8.9e-16, Sigma=0
5.6e-17, fold 1.3e-15, F->0 end 7.6e-15, kappa=0 2.1e-15, S against exact derivatives 1.3e-14 of its scale). Each control exits 1,
fails its target check and no other.

| control | what it did on the planted data |
|---|---|
| `geom-sig` | Sigma differs from 4 h S11: `geom` false on the polynomial test |
| `geom-n` | N of the hats differs from `conical_N(c33=3)`: `geom` false |
| `ev-f1` | F' = 0 found at 0.33233 and 1.00100 in place of 1/3 and 1: error 1.0e-3 |
| `ev-sig` | Sigma = 0 found at 0.099650, 0.120483 in place of 0.098527, 0.119556: error 1.1e-3 |
| `ev-fold` | fold found at 1.39972 in place of 1.4: error 2.8e-4 |
| `loc-q` | F -> 0 end at 1.30000004 in place of 1.3: error 3.7e-8 (a locator on F in place of F/F' misses the 1e-8 bar) |
| `ev-kappa` | kappa = 0 at 0.19310, 1.41795, 2.82555 in place of 0.19091, 1.41934, 2.82518: error 2.2e-3 |
| `s-f3` | S differs from the exact S by 2.2 of its scale on P1b; the zeros found are 0.1577, 0.2642, 0.5363, ... not the exact ones |
| `an-run` | the interval of zeros and the noise are not flagged flat (run 40 and 101 against an infinite requirement) |

## Amendments

**A1, mechanics runs before the member runs (disclosed; written 2026-11-28 before the runs of record).** To time the crate chain and
route A I ran, on single member-sides: the minus side of (2, 1) (crate chain, 319 states, 2.3 s: it ended at a3->0 at eta = -0.52763467);
the plus side of (2, 1) (`process_side`, 5.8 s: A and C reach 200 with no F'=0 or S11=0 event, states agree to 7e-12, S has no zero and no
pole on (0, 200)); the plus side of (3, 0.1): route A did not finish in 10 min (F'' creeping up to 1.5e3 while eta advanced by 1e-7: the a3 -> 0
end, F'' ~ ln), the crate chain ended NonFinite at x = 3.237641721 (kappa end); then six control sides (`dev/ctl_records_03.jsonl`) and the member checks on them
(`dev/members_dev_01.log`: 5 of 5 pass, near0 on all 188 members worst 5.7e-8, coord_s worst 1.4e-38 of the scale). These are results on
members; the criteria above were written before them and are not changed by them except as stated in A2.

**A2, code and one tolerance fixed after A1, before the runs of record.**
1. Route A gets a terminal event `kappa_end`: |F^2 - eta^2 - 1|/(F^2 + eta^2 + 1) <= 1e-7 with |F''| > 100. It is the end A reaches at the a3 -> 0
   walks (A cannot cross that region in finite time: the normalized flow slows as F'' grows like ln); eta_kappa is located by a linear
   extrapolation of kappa(eta) over the last 14 points (spread of two windows reported). A also gets a wall-time budget of 300 s per flow (terminal
   `budget`, counted as a failure of `members_A` (i)) and a guard against a non-finite right-hand side (status -2, also a failure). Neither route continues past an a3 -> 0
   end, so for those members eta_F is "not below eta_kappa", not shown to be an end of the member (#185: it is an analytic crossing at three points).
2. The mapping of (ii) holds with `kappa_end` of kind a3->0 counted as a `blowup` of kind a3->0. The location tolerance (iii) at an a3 -> 0 end is
   1e-6 + 3 bar (the crate's eta* for these ends is known to 1e-6 only, #167 section 4; for NonFinite it is the last step before the overflow), not
   1e-8 + 3 bar. On (3, +-0.1) the two routes differ by 6.0e-9. All other tolerances are as above.
3. The crate grid starts at 1e-6 (ratio 1.02 as declared): folds exist at eta* = 8.5e-4 and below on the plus side (#167 section 4), under the first point of 1e-3.
4. JSON records of the member-sides: `record/sides_plus.jsonl`, `record/sides_minus.jsonl` (one line per member-side, resumable).

**Run 01 of record and A3.** Run 01 (`record/sides_plus.jsonl`, `sides_minus.jsonl`, `record/run_checks_01.log`; 376 member-sides, 37 min, rc 0 for the
runs, 1 for the checks) FAILED two checks, as written, with the code of A2: `members_A` (34 member-sides with N drift above 1e-9, up to 3.8e-4, all at |g| >= 10; 12 of the
34 are listed in the log) and `members_C` (60 failures: states of A and C differing by up to 4.4e-3 at the same members, the same cause; 6 ends that A labeled `other` where the crate
labels `F->0`, with locations 2.5e-9 to 6.7e-8 apart; (2,-100) and (3,-100) 1.2e-8 and 1.5e-8 apart). `S_scan`, `near0`, `coord_s` and the planted checks passed in run 01.
The cause of the first: the flow is neutrally stable transversally to N = 0, so a 1e-13 local error grows along the members (relative state error 4.6e-14 at eta = 1, 7.7e-10 at 10,
4.5e-5 at 30 on (2, 100)). The cause of the second: A's classifier took F -> 0 for any end with F' -> infinity and F finite (F/F' vanishes at eta* for those too), and
called F -> 0 ends with a small exponent `other` (F ~ delta^0.08 is not small at delta = 1e-11), so that it extrapolated the wrong field.

A3 changes route A before run 02, not a criterion. (1) The flow gets an attracting term for N = 0, dy/ds = V/nu - 20 N grad N/|grad N|^2 (zero on the member, so the member
and its events are the same curve; on (2, 100) the states then agree with the crate to 2e-14 at eta = 190 and N drifts 1e-15). (2) The end classifier takes F -> 0 when
delta |F'|/F at the zero of F/F' equals the exponent 2/(eta*^2 + 4) of the small-F balance (#167 section 3) to 10% (the crate's own label test is a 10% test too);
otherwise it extrapolates F''/F''' (the power-law X/X' rule on the most singular field) and calls the end a3 -> 0 if F^2 - eta^2 - 1 is relatively below 1e-3, `other` if not.
On (2, -100) A and the crate then agree to 8.6e-14. (3) Run 01 had no F'=0 event and no S11=0 event on any of the 376 sides, hence no pole of S: the controls `real-f1` and
`scan-pole` are defined on shifted or planted features (`real-f1`: F' - 0.05, a crossing that exists on members reaching eta ~ 10; `scan-pole`: S changes sign at |eta| = 1), and
`real-rtol` is replaced by `real-stab` (stab = 0). Run 02 writes `record/sides_<side>_02.jsonl`, logs `record/run_<side>_02.log`, checks `record/run_checks_02.log`. After run 01 the
sides (0.1, -0.01), (2, -100), (0.5, -0.1), (3, 10), (1.5, 100), (3, 0.1) were rerun to test A3 (A and C at 1e-13 at the ends and in the states). Run 01's files are kept as they are.

**Run 02 of record and A4.** Run 02 (`record/sides_plus_02.jsonl`, `sides_minus_02.jsonl`, `record/run_<side>_02.log`, 376 member-sides, 45 min wall at nice 10 on a loaded Mac; the logs of
run 01 are kept) and its checks `record/run_checks_02.log`: 13 of 14 checks pass (`members_A` passes: N drift 3.8e-13 at worst, 208 symmetry pairs; `S_scan`, `near0`, `coord_s`, the planted checks and
the new `f1_locus` pass). `members_C` FAILS on 2 sides: (4, -30) plus side and (4, 30) minus side (mirror images): the crate labels the end `a3->0`, route A `other`, and the ends are 7.5e-14 apart
(the label tests use the last state of each route: A at |F''| = 1e12, the crate at R ~ 1e-8, and F^2 - eta^2 - 1 is relatively 1e-3 at the threshold). It is a failure of (ii) as written and is
reported as one; no threshold was changed after run 02. Everything else of `members_C`: events none on 376 sides; 198 fold, F->0 and other ends within 2.6e-12; 112 a3->0 ends within 7.0e-9 (median 8.1e-14);
states within (1.7e-12, 2.6e-12, 9.0e-12). Run 02's S: 320 simple zeros, no pole, no flat run.

A4, added after run 02, no criterion changed: (1) the check `f1_locus` (N(F' = 0) = a3 F''^3, Sigma(F' = 0) = -(F F'' eta)^2) and its control `f1l-coef`: run 01 and 02 had no F'=0 event, and the
identity explains it. (2) The control subset CTL_SIDES grew from 6 to 12 sides (the wrong partner of the mirror pairs for `sym-mirror`, and (3, +-100) for the controls that need |g| >= 10), the
controls are run on it (`record/ctl_01`, `record/ctl_02`). (3) Development results of controls that were replaced before being declared: `real-f1` as first defined (F' - 0.05, not symmetric in the sign of g)
fired `members_C` and also `members_A` (the mirror pairs then differ): replaced by |F'| - 0.05; `crate-sig` (route C's Sigma with the wrong coefficient) did not fire on the subset (SILENT, Sigma has no sign change
on it): replaced by `crate-f1` (route C's event |F'| - 0.05); `real-stab` (no stabilization) fires `members_A` and also `members_C` (the states leave the crate's): both are targets now. Their first verdicts are in `record/ctl_01/controls_*.log`, the declared ones in `record/ctl_02`.
(4) `main` computes the control subset only for controls that target a member check, and runs `near0` and `coord_s` for their controls without it.

**Controls, final checks, graphs (2026-11-28).** The 20 controls ran on the control subset (`record/ctl_01`: the planted and symbolic ones, `real-state`, `real-end`, `sym-mirror`, `scan-zero`, `scan-pole`, `near0-term`, `coord-u`; its `real-f1` (EXTRA), `crate-sig` (SILENT) and `real-stab` (EXTRA) verdicts are the superseded
ones of A4; `record/ctl_02`: `real-f1`, `crate-f1`, `real-stab` as declared): 20 of 20 fire on their targets only. The checks of record were rerun with the final script on the run 02 records (`record/run_checks_03.log`, 13 of 14 pass, `members_C` fails on the same 2 labels;
identical to `run_checks_02.log` apart from timings) and are the repository's `conical_degeneration_output.txt` with the controls' lines. `graphs/plot_degeneration.py` (standard library, vendored `data_graphs.py`) reads `record/sides_plus_02.jsonl` and `sides_minus_02.jsonl` and writes `graphs/eta_end.svg`
(the end of each member against F(0), both signs of g) and `graphs/S_along.svg` (S in units of its leading term along six members).
