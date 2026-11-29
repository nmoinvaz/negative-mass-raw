# I395-mac: where the ET edge of family G leaves p*_h, B = 0.155 to 0.17

Machine: the coordinator's Mac (`negative-mass-mac-i395-me`). Issue: https://github.com/nmoinvaz/negative-mass/issues/395
Code: branch `wip/i395-edge-scan` of nmoinvaz/negative-mass, `notes/wormhole_evolution/settled_mass_prompt_edge.py` (imports #382's
`settled_mass_prompt_fate.py` and #381's `settled_mass_prompt_late.py`, read only). Written before any record of record of this folder is read.
Planted records and development records (h = 0.02, and one control at B = 0.175 h = 0.01) are read; they carry no result.

## Question

#382: at B = 0.175 and 0.2 the ET edge of family G (D = 4) lies 0.51 to 0.54 % and 0.94 to 0.95 % below p*_h; below it come an RC window and LTd. At
B = 0.155 the labels at p*_h -/+ 1e-8 are RC and ET, so the edge is within 1e-8 of p*_h there. #395: at which B between 0.155 and 0.175 does the edge
leave p*_h? And do the lifetime gains at the edge (#286's measure) read #286's stall or its prompt class?

## Definitions (fixed here)

- **p*_h**: #266's stall-scan value (`I266-mac/runs/stallscan_h<h>.json`, B = 0.155 at h = 0.005 in `stallscan_extra/`), bisected to hi - lo = 5.8e-13.
  It is the flip of dn's trapped test (#381), not a fate boundary. The two other stored sources (I286-win stall scans, I287-win pstar summaries) must agree
  to 1e-11 (check PS1). The control at B = 0.175 uses #382's p*_h (I287-win), so that its references are #382's points bit for bit.
- **Labels**: #382's (`label_of`: ET, RC, LTd, LT, U), unchanged. The member is #381's: family G, D = 4, X = 30 on both sides, `dn.evolve`, h = 0.01 and 0.005.
- **Ladder** (12 points per B and h): A = p*_h + 1e-8 (`ref_p`), A = p*_h - 1e-8 (`ref_m`), and A = p*_h (1 - d) for d = 1e-6, 1e-5, 1e-4, 3e-4, 1e-3, 2e-3, 3e-3,
  5e-3, 7e-3, 1e-2. The ladder is *monotone* if, going down in A, the labels are ET and then not ET with no ET after the first non-ET (check EM1).
- **Bracket**: inner = the last ET row going down from the top before the first non-ET row; outer = that non-ET row. If `ref_p` is not ET (check EP0) or no row is
  non-ET, the status is `no bracket` and the edge is not found (reported, not repaired). If the ladder is not monotone the bracket is the topmost transition.
- **Bisection**: midpoints in A until the bracket is <= 1e-10 in A (#382's tolerance); each midpoint is a record in `points/`; `pf.bisect_boundary(edge=True)`
  (ET | not ET). The edge is the bracket's midpoint, e = edge / p*_h - 1, and w = bracket width / p*_h. The ends of the final bracket keep their tables
  (`runs/B<B>_h<h>/edge_et`, `edge_non`).
- **D(B) = |e(h = 0.01) - e(h = 0.005)|**, the h-difference. **Detached** at B and h if |e_h| > D(B) and |e_h| > 2 w_h; **detached at B** if detached at both h. The
  answer to "the B where it first exceeds its h-difference" is the **lowest detached B** of the scan, and B_det is the lowest B from which every larger scanned B is
  detached; both are printed, with #382's B = 0.175 and 0.2 in the table (their e from `I382-mac/bisect/*_dn_et.json`).
  An error bar here is the spread between two h and a bisection width, not a discretization limit; two h do not give a convergence order.
- **B refinement** (declared here, applied once): if the detached flag changes between adjacent B of the grid, one B at the midpoint of that gap is added, with p*_h
  by #266's stall-scan code at both h (`stallscan` command, hi - lo <= 1e-12). No second level.
- **Gain** (#286's measure, `threshold.point(ND, "G", h, X = 28, A)`, the first-event time T): gain_m = T(c - 1e-8) - T(c - 1e-6), gain_p = T(c + 1e-8) - T(c + 1e-6) at the
  center c. #286's classes: *stall* if both gains are >= 2.0, *prompt* if both are below, *mixed* otherwise; its stall gains are 4.4 to 5.8 and its prompt gains 0.00 to 0.25.
  Centers: `ps` (p*_h, reproduces #266's stored T), `edge` (this folder's bracket midpoint), `edge382` (#382's, at B = 0.175).
- **Second-run start** (supplementary, reported by the same reader as #382's `edgescale`): the start x+ of the second trapped run at c - 1e-6 and c - 1e-8; its gain
  is compared with -s ln 100 from #382's fit at B = 0.175 (s = -0.9430, -0.9255 per e-fold at h = 0.01, 0.005, from `edgescale`), within 3 sqrt 2 rms of that fit's residuals.
  The T of `threshold.point` is a first-event time, not a trapped-region lifetime; the edge's own delay is in the second run, not in T. Both are reported.

## Checks and bars (declared before the records; a failed check is a result, never a reason to change the check)

Gate checks fail the run (exit 1). `analyze` prints one line per check. The planted checks run through the same ladder, bracket, bisection, label and gain code as the real
member. Mutation effects are in the next section.

| id | what | bar |
|---|---|---|
| P1, P2, P3, P3b, P3c, P4, P4d | #381's and #382's planted solutions (Schwarzschild r_h = 4 and 1, Roberts) through the reader at h = 0.01, 0.005 | as in #381 and #382 |
| PE1 | planted edge: Roberts (ET) above A = 1 + 3.7e-9, Schwarzschild r_h = 4 (LT) below, p* = 1, h = 0.02; the edge is between the two references | one bracket <= 1e-10, ends ET and LT, \|e - 3.7e-9\| <= 1e-10, ladder monotone |
| PE2 | same, switch at 1 - 3.21e-3, between the ladder points 3e-3 and 5e-3 | same with e0 = -3.21e-3 |
| PE3 | same, switch at 1 - 3.21e-3 and ET again below 1 - 6.4e-3 | ladder not monotone, bracket at the topmost transition |
| DET1, DET2 | planted tables of (e, w) at four B and two h | DET1: flagged B = 0.165, 0.17, B_det = lowest = 0.165; DET2: flagged 0.16 and 0.17, lowest 0.16, B_det 0.17 |
| GN1, GN2, GN3 | planted T laws: ln(1/dA) growth (stall), constant (prompt), stall below and flat above (mixed) | gains ln 100 and ln 100, 0 and 0, ln 100 and 0 to 1e-6; classes stall, prompt, mixed |
| SG1 | planted start = -3 + s ln(dist), s = -0.95 | gain = 0.95 ln 100 to 1e-9 |
| PS1 | p*_h of #266 equals the other stored p*_h of the same B and h | 1e-11 |
| EP0 | `ref_p` reads ET | label ET |
| E1 | first event at the references: collapse at p*_h - 1e-8, expansion at p*_h + 1e-8 | event key |
| EB1 | the bracket is <= 1e-10 wide, ET on the upper end, RC, LTd, LT or U on the lower end | as stated |
| EM1 | the ladder is monotone | monotone |
| R1 | the references equal #382's crossings and throat tables bit for bit where the two have the same A; at the control (B = 0.175) the same A is itself required | bit equality; a control A that differs fails |
| EB2 | the control at B = 0.175, both h, from #382's p*_h: the edge equals #382's bracket midpoint, and e equals that midpoint's e | 1e-10 in A, 1e-10 / p*_h in e |
| GR1 | T at p*_h -/+ 1e-6, 1e-8 equals #266's stored stall-scan T | bit equality |
| GC1 | gains at the edge are #286's stall (both in 4.4 to 5.8) or prompt (both in 0.00 to 0.25) | gate at B = 0.155 and 0.175; supplementary at other B |
| SG2 | the second run's start gain against -s ln 100 (B = 0.175, from #382's fit) | supplementary |

## Development (h = 0.02 at B = 0.155 and 0.17, and the control B = 0.175 at h = 0.01; commit 3dc20da)

Three findings, each before any record of record, each changing a check by tightening it; none loosens a bar.

- SG2 predicted the start gain with the wrong sign (-4.343 against a measured +4.34): the gain from edge - 1e-6 to edge - 1e-8 is +s ln(10^(6 - 8)) with s < 0, i.e. +4.343.
  Fixed in the predicted value; the check's bar (3 sqrt 2 rms) is unchanged.
- GN2 (planted prompt law) had no failing mutation under `cls_thr` (gain 0 stays below the raised threshold). Added `cls_lo` (threshold 0.0): gain 0 then reads stall.
- `ps_off` (the reference points shifted by +1e-9 in A) fired nothing: R1 skipped a record whose A differs from #382's. R1 now requires the same A at the control (strict). `e_sign`
  fired no real-data check either (EB2 compared the edge, not e); EB2 now also compares e with e of #382's midpoint by this file's own arithmetic.

## Mutation effects (computed in development before any is declared; `dev/` trees, `analyze --noplanted` logs `analyze_<mut>_final.txt`, planted logs `analyze.txt`)

A mutation is run in the code that produces the records (the `dev_case.sh`, `dev_planted.sh` trees) and again in `analyze`. "real" = the development records above, "planted" = the planted
checks. A mutation that fires nothing in a column is stated as blind there.

| mutation | what it does | fires, real | fires, planted |
|---|---|---|---|
| `side_swap` | the p*_h -/+ 1e-8 points swap sides | E1 x4, EP0, R1 x2 | blind (inherited, #381's P checks) |
| `edge_flip` | the bisection predicate reads ET as the lower side | EB1 x2, EB2, GC1, SG2 (supp.) | blind (planted edges not regenerated under it) |
| `fate_swap` | the labels LT and ET are exchanged | EP0 x2, EB1 x2, EB2 | blind (not regenerated) |
| `ps_off` | reference A shifted by +1e-9 | R1 x2 | blind (inherited) |
| `family_B` | the normal amplitude B is shifted by 0.05 in the member and in the T reader | EP0 x2, E1 x2, EB1 x2, EB2, GR1 x2 | blind (not regenerated) |
| `ps_src` | p*_h read at B + 0.005 | PS1 x2, E1 x2, EB1 x2, GR1 | not run on planted data |
| `drop_ref_p` | the reference above p*_h is dropped | EB1 | PE1 |
| `walk_up` | the bracket walks upward | EB1 x2, EB2 | PE1, PE2, PE3 |
| `em_rev` | the monotone test reads upward | EM1 x2 | PE1, PE2 |
| `em_off` | the monotone test always passes | blind: the real ladders are monotone | PE3 |
| `e_sign` | e = p*_h / edge - 1 | EB2 | PE1, PE2 |
| `gain_sign` | both gains change sign | GC1 (B = 0.155) | GN1, GN3 |
| `gain_dlt` | the inner offset is 1e-7, not 1e-8 | GC1 x2 | GN1, GN3 |
| `cls_thr` | stall threshold 6.0 | GC1 (B = 0.155) | GN1, GN3 |
| `cls_lo` | stall threshold 0.0 | GC1 (B = 0.175) | GN2, GN3 |
| `sg_first` | the start of the first stretch is read, not the second's | SG2 (supp.) | SG1 |
| `det_noD` | detached drops the D(B) test | not applicable | DET1, DET2 |
| `det_one_h` | detached needs one h only | not applicable | DET1, DET2 |

Blind cells are not reasons to drop the mutation: `em_off` is real-blind by construction (a monotone ladder cannot fail a monotone test that always passes), and PE3 carries it.
`side_swap`, `edge_flip`, `fate_swap`, `ps_off`, `family_B` act in code #381 and #382 declared planted effects for; their planted effect is not recomputed here.

## Grids and launch order

Grid: B = 0.155, 0.16, 0.165, 0.17 at h = 0.01 and 0.005, plus the control B = 0.175 at both h from #382's p*_h; B refinement (one level, the midpoint of an adjacent pair whose
detached flag differs) after the first table. Order: pilot (h = 0.005, B = 0.17, edge only, with the per-point time read), then the rest in two lanes (`run_records.sh 1` and `2`), at most
two processes, `nice -n 10`, one background loop waiting on the markers in `logs/records_exit.txt`.

Readings with no bar: e, w, D per B and h, the flags, B_det, the gains and classes, the second-run start gains at B = 0.155 to 0.17.

Run as launched: `pilot_start.txt`, `pilot_exit.txt` (h = 0.005, B = 0.17, edge only); `run_records.sh 1` and `2` (10 groups, 42 jobs counting the pilot's, `logs/records_exit.txt`); the
refinement B = 0.1625 (the flag changed between B = 0.16 and 0.165): `settled_mass_b.py stallscan --h=<h> --B=0.1625 --out=stallscan/B0.1625_h<h>` (`logs/stallscan_B0.1625_h*.txt`,
`logs/refine_exit.txt`), then `run_refine.sh 1 0.005` and `run_refine.sh 2 0.01` (edge, gain at ps, gain at edge, second at edge). The driver reads that p*_h from `stallscan/B*/`
(commit e9149e2); PS1 has no second source at B = 0.1625 and 0.17 and makes no comparison there. `run_analyze.sh` runs `analyze` (`logs/analyze_record.txt`, `logs/analyze_exit.txt`);
`run_output.sh` writes the output file of the note (table, report, the p*_h scans of B = 0.1625, the analysis record); `graph_edge_scan.py RAWROOT OUTDIR` writes `edge_vs_B.svg`
(the arriba graph-data primitives, vendored as `data_graphs.py`).

## Results (records of record; every number is in `notes/wormhole_evolution/settled_mass_prompt_edge_output.txt`)

Exit codes: all 42 record jobs, 2 stall scans and 8 refinement jobs exit 0; `analyze` exits 0 with 112 checks and no gate failing (20 planted checks and 92 on the records, all gates pass).
One supplementary check fails: SG2 at B = 0.175, h = 0.005 (start gain 4.345 against -s ln 100 = 4.262, bar 0.071; at h = 0.01 it passes, 4.34 against 4.343). Reported, not changed.

- **Edge against p*_h.** At B = 0.155 (both h) and B = 0.16 (h = 0.01) the top of the edge's bracket is p*_h: e = -w/2, the edge is p*_h to the bracket width, the gains at the
  edge read #286's stall, 4.45 to 5.77. At B = 0.16 (h = 0.005) and from B = 0.1625 up the edge is 7.6e-4 to 9.5e-3 (relative) below p*_h and the gains read prompt (0.0000, 0.0000).
- **Detachment** (declared rule): lowest detached B = 0.1625, B_det = 0.1625. At B = 0.16 the combined flag is no only because h = 0.01 is at p*_h: h = 0.005 is detached there,
  |e| = 7.6e-4 against 2 w = 2.7e-9; D(0.16) equals that offset, so the D test is marginal by construction when one h sits at p*_h. The edge leaves p*_h between B = 0.155 and 0.16 at h = 0.005 and
  between 0.16 and 0.1625 at h = 0.01. The gap 0.16 to 0.1625 is not refined (one level only).
- **Gains**: B = 0.155 stall at both h (gains 4.4548 and 5.6286 at h = 0.01; 4.4831 and 5.6286 at h = 0.005), B = 0.175 prompt at both h (0.0000 and 0.0000), at the edge and at #382's
  edge. GC1 passes at both.
