# I397-dh610: G's ET edge at h = 0.0025, its detachment at B = 0.155 to 0.158 (#411) and its h dependence at B = 0.175 and 0.2 (#397)

Machine: dh610-fedora (Fedora, i7-12700, 20 threads and 62 GB shared with choptuik-large-d), runner `negative-mass-dh610-i397-me` (claude-me).
Issues: https://github.com/nmoinvaz/negative-mass/issues/411 and https://github.com/nmoinvaz/negative-mass/issues/397
Code: branch `wip/i397-edge0025` of nmoinvaz/negative-mass (from origin/main 4847837), worktree `~/Source/negative-mass-i397`,
`notes/wormhole_evolution/settled_mass_prompt_edge0025.py` (imports #395's `settled_mass_prompt_edge.py` and #410's `settled_mass_prompt_edge_grid.py` unchanged).
Python `~/Source/negative-mass-venv314/bin/python`, `NUMBA_NUM_THREADS=1`, long jobs as transient units `nm-i397-<name>` (Nice=10).

## Questions

- #411: at h = 0.0025, does the ET edge of family G (D = 4, X = 30) leave p*_h in #286's finest-h stall-end interval, B between 0.156 and 0.157?
- #397: at B = 0.175 and 0.2, is there an ET edge below p*_h at h = 0.0025, and does it converge in h (|e(0.0025) - e(0.005)| < |e(0.005) - e(0.01)|, e from #382)?

## Definitions (fixed here)

- Edge, ladder, bracket, bisection, e = edge/p*_h - 1 and w = bracket width / p*_h are #395's (`settled_mass_prompt_edge.py edge`, unchanged). The gains and their classes are #286's
  (`gain --center=ps`, unchanged): stall when both gains T(p*_h -/+ 1e-8) - T(p*_h -/+ 1e-6) are >= 2.0, prompt when both are below.
- **p*_h at h = 0.0025**: B = 0.155, 0.156, 0.157, 0.158 from #286's stall scans (`I286-win/runs/stallscan_B<B>_h0.0025/`, bisected to hi - lo = 5.8e-13, not rebisected). B = 0.175 and 0.2
  from #286's code run here (`settled_mass_b_stall_jobs.py`, one group per B, the same `settled_mass_b.py stallscan`), into `runs/stallscan_B<B>_h0.0025/`.
- **Edge bisection tolerance 5e-11 in A** (`edge --tol=5e-11`; #395 used 1e-10). Declared before any record: from the two reference points (p*_h -/+ 1e-8, 2e-8 apart) eight halvings
  end at 7.81e-11, which is 2.01e-9 of p*_h = 0.0388, above the RUNS bar of 2e-9 (the failure #410 reported at B = 0.156, h = 0.005). At 5e-11 the width is <= 5e-11, w <= 1.3e-9 for p*_h >= 0.0383.
- **Memory guard**: an evolution at h = 0.0025 starts only when MemAvailable >= 25 GB; two processes at most. It only waits; nothing is stopped or killed over memory. A watcher (`memsample.sh`,
  every 30 s) only reports.

## Pilot (cost only; declared before it ran)

One X = 30 point at h = 0.0025, B = 0.156, A = p*_h (1 - 1e-6) (the ladder's first rung), into `pilot/` (not into `points/`), under `/usr/bin/time -v`, stop condition 3 h. It is run before the
checks below are written because its purpose is its wall time and peak memory for the plan on #411. Its label is printed and read but no bar depends on it; the lane's first rung at B = 0.156
runs the same A again, and the two records must agree (PIL1 below).

The coordinator approved the plan and the tolerance on #411 (2026-11-30, "the --tol=5e-11 change is fine: it tightens the bracket rather than loosens RUNS"). Pilot result: B = 0.156, A = 0.03880008640780141 reads RC; wall 56.9 s,
evolve 52.0 s, peak RSS 22 854 204 kB (21.8 GiB), exit 0 (`logs/pilot_*.time`, `.log`).

## Acceptance (declared by the coordinator on both issues, each can fail)

- **RUNS**: every edge bracket has status ok and w <= 2e-9 of p*_h; each new p*_h scan reaches #286's tolerance (hi - lo <= 1e-12, no stop, rc 0).
- **PL**: #395's planted edges (`at`, `det`, `nonmono`) through the same code at h = 0.02 give their planted answers.
- **DET (#411)**: at h = 0.0025, the 0.001 interval of B where the edge first leaves p*_h by more than 2w (e < -2w), with every larger tested B also detached, is compared with #286's stall end at
  h = 0.0025 (0.156 to 0.157). Pass if they coincide; otherwise the offset is reported.
- **CLS (#411)**: the gain class at p*_h (stall when both gains >= 2, #286's bands) and the edge (at p*_h or detached) agree in every cell; otherwise the disagreeing cells are named.
- **E3 (#397)**: at B = 0.175 and 0.2 an ET edge exists below p*_h within the ladder, and |e(0.0025) - e(0.005)| < |e(0.005) - e(0.01)|, e = edge/p*_h - 1, e(0.01) and e(0.005) from #382's bisections
  (`I382-mac/bisect/B<B>_h<h>_dn_et.json`). The observed order log2(|e(0.005) - e(0.01)| / |e(0.0025) - e(0.005)|) is reported.
- **Mutations**: #410's `shift_e` moves DET; #395's `det_one_h` and `det_noD` act as before; one of mine makes E3 fail. Each is shown firing.

## Checks and bars (declared before any record of record; a failed check is a result, never a reason to change the check)

`analyze` (the script's command) prints one line per check, exit 1 when a gate fails. Cells: block 1 = B = 0.155, 0.156, 0.157, 0.158 at h = 0.0025; block 2 = B = 0.175, 0.2.

| id | what | bar | gate |
|---|---|---|---|
| PL0 | the three planted edge records (at, det, nonmono at h = 0.02) exist | three files | yes |
| PE1, PE2, PE3 | #395's planted edges | as #395: one bracket <= 1e-10, ends ET and LT, \|e - e0\| <= 1e-10, ladder monotone (PE3: not monotone, topmost transition) | yes |
| DET1, DET2, GN1 to GN3, SG1 | #395's planted tables and laws (same function, no data) | as #395 | yes |
| PD1 | planted DET table (e = -1e-9, -1e-9, -1.34e-4, -5.69e-4 at B = 0.155 to 0.158) | interval (0.156, 0.157), equal to the stall end | yes |
| PD2 | planted table with a gap (detached, at p*_h, detached) | interval (0.157, 0.158), not the stall end | yes |
| PC1 | planted CLS cells | agree at c1; c2 names 0.156 (stall, detached) and 0.158 (mixed) | yes |
| PO1, PO2, PO3 | planted E3 tables e(h) = -5e-3 - a h^p | p = 2 and p = 1: E3 holds, order 2.000 and 1.000 to 1e-9; p = -1: E3 fails | yes |
| PR1, PR2 | planted RUNS inputs | edge: pass at w = 1.3e-9, fail at 2.1e-9 and at "no bracket"; scan: pass at 5.8e-13, fail at 2.3e-12, a stop, a wrong fate, rc 1 | yes |
| RUNS | each edge record: status ok, w <= 2e-9; each new scan (B = 0.175, 0.2): rc 0, hi - lo <= 1e-12, no stop, fates (-1, -1, +1, +1) | as stated | yes |
| CTRL | this machine's run of #286's stall-scan code at (B = 0.175, h = 0.02) equals #266's stored row (I266-mac) bit for bit | bit equality of p*_h, hi - lo, four T, fates | yes |
| PS2 | the edge record's p*_h equals the stored scan's, bit for bit | equality | yes |
| EP0 | the reference p*_h + 1e-8 reads ET | label | yes |
| E1 | first event at the references: collapse below, expansion above | event key | yes |
| EB1 | bracket <= 5e-11 wide in A, ET on the upper end, RC, LTd, LT or U on the lower | as stated | yes |
| EM1 | the ladder is monotone | monotone | yes |
| GR1 | the four T of `gain --center=ps` equal #286's stored T (laptop) | 1e-6 in T, same fates | yes |
| GC1 | gains at p*_h are #286's stall (both in 4.4 to 5.8) or prompt (both in 0.00 to 0.26) | bands | no (reading) |
| PIL1 | the pilot point and the lane's record of the same A (B = 0.156, ladder rung 1) agree | label, stretches, events | yes |
| DET | the leave-interval at h = 0.0025 over block 1 | (0.156, 0.157) | yes |
| CLS | class at p*_h against edge, per cell of block 1 | no disagreeing cell | yes |
| E3a | at B = 0.175 and 0.2 the edge exists below p*_h within the ladder | status ok, e < -2w | yes |
| E3 | \|e(0.0025) - e(0.005)\| < \|e(0.005) - e(0.01)\| | strict inequality | yes |

Readings with no bar: e, w, p*_h, the gains and classes per cell, e at h = 0.005 and 0.01 where stored (I410-win, I395-mac), the three-h table of block 2 and its observed order.
The tolerance of GR1 (1e-6 in T) is declared from the development control CTRL (this machine's scan equals the Mac's bit for bit at h = 0.02), not from the real records.

## Mutations (names; the effects are computed in development at h = 0.02 and entered below before the records of record)

`shift_e` (#410's: e of the first detached cell set to 0), `det_one_h`, `det_noD` (#395's), `e3_swap` (mine: e(0.0025) and e(0.01) exchanged, so E3 reads the refinement the wrong way round),
`runs_bar` (RUNS bars tightened 200-fold on edges, 100-fold on scans), `cls_swap` (the names stall and prompt exchanged), `gr1_T` (1e-3 added to the stored T), `ctrl_T` (1e-9 added to the stored T),
`ps_next` (p*_h read at B + 0.001, at B where that has none; fires in the analysis and, run in the lane's code, in the records), and #395's `drop_ref_p`, `walk_up`, `em_rev`, `em_off`, `e_sign` for the planted edges.

## Development (h = 0.02; the stand-in for h = 0.0025; `dev/base`, `dev/m_*`, `dev_base.sh`, `dev_analyze.sh`, `dev_mut_tree.sh`; script commit 656e371 and the table fix after it)

Records: stall scans of B = 0.161, 0.175, 0.2 by `settled_mass_b_stall_jobs.py` (#286's code), `edge --tol=5e-11` and `gain --center=ps` at B = 0.158, 0.159, 0.16, 0.161 (block-1 stand-in; #286's p*_h at
h = 0.02 for 0.158 to 0.16, #286's stall end at h = 0.02 is 0.159 to 0.160), `edge` at B = 0.175, 0.2 (E3's triple 0.005, 0.01, 0.02 stands in for 0.0025, 0.005, 0.01), and the three planted edges.

- Unmutated base on B = 0.158, 0.159, 0.16 and 0.175, 0.2 (`dev/base/logs/analyze_none.2.log`, `.3.log`): 68 checks, none fails. DET reads the interval (0.159, 0.160), equal to #286's stall end at h = 0.02;
  CLS agrees in all three cells (stall, stall, prompt); E3 holds at both B with observed orders 2.51 (B = 0.175) and 1.50 (B = 0.2).
- The four-cell run with B = 0.161 (`analyze_none.log`): DET **fails**, interval (None, None): the scan of B = 0.161 at h = 0.02 reads stall again (gains 4.53, 5.77) with the edge at p*_h, so a larger B is not
  detached. CLS agrees in that cell. A development observation at h = 0.02 (#286's h = 0.02 grid ends at B = 0.160), not a result; it shows the DET rule's "every larger B tested also detached" can fail on real data.
- CTRL: this machine's stall scan of (B = 0.175, h = 0.02) equals #266's stored row (Mac) bit for bit; GR1's four T equal the stored scan's bit for bit in all four cells (B = 0.158, 0.159: #286's laptop; B = 0.16: #266's Mac; B = 0.161: this machine's own scan).
- Two code faults found by the mutations and fixed before any record: `ps_next` first read B + 0.005 (no row, a crash instead of a check firing; now B + 0.001, B itself where there is none), and the readings
  crashed on a record without a bracket or without gains (now printed as such).

### Mutation effects (computed here, before the records of record)

Analysis-time mutations on `dev/base` (`analyze --mutate=NAME`, logs `dev/base/logs/analyze_<NAME>.log`); "real" = the development records, "planted" = the planted checks.

| mutation | what it does | fires, real | fires, planted |
|---|---|---|---|
| `shift_e` (#410) | e of the first detached cell set to 0 | DET | PD1 |
| `det_one_h` (#395) | detached needs one h only | not applicable | DET1, DET2 |
| `det_noD` (#395) | detached drops the D(B) test | not applicable | DET1, DET2 |
| `e3_swap` (mine) | e(h3) and e(h1) exchanged | E3 at B = 0.175 and 0.2 | PO1, PO2, PO3 |
| `runs_bar` | RUNS bars tightened 200-fold (edges), 100-fold (scans) | RUNS x7 (edges at 0.158, 0.159, 0.16, 0.175, 0.2; scans at 0.175, 0.2) | PR1, PR2 |
| `cls_swap` | the names stall and prompt exchanged | CLS | PC1 |
| `gr1_T` | 1e-3 added to the stored T | GR1 x3 | blind (no planted T) |
| `ctrl_T` | 1e-9 added to #266's stored T | CTRL | blind |
| `ps_next` (analysis) | the stored p*_h read at B + 0.001 | PS2 x3, GR1 x3, CLS | blind |

Mutations that act where the records are made, one development tree each (`dev/m_<NAME>`, `dev_mut_tree.sh`):

| mutation | fires, real (analysis of the mutated records, unmutated) | fires, planted |
|---|---|---|
| `ps_next` (run in `edge` and `gain`, B = 0.158, 0.159) | RUNS x2 (no bracket), E1 x2, EB1 x2, GR1 x2, PS2 x2, CLS, DET | not run on planted data |
| `walk_up` | not run | PE1, PE2, PE3 |
| `drop_ref_p` | not run | PE1 |
| `em_rev` | not run | PE1, PE2 |
| `em_off` | blind on real data by construction (real ladders are monotone) | PE3 |
| `e_sign` | not run | PE1, PE2 |

Blind cells are stated, not hidden: `gr1_T`, `ctrl_T` and `ps_next` act on stored real data that has no planted counterpart, and PR1 and PR2 carry the planted RUNS inputs.
`em_off` is blind on real data (PE3 carries it). Each mutation required by the acceptance fires: `shift_e` moves DET, `det_one_h` and `det_noD` fire DET1 and DET2 as in #395, and `e3_swap` makes E3 fail.

## Launch order

Two lanes (`run_lane.sh 1` and `2`, transient units `nm-i397-lane1`, `nm-i397-lane2`, Nice=10, started a minute apart), a shared queue by `mkdir logs/claim_<group>`: cells B = 0.156, 0.157 (block 1, decisive), 0.155, 0.158
(`edge --tol=5e-11`, then `gain --center=ps`), then block 2 at B = 0.175 and 0.2 (#286's stall scan at h = 0.0025, then `edge --tol=5e-11`). `memsample.sh` reports MemAvailable and RSS every 30 s to `memlog.csv`.
After the lanes: `analyze` of the records of record (`logs/analyze_record.log`), the same under each mutation on the real records, the output file and the graph.

## Incident: kernel OOM kill of lane 1 (2026-11-30 01:53:56) and the change of plan

Lane 1 (`nm-i397-lane1`, B = 0.156, bisection step 8) was killed by the kernel's global OOM killer (`journalctl -k`: "Out of memory: Killed process 313494 (python) ... anon-rss 22 507 740 kB"; MemAvailable 0.38 GB,
swap full at 8 GB in `memlog.csv` at 01:53:55). At that moment the two lanes held 41.8 GB RSS beside choptuik-large-d's `form_s.py` with 16.9 GB. The memory guard checks MemAvailable only when a point starts, but
a point's RSS ramps from 4.5 to 22.5 GB over its first ~50 s, so two points that start close together both pass it. The rule "nothing is stopped or killed over memory" was not broken by this runner: the kernel chose the victim
(oom_score_adj 200 of the transient unit). Lane 2 survived. Stored points of B = 0.156 (19, none partial) and the ladder are intact; a rerun resumes from them (`Store` returns a stored A without rerunning).

Change: one lane at a time from here on (two lanes gave 95 s per point against 57 s alone, so about 1.2 times the throughput, and do not fit beside a 17 GB neighbor: 2 x 22.9 + 17 + 3 > 62 GB). Lane 2 continues through the
queue (B = 0.157, 0.155, 0.158, then block 2); `run_lane3.sh` resumes B = 0.156 after lane 2 ends. No bar, check or mutation changes. The per-point time of the single lane is read from `logs/*.time` and the point records (`wall`).

## Run history

- 01:28:25 lane 1 and 01:29:40 lane 2 started (`run_lane.sh`, transient units, Nice=10).
- **01:53:56 `edge_B0.156.1` KILLED** (kernel OOM kill, see Incident). Its partial output is marked in `logs/edge_B0.156.1.killed` and `logs/edge_B0.156.1.rc` (137, written afterwards). It is kept out of every
  series: the 19 completed points it stored are complete records (each line parses; the point in flight wrote nothing); its log, `.err` and `.time` are read by no analysis. The point in flight is rerun in full by
  `edge_B0.156.2` (`run_lane3.sh`, after lane 2) (coordinator, 2026-11-30: one lane at a time, mark the killed point as killed, keep it out of every series, rerun it in full).
- 02:10 B = 0.157 done (edge rc 0, 39 min 44 s wall, peak RSS 22 884 328 kB; `gain --center=ps` 48 s wall, peak RSS 193 MB: the T runs are small). Reordered by hand so the decisive B = 0.156 is read before block 2:
  `logs/claim_scan_edge_B0.175` and `claim_scan_edge_B0.2` were made so lane 2 ends after B = 0.158; `run_lane3.sh` (B = 0.156 resume) then `run_lane4.sh` (block 2) follow, one lane at a time.
- 02:36 B = 0.155 done; B = 0.158 done; 03:21 `edge_B0.156.2` (rc 0, 4 min 51 s wall, peak RSS 22 844 688 kB) resumed B = 0.156 from the 19 stored points and **reran the killed point in full**: `bise_008`,
  A = 0.03880012512980162 (the A of the killed step's last log line), label RC, 76.8 s; the file now holds 21 lines, one per A. `gain_ps_B0.156.1` rc 0; `lane 3 DONE` 03:22:29. Block 1 is complete (four cells, edge and gains).
  Block 2 follows in `run_lane4.sh` (scan of B = 0.175 started 03:22:56).
- 04:56 block 2 done (`lane 4 DONE`): stall scans of B = 0.175 (6 min 13 s) and 0.2 (7 min 1 s), edges of both (44 min 20 s and 36 min 5 s). `memlog.stop` made after the lanes; the sampler (437 samples) ended.
  Then `real_mutations.sh` (the analysis of record and nine mutations on the real records), `graph_edge0025.py`, `run_output.sh` (the note's output file).

## Results (records of record; every number is in `notes/wormhole_evolution/settled_mass_prompt_edge0025_output.txt`)

Exit codes: all lane steps rc 0 (edges, `gain --center=ps`, the two new scans) except `edge_B0.156.1`, killed (rc 137 written afterwards, see Run history); `analyze` of record exits 0 with 78 checks, none failing.

| acceptance | verdict | number |
|---|---|---|
| RUNS | pass | every edge status ok, w 7.2e-10 to 1.02e-9 (bar 2e-9); scans of B = 0.175 and 0.2: rc 0, hi - lo 5.82e-13, no stop, fates as required |
| PL | pass | PE1, PE2, PE3 (and DET1, DET2, GN1 to GN3, SG1 of the same function, and PD1, PD2, PC1, PO1 to PO3, PR1, PR2: 18 planted checks of the 78) |
| DET (#411) | pass | the edge leaves p*_h between B = 0.156 and 0.157 (e < -2w at 0.157 and 0.158 only); #286's stall end at h = 0.0025 is the same interval, offset 0.000 |
| CLS (#411) | pass | stall with the edge at p*_h at B = 0.155 and 0.156; prompt with it detached at 0.157 and 0.158; no disagreeing cell |
| E3 (#397) | pass | B = 0.175: \|e(0.0025) - e(0.005)\| = 1.503e-4 < 2.597e-4, order 0.789; B = 0.2: 4.059e-5 < 1.141e-4, order 1.491 |
| mutations | each fires | `shift_e`: DET and PD1; `det_one_h`, `det_noD`: DET1, DET2; `e3_swap`: E3 at both B (and PO1 to PO3); also `runs_bar` (RUNS x8, PR1, PR2), `cls_swap` (CLS, PC1), `gr1_T` (GR1 x4), `ctrl_T` (CTRL), `ps_next` (PS2 x4, GR1 x4, CLS) |

Per cell at h = 0.0025: p*_h, e, w, gains at p*_h (`gain --center=ps`: T(-1e-8) - T(-1e-6), T(+1e-8) - T(+1e-6)) and class:

| B | p*_h | e | w | gains | class | edge |
|---|---|---|---|---|---|---|
| 0.155 | 0.038251503492 | +5.106e-10 | 1.02e-9 | 4.4742, 5.6215 | stall | at p*_h |
| 0.156 | 0.038800125208 | -5.034e-10 | 1.01e-9 | 4.4954, 5.6462 | stall | at p*_h |
| 0.157 | 0.039357719055 | -1.0929e-4 | 7.6e-10 | 0.0000, 0.2546 | prompt | detached |
| 0.158 | 0.039916544790 | -1.2914e-4 | 7.6e-10 | 0.0124, 0.2157 | prompt | detached |
| 0.175 | 0.050397384421 (new scan) | -5.5100e-3 | 9.5e-10 | 0.0000, 0.0035 (scan) | prompt | detached |
| 0.2 | 0.068269045065 (new scan) | -9.5720e-3 | 7.2e-10 | 0.0000, 0.0035 (scan) | prompt | detached |

The T at p*_h -/+ 1e-6, 1e-8 of `gain --center=ps` equal #286's laptop values bit for bit in all four cells (GR1, difference +0.0e+00), and the stall-scan code run here reproduces #266's stored (B = 0.175, h = 0.02) row bit for bit (CTRL).
The pilot's point and the lane's record of the same A agree in label, stretches and events (PIL1).

Costs (single lane, beside choptuik-large-d's `form_s.py` at 16.9 GB and load ~11): an edge point median 76.8 s (min 41.1, max 116.3, 169 stored points), peak RSS 22.5 GB per point (22.85 to 23.01 GB per edge step under `/usr/bin/time -v`);
an edge step 25 to 44 min; `gain --center=ps` (four T) 45 to 81 s at 195 MB; a stall scan at h = 0.0025 6 to 7 min at 196 MB. The pilot alone took 56.9 s per point; two lanes took ~95 s per point each.
Memory log: minimum MemAvailable 0.38 GB at the OOM kill (01:53:55); one lane at a time afterwards.

Reported, not repaired:
- The killed step and its rerun (Run history, Incident). The OOM was the kernel's, not a stop condition of this runner; the guard of the script cannot see the 50 s RSS ramp of a point that has just started.
- #395's tolerance 1e-10 would have given w = 2.01e-9 at B = 0.156 from the reference pair (above the RUNS bar); `--tol=5e-11` was declared and approved before any record.
- Development at h = 0.02 (not a result): B = 0.161 reads stall again with the edge at p*_h, so the DET rule's "every larger B tested also detached" fails there; #286's h = 0.02 grid ends at B = 0.160.
- At h = 0.0025 the detached e is not smaller than at h = 0.005 at every cell: B = 0.157 -1.344e-4 (h = 0.005) to -1.093e-4; B = 0.158 -5.685e-4 to -1.291e-4. Reading only; no bar.

Files: `points/`, `edge/`, `gains/`, `runs/` (references' tables, stall scans), `pilot/`, `planted/`, `dev/` (development at h = 0.02 and the mutation trees), `logs/` (every step's log, `.time`, `.rc`; `analyze_record.log`, `real_<MUT>.log`),
`memlog.csv`, scripts `run_pilot.sh`, `run_lane.sh`, `run_lane3.sh`, `run_lane4.sh`, `run_planted.sh`, `real_mutations.sh`, `run_output.sh`, `dev_*.sh`, `memsample.sh`, `graph_edge0025.py` with `data_graphs.py`, and the graphs
`edge_vs_B_h.svg` (|e| against B at three h) and `e_vs_h.svg` (e against h at B = 0.175 and 0.2).
