# I381-mac: G's prompt branch past level 0 to x⁺ = x⁻ = 30 (dn.evolve, B = 0.175 and 0.2, h = 0.01 and 0.005, p*ₕ ∓ 1e-8)

Machine: the coordinator's Mac (macOS, `~/Source/negative-mass/.venv`, `NUMBA_NUM_THREADS=1`, `nice -n 10`, at most 2 processes).
Issue: https://github.com/nmoinvaz/negative-mass/issues/381 (follows #287, `settled_mass_prompt.md`).
Code: branch `wip/i381-prompt-late` of nmoinvaz/negative-mass, `notes/wormhole_evolution/settled_mass_prompt_late.py`. The scripts are
imported from the checkout and read only: `dn.py`, `settled_mass_b.py`, `threshold.py`, `throat_locus.py`. This README is written
before any run of record is read. The development runs below are not records.

## What is run

- Member: family G of #287 (D = 4, a = 1, eps = (−1, +1), nf = 4) via `th.family("G", A)` and `dn.ellis_rays` at `B`, on the
  square grid x⁺, x⁻ ∈ [0, X], X = 30, N = X/h. p*ₕ is #266's bisected threshold, copied to `I287-win/runs/G_B<B>_h<h>/.../pstar`.
  Side `m` is A = p*ₕ − 1e-8 (the collapse side), side `p` is A = p*ₕ + 1e-8 (the expansion side).
- Evolution: `dn.evolve(d, store=True, stop=False, rcut=0.05, fcut=1e300)`, no early stop. A cell with r < 0.05 is dead, and dn's dead set
  is closed to the upper right (a dead cell kills its causal future).
- Records: B ∈ {0.175, 0.2} × h ∈ {0.01, 0.005} × side ∈ {m, p}, each in `runs/G_B<B>_h<h>_<side>/`: `crossings.npz`, `throat.npz`,
  `dead_first_j.npy`, `run.json`, `log.txt` (stdout, stderr and `/usr/bin/time -l`), `started.txt`, `ended.txt`, `exit.txt`. The planted runs are in `planted/`.
- Reader of the r₊ = 0 curve: node differences r₊ = (r[i+1,j] − r[i−1,j])/2h and r₋ = (r[i,j+1] − r[i,j−1])/2h (as
  `I287-mac-review/ind287.py`). A crossing is a + to − zero of r₊ along x⁻ in a column i between two alive nodes (linear in r₊),
  with r, r₋ and e^{−f} interpolated there. A node is alive when it and its four neighbors are not dead.
- Reader of the throat locus (as #267's readers): on every slice i + j = s with no dead node, the minimum of r with the parabolic
  refinement of `dn.throat_min`. It gives t, l, r_min, f, and x⁺, x⁻ of the point.
- Grid ends: the r₊ = 0 curve can leave through the top edge x⁻ = X before x⁺ = 30, or reach dead cells. The outcome is then read as
  far as the crossings go, and the end and its cause are reported (below). Nothing past it is extrapolated.

## Outcome classes (rules declared first)

Constants: `xmin = 2.0`, `bar = 1e-3`, `gap = 0.5`, `minlen = 0.1`, `after = 0.5`, `reach = 0.5`, `throat_reach = 1.0`, `win = 5.0`.

- **S, the trapped stretches:** the crossings with x⁺ > 2 and r₋ < −1e-3, merged across gaps of at most 0.5 in x⁺, kept when at least
  0.1 long.
- **X_end:** the x⁺ of the last crossing. **End cause** of the crossing list:
  - `reaches`: X_end ≥ X − 0.5.
  - `top`: the last crossing, advanced in x⁻ by its step from the previous column, is within 2h of the grid's top, or its x⁻ ≥ top − 3h.
  - `dead`: a dead node within 3 cells above the last crossing, in its column or the next three.
  - `none`: otherwise (r₊ has no more + to − zeros).
- **Throat grows:** over the last 5 units of t of the throat series, the least-squares slope of r_min is > 0 and r_min ends above where
  the window began. **Throat reaches the grid:** max(x⁺, x⁻) of its last slice ≥ X − 1.
- **RC (recollapse):** two or more trapped stretches.
- **LT (lasting trapped region):** one stretch, trapped to the last crossing (its end ≥ X_end − 0.5), and the end cause is `reaches`
  or `top`.
- **ET (expanding throat):** at most one stretch, r₋ > 0 on every crossing from the stretch's end + 0.5 (from x⁺ = 2 if none), the
  end cause is not `dead`, and the throat grows and reaches the grid.
- **U (undecided):** anything else, with the reason and, if the crossings end before the grid, the end and its cause. A U is not
  counted as agreement or as any of the three outcomes.

The outcome at x⁺ = 30 per side, B and h is the class. The class changes where a stretch begins or ends, where the crossings end,
and where the throat radius first exceeds 1.5 (HA5).

## Checks, bars and mutations (`--mutate=NAME`)

Each check is declared here and computed on the stored runs by `analyze`. Bars are fixed now; none is changed after a record is read.

| id | check | bar | mutations that fire it in development |
|---|---|---|---|
| P1 | planted Kruskal Schwarzschild r_h = 4 (affine gauge, x⁺ to 30) through the same reader at h = 0.01, 0.005 is LT | class LT | rm_sign, rp_sign |
| P2 | its r₋, r and x⁻ on the crossings against the exact horizon (r₋ = −(V0 + x⁺/L), r = L, x⁻ = x_h) | rel 2e-3, 2e-3, 0.25 h | rm_sign, rp_sign, xp_scale, rm_onesided, rm_order1 |
| P3 | planted Roberts (D = 4 ghost, r² = a(p² + m²) − pm, a = 0.55, f = 0), r₋ > 0 constant on r₊ = 0, is ET | class ET | rm_sign, rp_sign |
| P3b | its r₋ against sqrt(4a² − 1)/(2 sqrt a) = 0.308957 | rel 1e-2 (h = 0.01), 3e-3 (h = 0.005) | rm_sign, rp_sign, rm_order1 |
| P3c | the P3b errors at h = 0.01 and 0.005 are second order | ratio 3 to 5 | rm_order1, rm_sign, rp_sign |
| P4 | planted Schwarzschild r_h = 1 at h = 0.01 loses the horizon to dead cells before 30 (the information end) | U, end `dead`, X_end < 29 | alive_off, rp_sign |
| E1 | the first event of side m is a collapse, of side p an expansion | exact | side_swap |
| C1 | the first trapped stretch of side m against #287's map at the same B and h | 2h + 1 % of the end | xp_scale, rm_onesided, rm_sign, rp_sign |
| C2 | r₋ > 0 on every crossing from that stretch's end + 0.5 to x⁺ = 8 | all | rm_sign, rp_sign |
| HA1 | the class is the same at h = 0.01 and 0.005, per side and B | equal | ha_cls |
| HA2 | the stretch ends agree at the two h | max(2 %, 0.03) | ha_shift, ha_cls |
| HA3 | the crossing list ends with the same cause, and X_end agrees unless the cause is `reaches` | max(2 %, 0.1) | ha_shift, rp_sign |
| HA4 | the throat radius at the last common t agrees | 2 % relative | ha_shift |
| HA5 | the t at which the throat radius first exceeds 1.5 agrees, or is absent at both | max(2 %, 0.1) | ha_shift |
| D1 | `data_id`: the member's rays equal #287's `run_real_g` bit for bit on the common nodes (B = 0.2, h = 0.01), and the member's fates at p*ₕ ∓ δ are −1, +1 | exact | family_B, ps_off, side_swap |
| TH1 | `throat_id`: the throat reader equals `dn.throat_min` and `throat_locus.sweep` on B = 0.2, h = 0.02, X = 15 (TH1), and `dn.throat_min` with a block of nodes marked dead (TH2) | 1e-12 | throat_nodead, throat_max |
| PC | `cls_test`: the classifier on synthetic crossing tables at both h (LT, ET, RC, U cases, blips, gaps, dead cells, top exits, short throat series) | every case equals its expected class | cls_sign, cls_gap0 |

Mutations: `rm_sign` negates r₋; `rp_sign` flips the crossing direction; `alive_off` ignores dead nodes in the reader; `xp_scale` scales x⁺
by 1.03; `rm_onesided` reads r₋ as a forward difference; `rm_order1` multiplies r₋ by 1 + h/2; `side_swap` swaps the sign of ∓1e-8;
`ps_off` adds 1e-9 to A; `family_B` sets #287's `b_offset` mutation of the family; `ha_shift` scales the coarser run of HA2, HA3, HA4 and HA5 by 1.03;
`ha_cls` flips the class sign for the finer run; `throat_nodead` keeps slices with dead nodes; `throat_max` takes the maximum of r;
`cls_sign` and `cls_gap0` change the stretch rule (negated r₋; no merging).

Development effects (`dev_effects.sh`; planted at h = 0.01 and 0.005, the real member at B = 0.2, h = 0.02 and 0.01 to x⁺ = 10,
logs in `dev/logs/`): the unmutated `analyze` gives 28 checks and none failed; every mutation fails the checks in the table above and
no others (`dev/logs/analyze_<mutation>.txt`; `cls_test` fails 25 cases under `cls_sign` and 17 under `cls_gap0`; `throat_id` and `data_id`
fail under their mutations). `dev_v1/` and `dev_v2/` hold earlier passes before two guards, HA4 and HA5, and the last two mutations were
added; they are kept, not used.

P3b's bars were set from the first development errors (6.6e-3 at h = 0.01, 1.65e-3 at h = 0.005, second order) on the planted case, not
on any record. A control that fires on a record stops the work until the cause is known.

## What was read in development

The development tree has the real member at B = 0.2, h = 0.02 and 0.01 on a grid of X = 10 only. It reproduces #287's stretch
(3.68 to 4.76 and 3.68 to 4.75; #287's map 3.69 to 4.77 and 3.675 to 4.755) and r₋ > 0 after it. Its r₊ = 0 curve leaves through
the top edge at x⁺ ≈ 8.8 (x⁻ jumps from 8.47 to 9.95 over one column) on both sides, and the throat grows to 2.1 at t = 12.
Whether the curve leaves the top of the X = 30 grid before x⁺ = 30 is not known, and is answered by the records.

## Run plan

1. Planted records (`planted/`), `cls_test`, `data_id`, `throat_id` into `checks/`, and the README committed to RAW.
2. Pilot: B = 0.2, h = 0.005, side m, X = 30, detached under `/usr/bin/time -l`, `nice -n 10`. Stop condition: 120 minutes of wall
   clock (stop only my own PID and report). Nothing stops on memory. Only the time, the memory and the dead-cell geometry are read before
   the other records start, and the memory is posted on the issue before them. The pilot is the record of that case if it completes.
3. The other seven records at most two at a time, detached, one background loop waits for them.
4. `analyze --raw=...` for the table of outcomes and the checks, `graph_prompt_late.py` for the SVG (r₋ on r₊ = 0 and the throat radius against x⁺,
   both sides, both B, h = 0.005), made with `/arriba:graph-data`.

Numbers quoted in the notes come from `settled_mass_prompt_late_output.txt` (the `analyze` output of record).

## Pilot (B = 0.2, h = 0.005, side m, X = 30)

Started 2026-11-29T04:31:09Z (UTC), ended 04:31:37Z, exit 0: 28 s wall, 6.73 GB maximum resident set size (`/usr/bin/time -l`; 6.42 GB by
`resource`), N = 6000, nf = 4, no dead cell (r never falls below 0.05). The 120 minute stop condition was not reached. The last line of
the run's log also prints the class of the run (ET, crossings end at x⁺ = 10.055 through the top edge); that is the unreviewed first
reading, and it does not change the plan below. README commit before the pilot: e5a7d22a.

## Post hoc: depth of the trapped region against dn's event tolerance (declared after reading the eight records)

Not in the table above. Reason: the eight records give the same outcome and nearly the same tables on both sides (the m and p tables
differ by at most 2e-3 in x⁻, 2e-5 in r₋ and 5e-5 in the throat radius), while dn's first event is a collapse on side m and an
expansion on side p. dn's collapse event needs a cell with r₊ < −tol and r₋ < −tol, tol = 1e-2 (`dn.cell_fields`,
`dn.events_from_grid`), and p*ₕ is the bisected flip of that event. Reading, `settled_mass_prompt_late.py depth` (code commit 2b888ad):
q = min over alive cells of max(r₊, r₋) (cell-centred), evolved with `dn.evolve` at X = 10 (the square [0, 10]² is causally the
same data as the first 10 units of the X = 30 grid). Bar **DP**, exact: dn's collapse event is present iff q < −tol on every side, and
side m has it and side p does not. Mutations: `tol_off` (tol × 1.05 in the prediction only) and `side_swap`; both fail DP in
development (B = 0.2, h = 0.02: q = −0.010000059 on m, −0.009999941 on p; `dev/logs/depth_*.txt`). The readings at h = 0.01 and
0.005 are read after this paragraph is pushed. DP is a consistency check of the event's reading, not a result about late fate.

Also post hoc, code commit 48ef4c1: `settled_mass_prompt_late.py sides` prints the largest difference between the stored tables of side m and
side p (same columns, same h: x⁻, r, r₋, e^{−f} on the crossings, and the throat radius), and, as a control that the reader resolves
differences, the largest difference of r₋ on r₊ = 0 between h = 0.01 and 0.005 of side m on x⁺ ∈ [2, 9]. Descriptive, no bar. Its
output and the `depth` output are appended to `settled_mass_prompt_late_output.txt` of the code branch, after the `analyze` output.
The graph (`graph_prompt_late.py`, `prompt_late_h0.005.svg`, `data_graphs.py` vendored unchanged from the arriba graph-data skill) reads
the stored records through the driver's own loaders and classifier and prints its table on stdout (`checks/graph_table.txt`).

## Final state

All eight records ran (exit 0, `runs/*/exit.txt`). `analyze`: 46 checks, none failed (`checks/analyze_record_output.txt`, stderr
`checks/analyze_record_stderr.txt`). Outcome at x⁺ = x⁻ = 30: ET on both sides, both B, both h; HA1 to HA5 pass. The code branch
`wip/i381-prompt-late` (nmoinvaz/negative-mass) holds the driver (last change 48ef4c1), the output of record and the note
`notes/wormhole_evolution/settled_mass_prompt_late.md` (head 231b8b1). Peak memory above is decimal GB; the note quotes GiB.
