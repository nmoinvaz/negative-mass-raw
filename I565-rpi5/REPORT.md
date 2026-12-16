# I565-rpi5 report: c03 from alpha_0 = 1.1344 toward the branch point, P4 scored, box-count mutations

Machine rpi5-ubuntu. Issue: https://github.com/nmoinvaz/negative-mass/issues/565. Code: branch `wip/i565-c03-threshold`, `phase2/nonradial/thresh565*.py`.
Every number below is read from a file in `runs/` (the tables come from `chain559_summary.py` and `thresh565.py kab`, the graph from `graph/thresh565_graph.py`). Declarations and amendments A1-A4: README.md.

## Answer

c03 stays growing by both codes at all four new stars, 1.1328 to 1.1281, where Im s is 0.9859 of 1 - omega and Re s rises from 2.6e-8 to 3.8e-8: P4 is supported (numerical evidence, not proved) to 0.9859 and has no bracket.
The chain stops at the declared window guard (0.994 (1 - omega)) before 1.1266, so nothing is scored above 1 - omega; by extrapolation a^2 = 0 near alpha_0 = 1.1246 (reported, no bar).
Not met: the box-count mutation `box_coarse` does not fire at the anchor (declared to fire), `box_w_fixed` does not fire there either (declared not to); three #557 energy mutations stay silent as in #559.

## Acceptance

| item | result |
|---|---|
| P4 as registered: Re s > 0 at every star with Im s < 1 - omega | SUPPORTED (numerical evidence, not proved): 7 stars (3 from #559, 4 new), D and S both growing at all, no falsifier, last star 1.1281, Im s / (1 - omega) = 0.9859 (`runs/P4.json`, `runs/STARS_c03.md`) |
| a sign change is a bracket with box counts on both sides | none: no two classified stars of opposite class; box counts (R, L) = (+1, 0) at 1e-10 and 1e-12 at every new star, max step 0.785 rad |
| each box-count mutation fires | NOT MET. fired: `box_shift`, `box_conj`, `box_w_tight` (added in the README before the run), `box_n4` (added in A3). `box_coarse` exit 0, declared 1. `box_w_fixed` exit 0, declared 0 (W = 1.04e-7 against the floor 1.0e-7) |
| above 1 - omega the scalar channel opens: report Im s / (1 - omega) at every star | table below; the chain does not get above 0.9859, so no crossing to report |
| delay sign (#554) at each accepted star | growing at 1.1328, 1.1313, 1.1297, 1.1281 (eta = -Re s at all four, `runs/G_c03.md`: outcome O2, no sign change); CX (D and S agree) 7 of 7 |
| #557 energy at the last three stars below 1 - omega | E < 0, pred / S = 1.0000 at 1.1281, 1.1297, 1.1313 (E0 ok, E1 pass); 5 of 8 E mutations fire |
| planted checks first | selftest, guard, qcheck_1344, synth, p3_c03, p10 pass; mutations fire as declared except as listed under failures |

## Stars (runs/STARS_c03.md, runs/kab_c03.json, graph/c03_chain.svg)

| alpha_0 | Re s | Im s | Im s / (1 - omega) | a = Re k | a^2 |
|---|---|---|---|---|---|
| 1.1344 (#559) | +2.6086e-08 | 0.553303 | 0.9608 | 0.21122 | 0.04461 |
| 1.1328 | +2.8753e-08 | 0.556664 | 0.9670 | 0.19408 | 0.03767 |
| 1.1313 | +3.1459e-08 | 0.559879 | 0.9729 | 0.17603 | 0.03099 |
| 1.1297 | +3.4585e-08 | 0.563376 | 0.9793 | 0.15388 | 0.02368 |
| 1.1281 | +3.7982e-08 | 0.566946 | 0.9859 | 0.12719 | 0.01618 |

The attempt at 1.1266 is not a star: its stage-0 ring top 0.5734 exceeds the ring guard 0.5714, the status is `window`, and its z (Re s +1.9e-3) is not a root.
a^2 prediction of the README (within 20 % of the line through #559's anchor, slope 3.7984): 1.1328 -2.2 %, 1.1313 -5.5 %, 1.1297 -11.3 % (inside), 1.1281 -21.5 % (outside, the one I expected to miss, a^2 curving down). Slope over the last three stars 4.63, a^2 = 0 at 1.12460 (the earlier line gave 1.12265).

## Chain checks (runs/c03_down.report.txt)

17 of 20 pass. Declared failures at the stop: F4 (reaches 1.1: reached 1.1281, lost at 1.1266 on the window), F11 (ring top 0.5734 > 0.5714 at 1.1266). Declared as a candidate to fail: C3 stage-1 phase fit rms 0.2346 deg at 1.1281 against the bar 0.20 (#559: 0.2099 deg), 1 of 4 attempts. The chain exit was 1, as declared.
Controls of the chain: `p10` 16 of 16 (exit 0, imported dev run, A2), `p10_stop` 13 of 16 (exit 1 as declared), `p10_old_guard` (exit 1), `p10_hmin_default` (exit 1), `start_offset_c03` (exit 1): all as declared.

## Failures and disagreements

1. `box_coarse` (R4) does not fire at the anchor: `max_dphi` 3.0 only removes the refinement, and the base grid (8 nodes per side) already has steps pi/4 in a box of half-width 1.04e-7 (A3). `gate_mut` exits 1 for this. The added `box_n4` (4 nodes per side) fires with max step 1.107 > pi/3, as planted (1.107). It does not replace the failure.
2. `box_w_fixed` does not fire at the anchor (exit 0, declared 0); it fires on the synthetic zeros (S2), and `box_w_tight` fires on the anchor.
3. #557 mutations `drop_H0F`, `Ecut3`, `noBW` exit 0 (declared must-fire; the same three as in #559). `noBW` is caught by E1 in `runs/ENERGY.md` (pred / S 0.2500) but the E job's exit code does not include E1.
4. P10 first design (Re p = 3e-8) put the plant on the real zero and lost the first step (`dev/failed_p10_re3e8/`); the final plant has Re p = 0.05. Dev compute was 1.5 h against the declared 1.0 h (A1); `p10` and `p10_stop` are the dev runs (A2).
5. The task text attributes the l = 2 crossing above 1 - omega to #512. #512 ended at 1.0575 (its handover). The crossing is #520's: Im s / (1 - omega) = 1.0079 at 1.0128, and Re s changes sign between 1.0128 and 1.0125 (`I520-rpi5/README.md`, the refinement table and item 2 after it).
6. `runs/CHECKS.md` lists 16 inherited #559 S-side names as "not run": they are covered by `sgate_inherited` (16 of 16 as declared, flip control fires).
7. The chain-stop numbers depend on the window guard I declared: the branch point itself needs a continuation that does not pass through D's cut on the principal sheet (task below).
8. Graph `graph/c03_chain.svg`: no renderer on this host; checked as XML and by the printed table, not by eye.

## Compute

Counted (`queue.log`, `scripts/compute_used.py`): 4.75 h over 95 jobs, plus 1.5 h dev bound (A1) = 6.25 h of the 8 h cap. Two processes at most, nice 10, load below 4 at every start.

## What D and S share

Background snapshots, `SnapBG`, `tail_coef`, the coefficient matrix and the `r_edge` rule. They share no solver, root finder or match condition. E takes the S pole as input and the same snapshot.
