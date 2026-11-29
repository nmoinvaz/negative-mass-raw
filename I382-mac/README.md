# I382-mac: family G's lasting fate against the ghost amplitude A, scan and bisection

Machine: the coordinator's Mac (`negative-mass-mac-i382-me`). Issue: https://github.com/nmoinvaz/negative-mass/issues/382
Code: branch `wip/i382-prompt-fate` of nmoinvaz/negative-mass, `notes/wormhole_evolution/settled_mass_prompt_fate.py` (imports #381's
`settled_mass_prompt_late.py`, read only). Written before any record of this folder is read.

## Question

#381: at B = 0.175 and 0.2, A = p*_h -/+ 1e-8 are both ET to x+ = x- = 30. The p*_h there is the depth flip of dn's trapped-cell test, not a fate
boundary. #382: is there a black-hole threshold in A at those B, by lasting fate? Step 1 classifies p*_h -/+ delta for delta = 1e-6, 1e-4, 1e-2.
Step 2 scans A for the first LT and bisects the LT/ET boundary to 1e-10. Step 3 checks that #266's p*_h -/+ 1e-8 at B = 0.15 and 0.155 read LT and ET.

## The direction of the scan (the issue's "upward")

The issue says to scan upward from p*_h. In #266's and #286's bisections collapse lies at A < p*_h and expansion at A > p*_h, so a lasting trapped
region, if any, is found going down. The coordinator (t2x) confirmed this: the issue's "upward" was the coordinator's error, corrected before any
record. Both directions are scanned, as declared: up (A = f p*_h, f from 1.01 to 10) and down (f from 0.99 to 0.1, and A = 0). LTd is reported beside LT.

## Labels

Classes are #381's (`classify`, unchanged): LT (one trapped stretch to the last crossing, end `reaches` or `top`), ET (r_- > 0 afterward, the throat
grows to the grid), RC (two or more stretches), U (anything else). The label adds one more:

- **LTd**: class U, end cause `dead`, exactly one trapped stretch, and that stretch reaches the last crossing (within #381's `reach` gap).
  A trapped region that runs to the singularity; a near-threshold small black hole reads LTd, because its dead cells end the crossings before x+ = 30.
- **BH-like** = {LT, LTd}. The scan's first BH-like point is the first LT or LTd going outward from p*_h; LT alone is reported beside it.
- An LT or LTd with end `top` or `dead` is a weaker claim than `reaches`: the r_+ = 0 curve leaves the grid (X = 30) at x+ ~ 10. The end cause is
  reported with every label.

## Grids (fixed here, before any record)

| name | A = f p*_h, f = |
|---|---|
| scan up (UP, 15) | 1.01, 1.02, 1.03, 1.05, 1.07, 1.1, 1.15, 1.2, 1.3, 1.5, 1.7, 2, 3, 5, 10 |
| scan down (DN, 14) | 0.99, 0.98, 0.97, 0.95, 0.93, 0.9, 0.85, 0.8, 0.7, 0.6, 0.5, 0.3, 0.1, 0 |
| step 1 | A = p*_h - delta and p*_h + delta, delta = 1e-6, 1e-4, 1e-2 (absolute) |
| reference | A = p*_h -/+ 1e-8 (#381's offset), also at B = 0.15, 0.155 for step 3 |

B = 0.175 and 0.2 for steps 1 and 2; h = 0.01 and 0.005 (no h = 0.02 first pass). p*_h is read from #287's (B >= 0.165) and #286's (B = 0.15, 0.155)
stored bisections at the same h.

## Bisection

If the scan's outward order has a first BH-like point at index k, the bracket is (point k - 1, point k); point k - 1 is the reference delta = 1e-8
point on the scan's side when k = 0. Midpoints in A until the bracket is <= 1e-10 in A, each midpoint classified by the same code; every
midpoint is a line in `points/` and the final bracket in `bisect/`. Both ends of the final bracket keep their tables (`runs/.../bisend_*`). A boundary
is *bracketed*, not located, if the labels at the ends of the bracket are not (not BH-like | BH-like). Non-monotone labels along the bisection
(a BH-like midpoint inside an RC or U run) are reported, and the bracket follows the bisection rule, not the story.

## Checks and bars (declared before the records; a failed check is a result, never a reason to change the check)

Gate checks fail the run (exit 1). The analysis prints one line per check. Planted checks run through the same reader (`evolve_read`, `classify`)
and the same scan, bisection and label code as the real member.

| id | what | bar |
|---|---|---|
| P1 | planted Schwarzschild r_h = 4 (exact, x+ to 30) at h = 0.01, 0.005 reads LT | class LT |
| P2 | its r_-, r, x- on the crossings against the exact horizon | rel 2e-3, 2e-3, 0.25 h (#381's) |
| P3 | planted Roberts (a = 0.55; r_- = const > 0 on r_+ = 0) at h = 0.01, 0.005 reads ET | class ET |
| P3b, P3c | Roberts r_- against its exact value; the h = 0.01 to 0.005 error ratio | rel 1e-2 and 3e-3; ratio 3 to 5 (#381's) |
| P4 | planted Schwarzschild r_h = 1 at h = 0.01: crossings end before x+ = 30 at a dead node within 3 cells | #381's |
| P4d | the same record reads LTd (U, end dead, one stretch to the last crossing) | label LTd |
| PF1 | planted family `up`: Roberts data for A <= 1.2345678901, Schwarzschild r_h = 4 above, at h = 0.02, through the up grid | first LT at f = 1.3 after 1.2; the bisection ends <= 1e-10 wide and brackets the switch |
| PF2 | planted family `dn`: Schwarzschild for A <= 0.6543210987, Roberts above, down grid | first LT at f = 0.6 after 0.7; same bisection bar |
| PF3 | planted family `none`: Roberts everywhere, up grid | no LT or LTd on the grid, ET at all 15 points |
| PF4 | planted family `dn_d`: Schwarzschild r_h = 1 for A <= 0.7654321098, Roberts above, down grid | first LTd at f = 0.7 after 0.8; same bisection bar |
| PF5 | planted family `dn` at h = 0.02 and 0.01: the scan verdict agrees (the HA2 comparison code) | first LT 0.6 at both |
| R1 | the delta = 1e-8 records at B = 0.175, 0.2, h = 0.01, 0.005 equal #381's crossings and throat tables bit for bit, and A equals #381's | equal |
| E1 | at every delta = 1e-8 record (B = 0.15, 0.155, 0.175, 0.2) the first event is collapse (A < p*_h) or expand (A > p*_h) | exact |
| S3a | B = 0.15, 0.155, both h: A and the first event's cell (j, i) of the delta = 1e-8 records equal #266's stored `point` and `up` | equal |
| S3 | B = 0.15, 0.155, both h: the labels at p*_h -/+ 1e-8 are LT (collapse side) and ET (expansion side), as #266's sides | LT and ET exactly (acceptance line 3) |
| S3d | the same with LT or LTd allowed on the collapse side | supplementary, not a gate |
| HA1 | the label of each delta = 1e-8 and step-1 point is the same at h = 0.01 and 0.005 | equal |
| HA2 | at each B and direction the scan's first LT and first LT or LTd are the same at both h | equal |

S3 is not tuned to a development read: the development instance of the stall side is B = 0.1, h = 0.01 (#286's stored point and up), not a scan B. It read
**RC on the collapse side and U on the expansion side** (events and A equal #266's, S3a passes). S3's bar stays LT and ET as written. If B = 0.15 and 0.155
read like B = 0.1, S3 fails and that is the result: the two classifiers do not agree where the stall exists, and the note says so.

Real-data reads that are *not* checks and carry no bar: the labels of step 1 and the scan, the verdict per B, the bisected boundary. They are reported
with the end cause (`reaches`, `top`, `dead`).

## Mutations (`--mutate=NAME`, each computed in a development tree before it is declared)

The development trees are `dev/<name>/` (not records; `dev_effects.sh`, `run_dev_all.sh`): the planted solutions, the planted families, the
delta = 1e-8 points at B = 0.2 (h = 0.01 and 0.005) and the stall-side instance B = 0.1 (h = 0.01), then `analyze`. The base tree `dev/base2` passes 30 lines and
fails only S3 and S3d (B = 0.1 reads RC and U, above). A mutation's effect is the lines that fail beyond those two.

| `--mutate=` | what it breaks | checks that fire in development (count of lines) | passes of 30 |
|---|---|---|---|
| `fate_swap` | label LT and ET swapped in the driver's labels | PF1, PF2, PF3, PF4, PF5 | 25 |
| `scan_dir` | the scan read in the opposite direction | PF1, PF2, PF4, PF5 | 26 |
| `grid_off` | the first BH-like point taken one grid point late | PF1, PF2, PF4, PF5 | 26 |
| `bis_flip` | the bisection's predicate inverted | PF1, PF2, PF4 | 27 |
| `side_swap` | A = p*_h -/+ delta with the sides swapped | E1 x6, R1 x4, S3a x2 | 18 |
| `ps_off` | p*_h shifted by +1e-9 | R1 x4, S3a x2 | 24 |
| `family_B` | B offset (the member is not the stored B) | E1 x3, R1 x4, S3a x2 | 21 |
| `ha_swap` | LT and ET swapped in the second h's labels (HA1, HA2, PF5) | HA1 x2, PF5 | 27 |
| `cls_sign` | sign of r_- in the trapped test flipped: planted LT and planted ET change class | P1 x2, P3 x2, P4d, PF1, PF2, PF3, PF4, PF5 | 20 |
| `rm_sign` | sign of r_- in the reader flipped | P1 x2, P2 x2, P3 x2, P3b x2, P3c, P4d, PF1, PF2, PF3, PF4, PF5, R1 x4 | 11 |
| `rp_sign` | sign of r_+ in the reader flipped (the + to - crossings of r_+) | P1 x2, P2 x2, P3 x2, P3b x2, P3c, P4, P4d, PF1, PF2, PF3, PF4, PF5, R1 x4 | 10 |
| `throat_max` | throat locus taken at the maximum of r on each slice | P3 x2, PF3, R1 x4 | 23 |
| `throat_nodead` | slices with a dead node kept in the throat locus | none (blind in development; no effect is claimed) | 30 |
| `xp_scale` | x+ of the crossings scaled by 1.03 | P2 x2, R1 x4 | 24 |
| `alive_off` | every node taken alive (the dead mask ignored) | P4, P4d | 28 |
| `rm_onesided` | one-sided first-order difference for r_- | P2 x2, R1 x4 | 24 |
| `rm_order1` | r_- scaled by 1 + h/2 (a first-order error) | P2 x2, P3b x2, P3c, R1 x4 | 21 |
| `cls_gap0` | the stretch merge gap set to 0 | P1 x2, P4d, PF1, PF2, PF4, PF5 | 23 |

`throat_nodead` is blind in development: no check fires, and no effect is claimed for it. The scan, the bisection and the labels of the real member
are tested through the planted families (PF1 to PF5) and the checks on the delta = 1e-8 records; the step-1 and scan labels of the real member have no
mutation of their own (they are reads, not checks).

## Run plan

1. This README is committed and pushed before any record is read.
2. Planted records into `planted/`: Schwarzschild r_h = 4 and Roberts at h = 0.01, 0.005; Schwarzschild r_h = 1 at h = 0.01; the families `up`, `dn`, `none`,
   `dn_d` at h = 0.02 and `dn` at h = 0.01 (`settled_mass_prompt_fate.py planted`, `planted_fam`).
3. Pilot: B = 0.2, h = 0.005, A = 0 (the scan's factor 0), detached, `NUMBA_NUM_THREADS=1`, nice 10, under `/usr/bin/time -l` and `gtimeout 7200` (120 min of
   wall time is the stop condition). The pilot's time, peak memory and dead geometry are read and posted; its label is not read until the lane
   evaluates the same A. A = 0 was smoke-tested at h = 0.02 for exit status and an ERR flag only.
4. Lanes (`lane --kinds=ref,step1,scan_dn,scan_up`) for B = 0.175 and 0.2 at h = 0.01 and 0.005, at most two processes at once (h = 0.005 peaks near 6 GiB),
   37 points per lane. The point store is resumable and caches by A.
5. Step 3: `lane --kinds=ref` for B = 0.15 and 0.155 at both h.
6. Bisection (`bisect --dir=dn|up`) for each (B, h, direction) whose scan has a first BH-like point, to 1e-10 in A.
7. `analyze`, `verdict`, the graphs (`graph_prompt_fate.py`, the arriba graph-data primitives vendored as `data_graphs.py`), the output file, the note.
   Nothing stops or kills a process because of memory; a watcher only reports. A run that raises is a record with label ERR and is reported.

## Stored

- `points/B<B>_h<h>.jsonl`: one line per evaluation (A, p*_h, label, class, stretches, end cause, X_end, events, dead counts, timings, memory, `mutation`).
- `runs/B<B>_h<h>/<tag>/`: `crossings.npz`, `throat.npz`, `dead_first_j.npy`, `run.json` for every reference, step-1 and scan point and for both ends of each
  final bisection bracket (`bisend_*`). Bisection midpoints keep their line in `points/` only.
- `bisect/B<B>_h<h>_<dir>.json`, `planted/`, `logs/`, `dev/`, the graphs and their script.

## Post hoc: the ET edge and the gap reading (declared after the 16 jobs and the declared bisections were read; bars fixed before any edge run)

**What was read.** The declared bisection (rule: not BH-like | BH-like, RC not BH-like) ends at an RC | LTd boundary at all four (B, h). The tables at its two ends
(`runs/.../bisend_dn_in`, `bisend_dn_out`) have two trapped runs and a gap between them of 0.51 (RC end) and 0.50 (LTd end) in x+ at h = 0.01, 0.505 and 0.50
at h = 0.005 (B = 0.175: 3.64-7.19 | 7.70-13.80 and 3.64-7.20 | 7.70-13.80). The reader merges gaps up to `gap` = 0.5. So the declared boundary is where the gap passes
the merge tolerance, not a change in the data's fate. The issue's "LT/ET boundary" is the ET edge: ET on one side, anything else on the other. The declared data bracket it
only between ET at A/p*_h = 0.995 and RC at 0.994844 (B = 0.175, h = 0.01), and between the corresponding stored points elsewhere. Also read: B = 0.2, f = 1.03 is U at both h
because r_- after the stretch reaches -1.078e-3 (h = 0.01) and -1.003e-3 (h = 0.005) against the cut -1e-3, with no stretch (a cut near-miss); it is not bisected.

**Added (code `settled_mass_prompt_fate.py` at eac37a7).** Not changes to any declared check or bar above; the declared verdict lines stay as printed.
- `bisect --edge=et` (dn only; B = 0.175, 0.2; h = 0.01, 0.005): inner = the delta = 1e-8 point on side m (ET), outer = the first scan point that is not ET (dn_0.99, LTd), predicate
  "label is not ET", tolerance 1e-10 in A, stored midpoints at equal A are reused. New points are kind `bise`, tag `bise_dn_NNN`; result `bisect/B<B>_h<h>_dn_et.json`; the tables of
  its two ends `runs/B<B>_h<h>/bisend_dn_et_in|out`. Bracketed, not located, if the ends are not (ET | not ET).
- `gaps`: for every stored table the trapped runs without merging (the reader's own `stretches` with gap = 1.5 h) and the gaps between them. No bar.

| id | what | bar |
|---|---|---|
| PFE1, PFE2, PFE3 | planted families `up`, `dn`, `dn_d` (h = 0.02) bisected at their ET edge | first non-ET at 1.3 (LT) after 1.2, at 0.6 (LT) after 0.7, at 0.7 (LTd) after 0.8; the final bracket <= 1e-10 holds the switch, ends ET and LT, LT, LTd |
| EB1 | each real ET-edge bracket | width <= 1e-10, inner end ET, outer end not ET (read from the stored points) |
| G1 | synthetic crossings, one hole of width 0.40 and of 0.60 in one trapped run (h = 0.01) | default reader: 1 and 2 stretches; unmerged reader: two runs with the hole as gap, to 1e-9 |
| GAP1 (supplementary) | the declared bracket's ends | gap > 0.5 at the RC end, <= 0.5 at the LTd end (merge tolerance 1e-9 as the reader's) |

**Mutations (effects computed in development, `dev/edge_base`, `dev/edge_flip`, before this text).** `--mutate=edge_flip` (the edge predicate becomes "label is ET") fires PFE1, PFE2 and PFE3
(the bracket collapses onto the outer scan point). `--mutate=cls_gap0` (#381's: merge gap 0) fires both G1 lines (the reader then drops every run as shorter than 0.1, merged 0 and unmerged 0).
EB1 and GAP1 have no development mutation; they read the stored records and are reported with their values.

**Reading rules for the note.** The ET edge is a boundary of the reader's classes on X = 30; with end `top` or `dead` beyond it a weaker claim than `reaches`. Neither bisection is a
bound on the fate: a trapped stretch that starts beyond the top of the grid (x+ ~ 14, where r_+ = 0 leaves X = 30) would read ET.

## Post hoc 2: the start of the second trapped run against the distance to the ET edge (declared before the h = 0.005 edge records were read)

**What was read first.** The two h = 0.01 ET-edge bisections (B = 0.175, 0.2) were read before this text: the RC reads next to the edge have a second trapped run whose start x+ moves out as A
approaches the edge (B = 0.175: 9.77, 10.59, 11.60, 14.19, 17.97; the log lines `point bise ...`). The reading below was written after seeing that, and is declared before the h = 0.005 edge
records are read; they are an out-of-sample read of it.

**Added (code at the commit after eac37a7: `edgescale`).** For each (B, h) with an ET-edge bisection: edge A_e = the midpoint of its final bracket; rows = the `bise` records labeled RC with at least two
merged stretches and 2 bracket widths <= dist = A_e - A <= 1e-4 A_e; a least-squares line start = c + s ln(dist), start = x+ of the second stretch's start. The residual rms is a spread about the line, not an
error of s; A_e is known to the bracket width, which moves ln(dist) of the nearest row by at most ln(1.5) ~ 0.4.

| id | what | bar |
|---|---|---|
| ES1, ES2 | the fit on planted laws start = 3 - ln(dist) and 7 - 0.5 ln(dist), 17 points, dist from 1e-9 to 1e-5 | slope to 1e-9, intercept to 1e-7, rms < 1e-9 |

The real values (s, c, rms, the table of start against dist) carry no bar. **Mutation** `--mutate=es_lin` (the fit regresses against dist, not ln dist) fails ES1 and ES2 (computed in development: slopes -7.6e5 and -3.8e5,
rms 2.0 and 1.0).

## Results (appended after all runs; nothing above was edited)

Code: branch `wip/i382-prompt-fate` of nmoinvaz/negative-mass, driver `settled_mass_prompt_fate.py` at 1285f45, note
`notes/wormhole_evolution/settled_mass_prompt_fate.md` and output `settled_mass_prompt_fate_output.txt` at 622be8c.

`analyze` exits 1 with 92 checks and failed ['S3'] (B = 0.15, 0.155, both h: RC and ET, not LT and ET). `verdict`, `gaps` and
`edgescale` exit 0. The 16 declared jobs, the 4 ET-edge bisections, the pilot and the planted runs all exited 0 (`logs/lanes_exit.txt`,
`logs/edge_exit.txt`). The graphs were regenerated at 1285f45 (`graph_prompt_fate.py`, table in `logs/graph_table_1285f45.txt`; the
earlier `logs/graph_table.txt` is kept).

Answer in one line: at B = 0.175 and 0.2 the reads at p*_h -/+ 1e-4 are ET, and the ET edge lies 0.51 % to 0.54 % and 0.94 % to
0.95 % below p*_h; below it RC, then LTd to A = 0; no LT; numerical evidence on X = 30, two h.
