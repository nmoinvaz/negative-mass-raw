# #337 report: anchor and κ-sized table for `hs.KChart`, guard in `lin.Chart`

Worktree `~/w337` (main 3a6fc45). Written 2026-12-24, about 22:40 UTC. Nothing committed, pushed or posted.

## Answer

The change is made and every acceptance criterion passes.

- `hs.KChart(c, pi_max, pi_min, mut, rho_c=None)`: `rho_c=None` is the stock chart; a number anchors Π(ρ_c) = 1 there and sizes the table by κ (`table_pi_max`, the sizing of #310's `KChartRc`).
- `lin._solve_delta` raises `ValueError` when the root of δ = Π E(ρ_h + δ) lies outside the table. It is the one place Π becomes ρ, so `bg`, `rho_of_x`, `jetsK` and `gaugeK` all raise.
- The default arguments give bit-identical tables and outputs to main at every class and member checked (150 of 158 compared constructions byte-identical; the other 8 raise the same error on both).
- No user queries beyond its table: 0 of 2.77e9 queries in 15 instrumented runs. So the new raise changes no existing verdict. I did not need to stop.
- Of the existing checks, 15 reran in full and 8 `derive` commands reran, with the same exit codes, verdict lines and logs. Two users, #322 (`remainder.py`) and #279 (`late_growth.py`), were rerun in part and rest on byte equality of their caches. Details and projected cost below.

## Resume

The first run was cut off at 20:46 by a restart, after 41 minutes. I kept the design (`~/out337/DESIGN.md`, 20:10; Sec. 0 of the note is unchanged line for line), the code change and `chart_anchor.py`. I redid:

- All "new"-code reruns of the first run. Their sources could not be shown to equal the final code (the tree was resynced at 20:28 after the runs began), so I set them aside in `~/out337/pre_restart/` and ran them again.
- The partial baseline runs `c1off_all` and `linear_check` (no end in their logs; `linear_check.rc` was a stale 1 from an earlier attempt).
- The mutation round (the first `anchor_off` never finished, see below) and the dumps.

I kept the completed baseline runs on main (c1all, c1members, evolveclassr, fullslice, hs_check, hs_derive, static_c1), since main's tree is frozen. `hs_check_norc` is a duplicate and unused. Never more than 2 processes at once.

## Acceptance

| criterion | result |
|---|---|
| `chart_short` becomes an exception at c = −10 and −0.01 | G1: raises at exactly those two of the 20 members, the set predicted from the table ends (Π_hi = 1.46e6 and 6.5e5, below 1e12). The other 18 tables end at Π ≥ 1.4e15. |
| main was silent there | O1 on main: returns, and the independent reference reads 5.44e-1 and 5.27e-1 (#310: 5.4e-1, 5.3e-1). The same check on the change fails (`old_on_new`). |
| C0 ≤ 1e-9, stock class, five members | C0s (#310's `check_C0`) and C0i (own mpmath reference, 40 digits): 2.6e-10, 5.2e-13, 7.6e-14, 8.8e-14, 8.2e-12 at c = −10, −3, −0.5, −0.1, −0.01. The 15 other members pass (largest 3.3e-12). P0 (planted truth for C0i): 3.9e-38 against bar 1e-30. |
| class builds at ρ_h ≥ 1 | S1: all 20 members, table reaches Π = 1e12. B3: `par` and `tab` equal `KChartRc` byte for byte at 20 members. R1: ρ(1) = ρ_c to 1e-13. |
| existing checks rerun, verdicts unchanged | below |
| each new check can fail | 12 mutations plus 2 for the comparison modes, each run once: exit 1 and the fired set equals the set declared from the development runs (`chart_anchor.py mutations`: 12 of 12). Unmutated: exit 0. |
| default bit-identity | below |

## Bit-identity of the default arguments (per class)

Compared with `tobytes`: `par`, `tab`, and at 161 values of Π per chart `bg`, `rho_of_x`, the `_solve_delta` chain, `jetsK`, `gaugeK`.

| class | charts | byte-identical | raised on both, same message | differ |
|---|---|---|---|---|
| `lin.Chart(c)` defaults, 20 members | 20 | 18 | 2 (c = −10, −3) | 0 |
| `hs.KChart(c)`, `pi_max` = default, 1e12, 400 | 60 | 54 | 6 (c = −10, −3 × 3) | 0 |
| `KChartRc` (#310), 20 members | 20 | 20 | 0 | 0 |
| charts the users build (58 distinct, from the instrument) | 58 | 58 | 0 | 0 |

This is what keeps #335, #336 (dh610, dh170) and #338 (sprite1) valid: the classes and members they use give the same bytes. `ulp` (1 ulp in one table entry) fires it; `default_shift` fires it.

## Users and reruns

Grep of every import of `horizon_sector` and `linear` and of the modules that import those. Owner issues are from the module docstrings.

| user | issue | command | s main / change | status |
|---|---|---|---|---|
| `static_c1_near0_339.py` | #339 | check | 6 / 3 | rerun |
| `horizon_recount.py` | #249 | planted, yinf | 24 / 23, 27 / 26 | rerun |
| `first_law_lit.py` | #312 | planted --only=P2 | 5 / 5 | rerun (it imports `c1_off_s`; not in your list) |
| `full_slice.py` | #258 | check | 77 / 64 | rerun |
| `evolve_classr.py` | #250 | check | 86 / 81 | rerun |
| `horizon_sector.py` | #248 | derive, check | 47 / 45, 426 / 401 | rerun |
| `static_c1_all.py` | #310 | check | 156 / 148 | rerun |
| `static_c1.py` | #259 | check | 284 / 263 | rerun |
| `static_c1_members.py` | #301 | check | 398 / 365 | rerun |
| `horizon_basis.py` | #302 | check (cold cache) | 360 / 329 | rerun; 50 cache files identical |
| `linear.py` | #232 | check | 333 / 326 | rerun |
| `c1_off_s.py` | #303, #312 | 7 marches × 3 h, check | 324 / 316 | rerun; 21 caches identical |
| `eh_area.py` | #311 | 11 marches × 3 h, check | 235 / 219 | rerun; 33 caches identical; T4 fails on both (below) |
| `derive` of 8 users | | derive | 1 to 28 | rerun |
| `remainder.py` | #322 | warm --items=A0 | 634 / 602 | **byte equality only**: 3 caches identical, 0 beyond-table queries |
| `late_growth.py` | #279 | warm G,mode at h = 0.01, 0.005 | 39 / 39 | **byte equality only**: 4 caches identical |
| `remainder_graph.py`, `horizon_recount.py` bounce/count/members/n2 | | | | not run; no chart use (grep) |

Not rerun:

- `remainder.py check` needs 14 more warm items. If each costs what A0 did (634 s, not measured), that is about 2.6 h per side, 5.3 h for both in one process.
- `late_growth.py check` needs items R, O1, gauge and h down to 0.00125. Not measured.

Issue list: #248, #258, #259, #301, #302, #310 reran in full. #322 rests on byte equality of its A0 readouts. This falls short of the issue's literal "reruns" for #322 and #279; say so when you post.

## What failed or disagrees

1. **C0 differs from #310's record at all five members** (record: 2.5e-10, 1.1e-12, 5.4e-13, 1.4e-13, 6.6e-13; here 2.6e-10, 5.2e-13, 7.6e-14, 8.8e-14, 8.2e-12). Main's own `static_c1_all.py check` on this machine prints the values of this run, and so does the change, so the change is not the cause. All are far below the bar. The record was made on an aarch64 Pi 5; this machine is x86_64. Platform is a guess; I did not test it.
2. **`eh_area.py check` fails T4 on main and on the change**, with the same log after timings. `eh_area.md` A3 documents T4's baseline failure. Verdict unchanged.
3. **Check code changes after the design** (the note's Sec. 2 lists them): S1 now builds the class that `chart_short` replaces (the first S1 did not fire, against the declared effect); O1 and `old_on_new` added for the design's "main was silent" control; `anchor_off` fires S1, E1 and A1 as well as what the design guessed.
4. **A hang found by `anchor_off`.** With the anchor ignored, #310's `rho_ref` (read-only) iterates Newton across the horizon and does not return (16 minutes at c = −0.01). The first run's dev log stopped there. C0s now has a 30 s limit per member and reports a failure. Passing members take under 3 s. No bar changed.
5. **The first run's `base/linear_check.rc` was 1** (38 s). Its log was overwritten by a later attempt, so I cannot say why. The rerun exits 0 on both.
6. The guard does not cover a ρ-based query beyond the table; none exists, since every `_lnE` call takes its ρ from `_solve_delta` (grep).
7. A user that relied on the old extrapolation can no longer have it. None of the 15 runs does.

## Commands and exit codes

All from `~/w337/notes/black_universe` (or `~/out337/{ref,instr,new}/notes/black_universe`) with `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/venv/bin/python`. Logs are in the raw folder.

| command | exit |
|---|---|
| `chart_anchor.py check` (54 checks, 36 s) | 0 |
| `chart_anchor.py dump` (main, change) then `compare` | 0, 0, 0 |
| `chart_anchor.py instr_control` on instrumented main | 0 |
| `chart_anchor.py check --only=O1` with `SRC` = main | 0 |
| `chart_anchor.py check --mutate=` guard_off, guard_hi_off, guard_lo_off, guard_tol, chart_short, anchor_off, c0_kappa, p0_wrong | 1 each |
| `chart_anchor.py check --mutate=default_shift`, `compare --mutate=ulp`, `instr_control --mutate=instr_off`, `check --only=O1` on the change | 1 each |
| `chart_anchor.py reruns ... --mutate=rerun_flip`, `caches ... --mutate=cache_ulp` | 1, 1 |
| `chart_anchor.py report base/*.instr.jsonl`, `reruns`, `caches`, `mutations rec r_mut_` | 0 each |
| users' reruns, main and change (see table): all `.rc` | 0, except `eh_area` check 1 on both (T4) |

## Files

In `~/w337/notes/black_universe`: `horizon_sector.py`, `linear.py` (modified), `chart_anchor.py`, `chart_anchor.md`, `chart_anchor_output.txt` (new). Diff of the two modified files: 31 insertions, 5 deletions. In `~/out337/raw/I337-negative-mass-sprite2/`: README (written first), `DESIGN.md`, `rec/`, `base/`, `new/`, `dev/`, `change.diff` and copies of the note and output. Set aside: `~/out337/pre_restart/`.

## Recommended follow-ups

1. Run the 14 remaining `remainder.py` warm items and `late_growth.py` at its finest h on the change, on a machine that can take 3 to 5 hours, so #322 and #279 move from byte equality to a rerun.
2. #339 task 2 (|c| ≪ 0.01) is not touched; the members here stop at c = −0.01. `table_pi_max` is the one place that sizes by κ.
3. `KChartRc` in `static_c1_all.py` can be replaced by `hs.KChart(c, pi_max, rho_c=...)` (B3). Not done; that file was read-only here.
4. Look into the C0 values differing from #310's record across machines (item 1 above).
