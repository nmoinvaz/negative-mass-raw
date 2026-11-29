# I306-mac: a fourth departure quantity in the settled-mass refit's residual, stored runs only

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded). Issue: https://github.com/nmoinvaz/negative-mass/issues/306
Code: `notes/wormhole_evolution/settled_mass_fourth.py` at commit `e49644d` on branch `wip/i306-fourth-quantity`
(nmoinvaz/negative-mass). Nothing is evolved: every member is read from a stored run of #295, #305, #313, #320, #341,
#342 or #343. Output of the record goes to `record/`, the development partition and the mutation runs to `dev/` and
`mutations_dev/`, the planted checks to `controls/`.

## Stage 1: the planted column (posted on #306, comment 7249626274)

A made-up design with the real route structure of the 30 members, no member read. P4 plus one column of known size is
generated and the whole machinery (fit, in-sample, leave-one-out, minimax, leave-route-out plans, selection) must find
it. `controls/controls.1.log` holds that run.

## Stage 2: criteria declared

Everything below is fixed before the record (`analyze --part=record`) reads a member. The record refuses to run until this
README is committed and pushed. Nothing below is changed after the record is read; a change goes in a dated section at the
end.

### Model

`y = M / r_th - M_0 = a g + b g^2 + c rdot [+ one column]`, plain least squares in y, no intercept, no weights,
`M_0 = 0.223086` fixed except in `m0f`; `g = gamma_1`, `r_th` and `rdot` the throat radius and speed at the departure,
`M` the settled mass; residual `M - r_th (M_0 + X co)`. eps = 1e-3, h = 0.005, D = 4, delta = 1e-8, family G.
P4 is #295's frozen fit `(0.2296318924, 0.2834170383, 0.7657657062)`. The bar is 6e-5 on `|M - predicted|`.

### Candidate columns (six, added one at a time)

| name | column | note |
|---|---|---|
| g3 | `g^3` | next order in the pulse amplitude |
| v2 | `rdot^2` | second order in the speed |
| gv | `g rdot` | cross term |
| rm1 | `r_th - 1` | departure radius |
| m0f | `1` (a constant) | a free `M_0` |
| td | `t_dep - 13.5` | departure time |

### Members and sets

30 members read at eps = 1e-3: the fifteen of #295 (B0.025, B0.05, B0.1, B0.125; e7, e9, e10, e11, e12; W1-W3; C1-C3),
N1-N3 (#295), X1-X3 (#305), Y1-Y3 (#313), Z1-Z3 (#342, route (4.0, 1.0)), T1-T3 (#320, route (5.0, 1.0), called Z1-Z3
there). Routes: B, delta, W, C, N, X, Y, Z, T. S15 = the fifteen, S24 = the fifteen + N, X, Y, S30 = S24 + Z, T. Held-out
routes: N, X, Y, Z, T. Each set is fitted ALL (in-sample, minimax, leave-one-out by true refit) and with each of its routes
left out in turn, with e12 in the fit set ("with") and without ("noe12").

Five readings: REF, WJ, REF-V3, WJ-V3 (#323's, unchanged) and PROJ (REF-V3 with e11 and e12's first-order mode m1
projected out; #341's code and #340's m1, e11 +0.0010135, e12 -0.0468886). The verdict is the REF reading; the others
are reported as readings and can not change the verdict.

### The fourth column is fixed by the fifteen alone

Rule: on S15, REF reading, e12 neither fitted nor scored, score(column) = the largest `|M - predicted|` over the four
leave-route-out predictions (B, delta, W, C in turn). The column with the smallest score is the fourth term. The
development partition (the fifteen only; no N, X, Y, Z, T read) gave

| column | P4 | g3 | v2 | gv | rm1 | m0f | td |
|---|---|---|---|---|---|---|---|
| score | 7.93e-5 | 7.99e-5 | 9.40e-5 | 8.46e-5 | 2.31e-5 | 7.97e-5 | 4.20e-4 |

**The selected fourth column is rm1 = r_th - 1.** The record repeats the rule on the same fifteen and the check `SEL`
fails if the rule gives another column. The record's best column on the 30 members can differ; it is reported but is not
the fourth term (it was chosen after seeing held-out members).

td is large only on the delta members (t_dep 11.6 to 21.6; the others 13.3 to 13.9), so with delta left out its
coefficient is set by noise. The rule recovers a planted td in 16 of 20 seeds on the real design (8 of 20 on the made-up
design) and was never required to. td is reported with the same checks, as a post hoc column.

### Acceptance (the issue), all on the REF reading with rm1

| id | statement | known on the fifteen from the development partition |
|---|---|---|
| BAR15_INS | fifteen with e12: in-sample maximum < 1e-5 | 5.23e-5, expected FAIL |
| BAR15_LOO | fifteen with e12: leave-one-out maximum < 2e-5 | 7.52e-5, expected FAIL |
| BAR14_INS | fourteen without e12: in-sample maximum < 1e-5 | 1.58e-5, expected FAIL |
| BAR14_LOO | fourteen without e12: leave-one-out maximum < 2e-5 | 2.50e-5, expected FAIL |
| HO_N, HO_X, HO_Y, HO_Z, HO_T | the fifteen's fit with rm1 (e12 in) predicts route within 6e-5 | not read |

Other outcome checks, all reported and none re-defined: `P30_*`, `PMM30_*`, `PLO30_*`, `PX21_*` for every model and for
with / without e12: the refit over the 30 (29) describes them within 6e-5 in-sample; the minimax over them is within 6e-5;
each of the nine routes is predicted within 6e-5 by the fit of the other 27; X1-X3 are predicted within 6e-5 by the fit
of the other 21 of the 24. #343's one-column-at-a-time report is the table `S24: ins mmx X21 LORO` per column and per
reading.

Priors, written before the record:

- The issue's bar (1e-5 in-sample, 2e-5 leave-one-out on the fifteen with e12) is not met: the development partition
  already gives 5.2e-5 / 7.5e-5 with e12 and 1.6e-5 / 2.5e-5 without. The expected limit is e12's roundoff scatter
  (9.6e-5 at h = 0.005, #285). The verdict on the fifteen is a failure.
- The test that can fail is the prediction of the held-out routes. P4's misses on X were +7.7e-5, +1.78e-4, +1.60e-4
  (#343). If rm1 is a real term the fifteen's fit predicts X within 6e-5; if it only absorbs the fifteen's structure it
  does not. I expect HO_X to fail.
- Without e12 the fit of the 23 of the 24 can still miss X. A pass of PX21 for rm1 without e12 would be evidence for
  rm1; a pass with e12 in the fit is not expected (P4 can not take X and e12 together, minimax 7.0e-5).

### Controls

Each control can fail; each mutation below is runnable (`--mutate=NAME`) and its effect is declared in the `MUTATIONS`
dict of the driver. The development partition computed the effects below (`mutations_dev/`); the verify pass reran all 20
with the declared sets and got MATCH and exit 0 (`mutations_dev/verify/`). Planted checks first, in the order of the
log: `PLAN_*` (fit and predicted sets disjoint and covering, e12 in exactly the "with" fits, sizes as declared),
`PL_EXACT` (a planted P4 + column is recovered: coefficients to 1e-9, every residual at most 1e-12), `PL_OFF` (30 planted
members with offsets on X and e12: every fit equals an independent implementation in coefficients and in the in-sample,
leave-one-out and predicted residuals to 1e-9, and the fit that leaves out X and e12 returns the planted offsets), `PL_SEL` and `PL_SEL_REAL` (the rule recovers a planted column of in-sample size 1e-4 in at least 90% of 20
seeds at noise 1e-5, for g3, v2, gv, rm1, m0f; noise-free all six), `MMX` (the minimax by linear program against an
exhaustive search), `FRZ` (the fifteen's refit returns #295's frozen coefficients), `CTRL323` (#323's printed numbers),
`CFG`, `SEL`.

| mutation | what it breaks | controls and planted checks it newly fires (dev) |
|---|---|---|
| m0_shift | M_0 + 9e-6 | CTRL323, FRZ, PL_EXACT, PL_OFF, PL_SEL, PL_SEL_REAL |
| td_off | the td column's origin 13.5 -> 14.5 | MMX, PL_EXACT, PL_OFF |
| col_gv | gv column spelled g^2 rdot | PL_EXACT, PL_OFF, PL_SEL_REAL |
| coef_drop | the fourth coefficient dropped from the prediction | PL_EXACT, PL_OFF, PL_SEL, PL_SEL_REAL |
| no_rscale | the prediction without the r_th factor | CTRL323, PL_EXACT, PL_OFF, PL_SEL, PL_SEL_REAL, SEL |
| keep_e12 | e12 kept in the "noe12" fits | PLAN_PLANTED_HO, PLAN_PLANTED_S15, PLAN_PLANTED_S24, PLAN_PLANTED_S30, PLAN_S15, PL_OFF |
| route_leak | the first member of the route left out kept in the fit | PLAN_PLANTED_HO, PLAN_PLANTED_S15, PLAN_PLANTED_S24, PLAN_PLANTED_S30, PLAN_S15, PL_OFF |
| sign_res | residual sign flipped | PL_OFF |
| max_skip | the last entry skipped in every maximum | PL_OFF |
| loo_no_refit | leave-one-out is the in-sample residual | CTRL323, PL_OFF |
| wj_as_ref | WJ readings copied from REF | CTRL323 |
| v3_off | V3 readings copied from REF / WJ | CTRL323 |
| proj_off | PROJ without the m1 projection | nothing in dev (record-only: CTRL341P) |
| drop_e12_ctrl | e12 dropped from the fifteen's control fit | CTRL323, FRZ |
| sel_worst | the selection picks the largest score | PL_SEL, PL_SEL_REAL, SEL |
| sel_leak | the selection leaks the predicted member into the fit | PLAN_SEL, PLAN_SEL_PLANTED |
| bar_loose | bar 6e-4 | CFG |
| mmx_l2 | the least-squares maximum in place of the minimax | MMX |
| lev_off | leverage with two columns | nothing in dev (record-only: CTRL342, LEV342) |
| z_as_t | Z and T read from each other's folder | nothing in dev (record-only: CTRL320, CTRL342, LEV342) |

Record-only controls (they need members outside the fifteen: `CTRL343`, `CTRL342`, `CTRL320`, `CTRL323R`, `CTRL341`,
`CTRL341P`, `LEV342`) re-derive the numbers quoted by #343, #342, #320, #323 and #341 from the stored runs through this
code, at half a unit of the last printed digit. Record-only mutation effects, declared here by reasoning and checked in
the record (`MUT_REC`):

| mutation | record-only controls expected to fire |
|---|---|
| proj_off | CTRL341P |
| lev_off | CTRL342, LEV342 |
| z_as_t | CTRL320, CTRL342, LEV342 |
| sign_res | CTRL320, CTRL323R, CTRL341, CTRL341P, CTRL342, CTRL343 |

A control that fires on the record's real data without a mutation stops the work until the cause is known.

### Post hoc, declared before the record, gating nothing

- `PL_SEL_TERM`: the planted column at a largest term of 2e-4 in M (g3 recovered 7 of 20: the first amplitude
  definition, replaced by what P4 leaves in-sample).
- `PL_SEL_TD`, `PL_SEL_TD_REAL`: td recovered by the rule on the made-up and the real design.
- The column best on the 30 members if not rm1; the table `S30: ins mmx loo LORO` and `d4` (the fourth coefficient's
  significance) per column and reading.
- Spearman rank correlation of the static fit's rms at departure (#305: it follows `|rdot|` on X) with `|rdot|`, g1,
  `|g^3|`, rdot^2, `|g rdot|`, `|r_th - 1|`, t_dep and the P4 and rm1 residuals, over the 30 and over X, Y, Z, T.
- #314's WJ weighting as a second reading, #341's PROJ as a third, as in the readings above.

## Files

| path | what |
|---|---|
| `controls/` | `controls.1.log` (an earlier state of the driver), `controls.2.log` (commit `e49644d`): planted and plan checks that read no member |
| `dev/` | the development partition (the fifteen only): `dev.1.log` to `dev.3.log` from earlier states of the driver while it was written, `dev.4.log` from `e49644d` (its checks equal `dev.3.log`'s), `dev.base.log` (= `dev.4.log`) the baseline of the mutation runs |
| `mutations_dev/` | `sweep1/`: first 20 mutation runs (earlier driver, effects not yet declared); `sweep2/`: the 20 effects read to fill `MUTATIONS`; `verify/`: all 20 rerun on `e49644d` with the declared sets, 20 of 20 MATCH, every exit 0 |
| `dryrun/` | `dry.1.log`, `dry.json`: the record's code path on the fifteen duplicated (the numbers mean nothing); `mutations/`: the same path under `proj_off`, `sign_res`, `lev_off`, `z_as_t` (run without `--baseline`, so the known post hoc failure `PL_SEL_TERM` shows as new there) |
| `lane.sh` | the lane script of the mutation runs (two lanes at nice 10; its paths are those of this session's scratchpad) |
| `record/` | filled after the record is read |

Rerun, from `notes/wormhole_evolution` of the code checkout, with `~/Source/negative-mass/.venv/bin/python`:
`python settled_mass_fourth.py controls`, `python settled_mass_fourth.py analyze --part=dev`,
`python settled_mass_fourth.py analyze --part=record --json=results.json` (needs `I342-mac/runs` and `I320-win/runs` of
this repository's sibling `negative-mass-raw` beside it).

## 2026-11-28: the record, read

The declared criteria, columns, readings and priors above are unchanged. Nothing below alters what was declared; it
reports what ran.

Record: `record/record.1.log` and `record/results.json`, from the code at commit `e49644d` (`wip/i306-fourth-quantity`),
`python settled_mass_fourth.py analyze --part=record --json=results.json`, exit 1 by design (63 of 96 checks fail, all
outcome checks; every control and planted check of the record passes). 170 s on the loaded Mac.

- The selection rule on the fifteen picked `rm1` (score 2.31e-5; P4 7.93e-5), the column declared.
- The issue's bar is not met: in-sample 5.23e-5 (e12) and leave-one-out 7.52e-5 (e12) on the fifteen against 1e-5 and
  2e-5; 1.58e-5 (e7) and 2.50e-5 (e7) on the fourteen without e12.
- Held-out with the fifteen's fit and `rm1`: N passes (+3.2e-7, -1.0e-6, +1.7e-6, as P4 does), X, Y and T fail, Z passes.
  On the 30 members the `rm1` coefficient is -5.4e-5, a term of about 1e-6 in M. `rm1` fits the fifteen's own structure
  and predicts no better than P4.
- Post hoc (gating nothing): `td` has the smallest in-sample maximum on the 30 (9.8e-5 REF) but the rule cannot select
  it (8 of 20 seeds on the made-up design, 16 of 20 on the real one) and its delta-route leave-route-out is 3.5e-4.

### The `z_as_t` mutation was blind as declared, fixed afterwards

The record-only mutation `z_as_t` (swap the stored Z and T runs) did nothing in `record/mutations/z_as_t.1.log`: the
swap took the member names from the swapped specs, so every member kept its own data under its own name and only the
group label changed. The run exited 1 (DIFFERENT) because the declared CTRL320, CTRL342 and LEV342 did not fire. That
is a defect of the mutation, not of any check or of the record. Commit `d98486a` swaps the stored runs and keeps the
names. `record/mutations/z_as_t.2.log` (code `d98486a`, command as the lane script's with `--mutate=z_as_t` and the same
baseline `record/record.1.log`) fires CTRL320, CTRL342 and LEV342 as declared: MATCH, exit 0. HO_Z newly fires too (the
Z label now carries T's data); outcome checks do not gate MATCH. The record itself ran at `e49644d`, and `d98486a`
changes only the `z_as_t` branch of `load_members`.

Both logs are kept; `z_as_t.1.log` is the run as declared.

### Files of `record/`

| path | what |
|---|---|
| `record.1.log` | the record's output (also copied to `notes/wormhole_evolution/settled_mass_fourth_output.txt`) |
| `results.json` | every fit of the record: coefficients, residuals, in-sample, leave-one-out, predicted, by reading, column, set |
| `mutations/` | the four record-only mutations: `proj_off.1.log`, `lev_off.1.log`, `sign_res.1.log` (MATCH), `z_as_t.1.log` (DIFFERENT, as declared), `z_as_t.2.log` (MATCH, fixed mutation) |
| `graph_residuals.py`, `data_graphs.py` | the residual graph's script and the vendored drawing primitives |
| `residuals.svg`, `graph_residuals.out.txt` | the graph (code `e49644d`, results.json) and the table it prints |

Rerun the graph: `python3 graph_residuals.py results.json residuals.svg e49644d`.
