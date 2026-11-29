# I394-mac: family G's prompt-branch ET edge on X = 60 at B = 0.175 and 0.2 (h = 0.01)

Machine: the coordinator's Mac (`negative-mass-mac-i394-me`, Apple M5, 32 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/394
Code: branch `wip/i394-edge-x60` of nmoinvaz/negative-mass (base 6bb1a3f), `notes/wormhole_evolution/settled_mass_prompt_x60.py`, commit 5881c09.
It imports #382's `settled_mass_prompt_fate.py` and #381's `settled_mass_prompt_late.py` and `dn.py`, read only. Written before any X = 60 record of the
issue's points. Planted records and development records (h = 0.02, a stand-in stored table of the real member) are read; they carry no result.

## Question

#382: on X = 30 the ET edge of family G (D = 4) lies 0.51 % (B = 0.175) and 0.94 % (B = 0.2) below p*_h, with an RC window below it and then LTd. Its limit 4:
a trapped stretch that starts beyond the grid reads ET, so LTd, RC and the edge are statements about X = 30. #394: re-read the points nearest the edge on
X = 60, bisect the edge again, test #382's log law out of sample, and report how the crossings end. Status word for every result: *numerical evidence*.

## Definitions (fixed here)

- **Member and grids**: family G of #287 (D = 4, a = 1), amplitude B, `dn.evolve` on [0, X]^2 with h = 0.01 (N = 3000 on X = 30, N = 6000 on X = 60), rcut 0.05,
  fcut 1e300, no stop. A node depends on lower-index nodes only, so the square [0, 30]^2 of an X = 60 run equals the X = 30 run when the rays Sp, Sm agree there.
- **Reader and labels**: #381's reader and #382's labels (`label_of`: LT, ET, RC, U, and LTd = U whose end is `dead` and one stretch reaches the last crossing).
  End causes: `reaches`, `top`, `dead`, `none`. CLS: xmin 2.0, bar 1e-3, gap 0.5, minlen 0.1, after 0.5, reach 0.5.
- **Restricted table** (K4a, K6): the X = 60 crossings with column i <= N30 - 1 = 2999 and x- <= x0m + 2999 h, and the throat rows with s <= N30. Its stretches
  are `st_r`. On X = 30 the reader sees only that range.
- **Edge**: the bracket (A_ET above, A_not-ET below) of the predicate "label != ET", `F.bisect_boundary(oracle, a_in, a_out, tol, edge=True)`. The edge is the bracket's
  midpoint. In the bracket JSON `lo` is the ET end (higher A), `hi` the not-ET end. An error bar here is a bisection width, never a convergence order.
- **Stored X = 30 inputs** (#382, read only, `../I382-mac`): `points/B<B>_h0.01.jsonl` (77 rows each), `bisect/B<B>_h0.01_dn_et.json`,
  `runs/B<B>_h0.01/bisend_dn_et_in|out` (crossings, throat, run.json).

| | B = 0.175 | B = 0.2 |
|---|---|---|
| p*_h | 0.05039488405309386 | 0.06827489937749591 |
| X = 30 bracket, ET end (`lo`) | 0.05013786819286438 (bise_dn_023) | 0.06763193316262996 (bise_dn_023) |
| X = 30 bracket, RC end (`hi`) | 0.05013786813279019 (bise_dn_022) | 0.06763193308124113 (bise_dn_022) |
| width | 6.007e-11 | 8.139e-11 |
| ae (midpoint) | 0.05013786816282728 | 0.06763193312193555 |

The stored brackets are already below the issue's 1e-10, so the declared step 3 needs no new bisection run if the nearest points keep their labels.

## The plan, step by step (commands: `python3 settled_mass_prompt_x60.py <cmd> --raw=<this folder> --B= --h=0.01`)

1. **Control** (`control`, at the four stored bracket ends, `--stored=` their `bisend_dn_et_in|out`): the X = 60 run and the X = 30 run at the same A and h. K1 to K5, K4b.
   The first one is the pilot (below). Whether bit for bit or to rounding is stated from K1 and K2 (K2 prints max |dG|).
2. **Re-reads** (`reads --tier=1`): the 3 nearest ET rows at or above the ET end, the 3 nearest RC rows at or below the RC end and the highest-A LTd row below it,
   per B, read on X = 60; labels X = 60 against X = 30, stretches restricted (K6). `reads --tier=2` (supplementary) re-reads every other stored row.
3. **Bisection** (`bisect --tol=1e-10 --fine=1e-16`): the declared bracket is the first not-ET tier-1 read going down from the top and the ET read just above it
   (if the top read is not ET, the stored ET rows above are read in order until one is). Bisected to 1e-10, then (beyond the issue) to 1e-16 on X = 60 and, post hoc,
   on X = 30 from #382's bracket (`fine30`). The shift of the edge is the difference of the bracket midpoints; it is *resolved* when it exceeds 0.5 x (w30 + w60).
4. **Log law** (`frozen` before any X = 60 record, `ladder`, `analyze`): see below.
5. **Ends** (`report`): end cause of every X = 60 record by label; every ET record's stretches ending after x+ = 30.
6. **Graph** (`graph_x60.py`, arriba graph-data skill, vendored `data_graphs.py`): labels against A / p*_h on X = 30 and X = 60 with both edges.

h = 0.005 on X = 60 needs about 28 GB per point and is not run here; it is recommended for a larger machine.

## The log law, frozen before any X = 60 record (`law_frozen.json`, sha256 5fb21ac6...)

#382's fit at h = 0.01, second-stretch start = c + s ln(dist), dist = ae - A, from its stored rows (`F.es_rows`, `F.es_fit`):

| | B = 0.175 | B = 0.2 |
|---|---|---|
| s | -0.9430047884091743 | -1.0324328564010363 |
| c | -3.3729197746445245 | -3.355644143849434 |
| rms | 0.02378744615599691 | 0.017551172208824767 |
| bar = 3 x rms | 0.07136233846799073 | 0.0526535166264743 |
| rows used | 5 | 10 |
| dist at start 27 | 1.03e-14 | 1.70e-13 |
| dist at start 30 | 4.27e-16 | 9.31e-15 |

Start 60 sits at a dist below double precision. Because the X = 30 bracket is 6e-11 to 8e-11 wide, ae is not known to the 1e-14 that dist at start 27 needs.
The tests therefore use two origins (both declared here):

- **K10 (gate)**: (c, s) frozen, the origin the midpoint e of the X = 60 *fine* bracket (width w, measured before the ladder, never refit). Records: new X = 60 RC
  records (fine-stage bisection points and ladder points, A not in #382's stored set) with the second stretch starting beyond x+ = 27 and dist >= |s| w / bar (then
  the origin's half width moves the prediction by at most bar / 2). Bar 3 x rms. Fewer than 3 such records: `[not tested]`, never a pass.
- **K10lit** (supplementary): the issue's literal reading, origin = #382's ae.
- **K10o** (supplementary): (c, s) frozen, the origin refit to the K10 records (one free parameter); bar as K10.
- **K10b** (supplementary): every new RC record with dist >= the same limit, any start (removes the selection on the start); same bar.
- **Ladder** (`ladder`, after the fine bisection): A = e - d, d = 10^(-15.5 + k/8), k = 0 .. 28 (3.2e-16 to 1.0e-12), per B, to create RC records at the dists the law must be
  tested at. Their records are in `points/`; no tables are kept for them.

## Checks and bars (declared before the X = 60 records; a failed check is a result, never a reason to change the check)

Gate checks make `analyze` exit 1. Supplementary checks print `(supplementary)` and do not. Planted checks run through the same code as the real member.

| id | what | bar | gate |
|---|---|---|---|
| PX1 x3, PX1b x3 | planted Roberts (ET), Schwarzschild r_h = 4 (LT), r_h = 1 (LTd) on X = 60 at h = 0.01 (N = 6000): label on X = 60 and on X = 30; the control equalities K1, K2, K3, K4a, K5 hold on exact data | labels as named, N = 6000, all equalities true | yes |
| PX2a, PX2b | synthetic labels (no evolution), X = 30 edge 0.4000012345, X = 60 edge 3e-7 above it and equal to it: the pipeline finds a bracket holding the edge to 1e-12, shift 3e-7 and 0 resolved yes / no | as stated | yes |
| PX2c | the monotonicity check passes ET, ET, RC, RC, LTd and flags an ET planted below the first RC | as stated | yes |
| PX3, PX3b, PX3c | planted family `dn` (data switch at 0.6543210987) through the real pipeline (tier-1 reads, bracket, bisection) on X = 60 at h = 0.01: bracket holds the switch to 1e-9; the shift to the X = 30 edge is zero within the widths; tier-1 restricted stretches equal the stored | as stated | yes |
| PX4 | planted law start = -3.4 - 0.95 ln(dist), 21 points 1e-10 to 1e-5: the fit returns it; the frozen prediction at distances 1e-12 to 1e-15 | s to 1e-9, c to 1e-7, 4 residuals below 1e-6 | yes |
| PX4b | planted ladder records through K10's code (edge 3e-11 below ae): K10 passes, K10lit fails | as stated | yes |
| PX5 | the classifier on 7 synthetic X = 60 tables (RC beyond 30, ET cut at 30, ET, LT, LTd, top end) | labels as built | yes |
| K1 | the rays Sp, Sm of the X = 60 run equal the X = 30 run's on the common nodes | bit for bit | yes |
| K2 | G on [0, 30]^2 of the X = 60 run equals the X = 30 run's (max abs difference printed) | bit for bit | yes |
| K3 | the dead mask on [0, 30]^2 is equal | equal | yes |
| K3b | the first events (from the first trapped cell) are equal | equal | supp. |
| K4a | the X = 60 crossings restricted to i <= 2999, x- <= x0m + 2999 h equal the X = 30 rerun's table | bit for bit | yes |
| K4b | the X = 30 rerun's crossing and throat tables equal #382's stored `bisend_dn_et_*` tables | bit for bit | yes |
| K5 | the throat rows with s <= N30 are equal | bit for bit | yes |
| K6 | for every re-read the stretches of the restricted X = 60 crossings equal the stored X = 30 stretches | exact | yes |
| K7 | every X = 60 record carries X = 60 and N = 6000 | all | yes |
| K8 | the declared X = 60 bracket is <= 1e-10 wide, ET on the high end, not ET on the low end | as stated | yes |
| K8f | the same for the fine bracket (1e-16) | as stated | supp. |
| K9 | along A the X = 60 labels are ET down to one A and not ET below (no ET below the first not-ET) | monotone | supp. |
| K11 | no X = 60 record is an error | none | yes |
| K12 | X = 60 records exist (the re-reads were run on X = 60) | at least one | yes |
| K13 | tier 1 holds at least 3 ET, 3 RC and 1 LTd re-reads per B | counts | yes |
| LAW0 | the frozen (c, s, rms) equal the fit recomputed from #382's rows | 1e-12 | yes |
| K10 | the frozen law, origin the X = 60 fine edge, predicts the second-stretch start at the new X = 60 RC records beyond x+ = 27 | 3 x rms (table above) | yes |
| K10lit, K10o, K10b | as defined above | same bar | supp. |
| SH0 | the declared X = 60 bracket overlaps or lies above the X = 30 bracket (the edge does not move down) | shift >= -0.5 (w30 + w60) | supp. |
| SH | the fine edges' shift X = 30 to X = 60 is positive and within a factor 4 of exp((30 - c)/s) - exp((60 - c)/s) | shift > 0 and \|ln ratio\| <= ln 4 | supp. |

Checks run per B: the control checks per stored bracket end (four ends), K7, K11, K6, K12, K13, K9, K8, K8f, LAW0, K10 and its supplementary three, SH0, SH.
Planted and logic checks run once. Supplementary readings with no bar: tier-2 labels, the end causes, the late stretches of ET records, the h-independent tables.

## Mutations, effect measured in development before any is declared

Development: h = 0.02, B = 0.2, a stand-in stored X = 30 table of the real member (`dev/real_h0.02`: a scan and an edge bisection to 9.5e-11 in #382's layout), the control
at its RC end (A = 0.06768428220748901, 4.0 s, peak 2.19 GB) and ET end (A = 0.06768428230285643, 4.7 s, peak 2.19 GB), PX1 at h = 0.02, PX3 at h = 0.02. Logs `logs/dev_*`. The effects at h = 0.01 are not
recomputed. `--mutate=NAME` acts in the command that produces the records and again in `analyze`.

| mutation | what it does | fires (measured) | blind |
|---|---|---|---|
| `x_as_30` | the "X = 60" run is built with X = 30 | K7 (N = 1500), PX1 x3 (N) | K1 to K5 hold by construction |
| `A_shift` | the X = 60 run uses A (1 + 1e-4) | K1, K2, K3, K4a, K5 (labels X = 30 RC, X = 60 ET) | K4b; planted data (no A) |
| `ray_noise` | Sp[:, 7] of the X = 60 data x (1 + 1e-12) | K1, K2, K3, K4a, K5 | K4b |
| `filter_off` | no restriction of the X = 60 table | K4a (RC and ET end) | |
| `filter_i_only` | restriction by column only, not by x- | K4a at the ET end | the RC end (no crossing beyond x- = 30 in the early columns) |
| `throat_full` | all X = 60 throat rows compared | K5 | |
| `family_B` | the normal amplitude shifted (both sizes) | K4b (stored tables are family G's) | K1 to K5 |
| `store_xless` | #382's X-less rows preloaded as the X = 60 store | K12 | |
| `fate_swap` | LT and ET exchanged in the classifier | PX5, PX1 (Roberts, Schwarzschild r_h = 4) | PX1 (r_h = 1, LTd) |
| `edge_flip` | the bisection predicate reads ET as the lower side | PX2a, PX2b, PX3 | |
| `bracket_swap` | the bisection starts from swapped ends | PX2a, PX2b, PX3 | |
| `shift_sign` | the shift changes sign | PX2a | PX3 (the planted shift is 0) |
| `law_s` | s x 1.2 in the prediction | PX4, PX4b | real K10 (the development K10 fails unmutated) |
| `es_lin` | the fit in dist, not ln dist | PX4 | PX4b (the fit is not in K10's code) |

Blind cells are not reasons to drop a mutation: each is caught in the column named under "fires".

## Development findings (all before any X = 60 record of the issue's points; none changes a bar)

- **K10's origin.** A first design used #382's ae as the origin of dist. In development (h = 0.02) the X = 60 fine edge (0.06768428220796928) sits 4.7e-11 below the stand-in's ae, so the new
  RC points at dist <= 2.4e-13 from the true edge are 4.7e-11 from ae and K10lit reads the bracket's width, not the law (max residual 13.7). The gate now uses the measured fine edge;
  the literal reading stays as K10lit. With that origin the 20 development RC records with dist >= 6.9e-16 (15 of them with start > 27) miss the stand-in's frozen law
  (max residual 2.54 against a bar of 0.128 = 3 x the stand-in's rms 0.0426; K10o with the origin refit: 1.55). A development reading, not a result: the dev K10 fails unmutated,
  so its mutation effect cannot be shown on real dev data; PX4b carries K10's code on planted data. These readings changed no declared bar.
- **Resolution.** X = 60 fine bisection reaches 8.3e-17 (6 ulps of A at 0.07) in 20 runs at h = 0.02 (declared bracket 9.5e-11, 0 runs). Labels alternate ET / RC at that scale; K9 is supplementary for that reason.
- **Memory** at h = 0.01: the planted control (X = 30 and X = 60 in one process) peaks at 5.8 GB (max RSS 6.08 GB, 25.6 s for the three members). An X = 60 point alone is below that.
  The pilot (the first real control) measures the real member.
- **PX3 at h = 0.01** (planted family `dn`, real evolve: 21 runs at X = 30, 26 at X = 60): passes, bracket 7.45e-10 around the switch, 20 bisection runs, 196 s, max RSS 5.76 GB
  (`logs/px3_h0.01.log`, `.time`; `logs/analyze_px3_h0.01.log`).

## Run plan

`law_frozen.json` written. Pilot: `control` at B = 0.2, the RC end (A = 0.06763193308124113, within 1e-9 of the X = 30 edge), detached, `gtimeout 1800`, `/usr/bin/time -l`, no memory
condition (Nathan, 2026-11-08). Then the other three ends, `reads --tier=1`, `bisect` (declared and fine), `ladder`, `fine30`, `reads --tier=2`, `analyze`, `report`, the graph.
One X = 60 process at a time unless the pilot's measured peak leaves 8 GB free with two. `nice -n 10`, `NUMBA_NUM_THREADS=1`, `~/Source/negative-mass/.venv/bin/python`. One background loop
waits on the exit markers in `logs/`. Every log is kept; a rerun gets a new name.

## Results

Written after the records. The note with every number, the error bars and the proposed text is
`notes/wormhole_evolution/settled_mass_prompt_x60.md` on branch `wip/i394-edge-x60` of nmoinvaz/negative-mass.

**What ran.** `run_records.sh` (detached, one X = 60 process at a time, nice 10, `NUMBA_NUM_THREADS=1`), exit codes in
`logs/records_exit.txt`: px3 (h = 0.01), the four controls, tier-1 re-reads, bisection (declared 1e-10 and fine 1e-16), ladder,
fine30 and tier-2 re-reads at both B, all exit 0. `analyze` exits 1 (K10), `report` and `graph_x60.py` exit 0.
**Aborted launch.** The first b0.2 RC control passed `--stored=.../bisend_dn_et_rc`, a directory that does not exist (the stored end is
`out`). It was stopped (my own PID, exit 143), its logs are `logs/ctl_b0.2_rc_aborted_wrong_stored.*`, and the driver got an
in|out guard. The rerun (`logs/ctl_b0.2_rc.log`) used `out`.
**Records.** 125 (B = 0.175) and 126 (B = 0.2) X = 60 records, 20 fine X = 30 points per B; 1086 s and 931 s of evolve + read in
total; peak resident 7.79 GB and 6.87 GB.

**Checks.** 70 in `analyze` (`logs/analyze_record.txt`): 60 pass and 10 fail. Gated failures: K10 at both B. Supplementary
failures: K9 (both B), K10lit (B = 0.175), K10b and K10o (both B), SH (B = 0.175). No bar, check or code line was changed after any
X = 60 record (driver 5881c09). K12 prints only on failure, so it is not among the 70; K7 covers it.

| check | B = 0.175 | B = 0.2 |
|---|---|---|
| K1 to K5, K4b, K3b (four stored ends, bit for bit) | pass | pass |
| K6 (77 re-reads equal X = 30 on x+, x- <= 30) | pass | pass |
| K13 (3 ET, 3 RC, 1 LTd) | pass | pass |
| K7, K11, K8, LAW0, SH0 | pass | pass |
| K10 (gate, frozen law, bar 0.0714 / 0.0527) | FAIL, max residual 4.57 (3 records) | FAIL, 2.04 (18 records) |
| K9 (supplementary, monotone labels) | FAIL, ET in the RC window at 5 ladder points | FAIL, 8 points |
| SH (supplementary, shift within factor 4 of the law) | FAIL, shift 0, law 4.27e-16 | pass, +4.968e-15, law 9.309e-15 |
| K8f (supplementary, fine bracket width) | pass, 5.55e-17 | pass, 8.33e-17 |
| PX1, PX1b, PX2a to c, PX3, PX3b, PX3c, PX4, PX4b, PX5 | pass | |

**Results.** Control: X = 60 on [0, 30]^2 equals X = 30 bit for bit (max |dG| = 0.0). Re-reads: every tier-1 and stored label
equals its X = 30 label; two fine points at B = 0.2 (within 5.3e-15 of the edge) change from U and ET to RC. Edge: the declared
bracket (6.0e-11, 8.1e-11) holds on X = 60 with 0 new runs, shift 0; to 1e-16 the shift is 0 (B = 0.175) and +4.968e-15 (B = 0.2).
Log law: fails out of sample, residuals 0.4 and 0.9 by dist 1e-13 and 1.3 to 4.6 below 1e-15, starts stay at 26 to 34. Ends:
ET `top`, RC `dead`, LTd `dead`, no ET point with a stretch after x+ = 30; RC second-stretch starts to 34.1.

**Mutations on the real records** (`logs/mut_real_*.log`, analysis side only, K10 fails unmutated): `fate_swap` adds PX5; `edge_flip` and
`bracket_swap` add PX2a, PX2b; `shift_sign` adds PX2a; `law_s` adds PX4, PX4b; `es_lin` adds LAW0, PX4; `store_xless` adds nothing
(it acts in `reads`, K12). The `x_as_30`, `A_shift`, `ray_noise`, `filter_*`, `throat_full` and `family_B` effects were measured in
development at h = 0.02 only.

**Graphs.** `labels_x30_x60.svg`, `start_vs_dist.svg`, script `graph_x60.py` (vendored `data_graphs.py`, byte-identical to the
arriba 1.4.0 canonical), stdout `logs/graph_x60_output.txt`. Opened in Safari; the dark-mode QuickLook renders were inspected. Light
mode was not.

