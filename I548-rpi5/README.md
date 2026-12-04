# I548-rpi5: the grid's last 58 starts, c03 and c04 on a third L, and #6's solver from them (alpha_0 = 1.30, l = 3)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/548
Code: branch `wip/i548-candidates` of negative-mass (base a1cdae0), `phase2/nonradial/indep_ell3_548*`; run from the worktree
`~/Source/negative-mass-i548` only. Status word for everything below: *numerical evidence*.

This README is written before any run of record. Development runs are in `dev/` and are listed at the end; they set no bar.

## Question

#547 found two points of #501's solver, c03 = +3.053873e-08 + 0.387769600 i (23 starts) and c04 = +2.424469e-09 + 0.512637132 i
(15 starts), that pass its N rule at alpha_0 = 1.30 and whose sign of Re s is unresolved. Are they zeros that keep their place on
a third L, is the sign of Re s resolved, does #6's solver find them, and do the 58 starts that #547's compute cap left out
(rows Im s 0.78625 to 0.99625) add others?

## Steps

| step | what | solver | raw folders |
|---|---|---|---|
| 1 | `IM_ROWS[103..131]` of #547's declared grid, 29 rows x 2 columns (Re s 0.0025, 0.0075), 58 starts, (L, N) = (50, 451), `true1`, snapshot star, double, raw. The grid is not changed. A new distinct end point gets #547's two confirmation runs (N rule) | #501's, via `indep_ell3_544.py` unchanged | `logs/a`, `logs/b` |
| 2 | c03 and c04 at (40, 361), (50, 451), (60, 631) with #544's recipe, both tails (yukawa, `true1`) at L = 40 and 60, plus the own star at (60, 631) | #501's | `logs/c` |
| 3 | #6's solver (`polar_solver.PolarProblem`, `compact_polar.py` star, `polish_zero.py`'s secant) from c03 and c04, with both known zeros as controls | #6's | `ref6/` (own scripts, own logs) |

Steps 1 and 2 import none of the forbidden #6 scripts (`indep_ell3_544_imports.py`, check I, as #547). Step 3 imports #6's code
by design and is kept in `indep_ell3_548_ref6.py` and `ref6/`. What step 3 shares with #501's side: the star (the snapshot
`I6-mac/stars/snap/star_a1.3000.npz` for #501; `compact_polar.make_star("a1.30", 1e-10)` for #6, which is #6's own star with
w = 0.43282712109766, R = 72.4307), and nothing else. Step 3 is therefore a check of the equations and the discretization on the
same star, not of the star.

## Definitions

* **Start strings.** A start of step 2 and 3 is the mean of #547's cluster (`I547-rpi5/data/clusters.json`), written with 13 digits:
  c03 = `3.053872822979e-08+3.877696002731e-01j`, c04 = `2.424469434673e-09+5.126371315003e-01j`.
* **Cell** (#544): (ell, L, N, background, tail). Converged: last |ds| < 1e-9 within 30 steps; near: within 5e-3 of the start.
* **"(60, 631)".** The issue writes N = 631 at L = 60. #544's N are 9 L + 1 and 12 L + 1 (541 and 721 at L = 60); 631 is the N
  that #544 used at L = 70. I run (60, 631) as written, a third resolution at L = 60, and report #547's (60, 541) beside it.
  (40, 361) is 9 L + 1.
* **Reference values from #501's side.** s(40) = (40, 361, `true1`, snapshot); s(50) = (50, 451, `true1`, snapshot), run here from the
  same start string as the others; s(60) = (60, 631, `true1`, snapshot).
* **B_STAB** = 9.768e-09 (= 10 x max S of #544 at L = 50, 60), CLUSTER = 1e-7, MOVE = 1e-4, KBAR = 1e-8: #547's, unchanged.
* **Replicate set of SIGN, S(60).** The four cells of one candidate at L = 60: (541, `true1`, snapshot) from #547's `c60_<id>`
  log, and (631, `true1`, snapshot), (631, yukawa, snapshot), (631, `true1`, own star `I533-rpi5/data/real/own130.npz`). S(60) is the
  largest pairwise distance between their ends. The axes are N, tail and background, one each, as in #544; the own star is in
  the set because #544's background term dominated its S (5e-10 to 1e-9). I also print S without the own star as information;
  SIGN is on S(60) with it. L is not an axis of S: at L = 40 the box moves the known zeros by 2.4e-7 and 4.9e-8 (#544), which
  is not a replicate.
* **Ladder of step 3.** rtol in {1e-8, 1e-10} x matching radius rm in {default (51.686, #6's phi < 1e-9 rule), 60, 70}: six
  secants per start. rm >= default keeps the vacuum exterior exact. polish_zero.py's ladder is rtol only; the rm axis is #541's.
  The secant is `polish_zero.py`'s line for line: x0 = start, x1 = start + 1e-4, at most 40 steps, `--tol` 1e-12, converged when the
  last step is below 1e-10. Spread of Re s = max - min over the six cells; the verdict is growing or damped only when |Re s|
  exceeds 10 x the spread, else *sign not resolved*. An error bar here is a spread over solver choices, not an enclosure.
* **Counted zero** (step 1): #547's N rule: stable from (50, 451) to (60, 541) within B_STAB, and moving under `ell`
  (not converged, or ending more than MOVE away).

## Checks

Every check has a `--mutate=` that must make it fail, run by `indep_ell3_548_record.sh` on the real logs and on planted logs
(`indep_ell3_548_record_planted.py`, expectations written in the script before its first run).

| id | step | claim | bar | `--mutate=` (fails the check) |
|---|---|---|---|---|
| GRID | 1 | each of the 264 declared starts has one CELL line (206 in `I547-rpi5/logs/a`, 58 in `logs/a` here), none undeclared | 0 missing, 0 undeclared | `grid_drop` |
| K, SZ, NK | 1 | #547's K, SZ and NK on the whole grid: each known zero found from a start > 1e-3 away (>= 2 starts), N rule counts both | as #547 | `k_shift`, `n_L40`, `n_noell` |
| N | 1 | every new distinct end point from the 58 starts (single linkage 1e-7, joined to #547's clusters when within 1e-7 of its mean) gets `c60_*` and `cell_*` and is classified by the N rule | a report, and the confirmation runs exist | `n_noell` |
| Z | 2 | each candidate: max(\|s(40) - s(50)\|, \|s(60) - s(50)\|) <= B_STAB, all three cells converged | 9.768e-09 | `z_shift` (s(60) + 1e-6) |
| Z60 | 2 | \|s(60) - s(50)\| <= B_STAB (the N rule's comparison) | 9.768e-09 | `z_shift` |
| ZK | 2 | the same Z on #544's known-zero cells (40, 361), (50, 451), (60, 541): information | none | none |
| SIGN | 2 | per candidate: all four cells of S(60) converged, Re s of the (631, `true1`) cell > 10 x S(60), and Re s > 0 in all four | 10 S(60) | `sign_neg` (Re s of the cells negated) |
| X | 3 | per candidate: the ladder cell (rtol 1e-10, rm default) converges, to within 1e-8 of s(60) | 1e-8 | `x_ell` (l = 4: must not converge within 1e-8) |
| XK | 3 | positive control of X: the same code from #544's (60, 541) cell of each known zero ends within 1e-8 of #6's value (`S6` of `indep_ell3_544_record.py`), and `x_ell` does not | 1e-8 | `x_ell` |
| XP | 3 | planted, no solver: the same secant on D = (s - p)(1 + 0.3 s), p = 2.4e-09 + 0.5126 i, ends within 1e-10 of p with verdict *growing*; Re p = -2.4e-09 gives *damped*; Re p = 1e-16 gives *sign not resolved* | 1e-10 | `--plant-shift` (the planted zero moved 1e-6 after the expectation is fixed) |
| XS | 3 | the verdict of #6's solver per candidate (information, with the spread) and its agreement with SIGN: a *disagreement* is two resolved verdicts of opposite sign | report | none |
| I | 1, 2 | imports of the scripts of steps 1 and 2 free of the forbidden #6 scripts | 0 | two planted imports exit 1 |

If a control (XK, XP, ZK's known-zero reading) does not behave as written, work on the candidates stops until the cause is
known; no bar is changed after seeing data. A failed check is a result and goes in the closing comment.

Z as the issue states it is predicted to fail at L = 40 for both candidates: #544's L = 40 cells of the known zeros moved
2.44e-07 and 4.91e-08 from their L = 50 cells, and ZK prints that. If Z fails the candidates are reported as moving; Z60 is then the
comparison that carries the N rule, and I say so. Neither bar is changed.

## Predictions (before the runs)

| quantity | prediction | probability |
|---|---|---|
| step 1 compute | 58 starts at about 95 s each (#547): 5500 s; longest start under 450 s | 80 % |
| step 1, converged ends | 20 to 30 of 58 (#547: 91 of 206) | 70 % |
| step 1, new distinct end points | 1 to 3; none counts under the N rule | 65 % |
| GRID | passes if all 29 row jobs finish under the cap | 90 % |
| step 2 cells | all 12 converge (near their start) | 85 % |
| Z (as the issue states it) | fails for both candidates, at L = 40 (shift 1e-8 to 1e-6) | 85 % |
| Z60 | passes for both | 70 % |
| SIGN | c03 resolved, Re s > 0; c04 not resolved (10 S(60) about 6e-9 against Re s 2.4e-09) | 65 % |
| X, c03 | #6's solver converges within 1e-8 of c03 | 60 % |
| X, c04 | #6's solver converges within 1e-8 of c04 | 50 % |
| XK, XP | pass | 90 % |
| XS | no disagreement of sign | 85 % |

## Runs, order, limits

* Detached with `systemd-run --user --unit=nm-i548-<name> --property=Nice=10`, one BLAS thread, at most 2 processes; the second
  lane starts when the 1 minute load is below 4. Nothing is stopped for memory. choptuik-large-d's processes are not touched.
* `scripts/run_job.sh <logdir> <tag> <script> <args>` never overwrites a log; first line `# <UTC> <commit> <script> <args>`, last line
  `exit N`. `scripts/run_stage.sh` takes lines `dir|tag|script|args` and writes `<dir>/<tag> exit N` to `logs/exits.txt`
  (step 3: `ref6/logs/exits.txt`). The cap gate sums the per-start `[Ns]` times of `logs/`, `ref6/logs/` and `dev/`.
* **Compute stop: 21600 s (6 h) of those times for the whole task.** No job starts after it; I report what I have.
* **Pilot**: row 131 (Im s 0.99625), the hardest case, first, `TMO=3600`. Stop condition: if either start takes more than 450 s
  (twice #547's longest, 222 s), I stop lane 1, post it and re-plan before the other 28 rows.
* Lane 1: row 131, rows 103 to 130 (stage A). Lane 2: stage C (step 2, 12 jobs), then step 3 (controls, then candidates, then
  mutations, `ref6/`), then the confirmations of new end points of stage A (stage N).
* Step 3 route B (contingent): if route A (the ladder above) does not end within 1e-8 of a candidate, I run #6's own `needle`
  polish (`compact_polar_dilute512.py needle --start`, scan and fit, then #366's secant) from it, with `F.WIN_IM` raised to 0.55
  because #512's window rule min(0.5, 0.88 (1 - w)) = 0.5 would end every secant at c04 (Im s 0.5126) as outside; its `L3-box`
  check (Im s in (0.005, 0.3)) does not apply to c03 and c04 and is ignored. X is then reported with the route named.
* No replicate runs beyond the cells above and the confirmations of new end points.

## What is not claimed

* A zero of this star's problem is not shown by #501's solver alone, nor by two solvers on one star; the star is shared at the snapshot.
* The grid does not prove there are no other zeros: basins are not mapped, 56 % of #547's starts did not converge.
* The sign of a zero whose Re s is within 10 spreads of zero is not resolved. The spreads are spreads over the declared choices.
* c05, c06 and c07 are out of scope.

## Development runs (no bar set by them)

* `dev/dev_ref6_up.log`: the `polish_zero.py` secant of `indep_ell3_548_ref6.py`, `--trace`, rtol 1e-8, from 1.3609e-06 + 0.25871114 i (2.7e-9
  from #6's upper zero), traced to see the iterates. The second point (+1e-4) lands on the plateau around the zero, the iterates wander
  (|D| about 7.8e-3 for 30 evaluations), and it still converges: 36 evaluations, 74 s, to 1.360884926695e-06 + 0.2587111372968 i, 5e-12 from #6's value.
  So route A is not hopeless at a needle zero. Written after this run: route B above is contingent on it failing.

## Route B: declared after route A's result, before the first route B run

Route A (the ladder of `indep_ell3_548_ref6.py`) is read: the known-zero controls pass (kn_lo and kn_up, 6 of 6 cells each converged,
primary cell 5.1e-14 and 1.8e-12 from #6's value, gate KN ok), and the secant from each candidate does not converge in any of its 6
cells (40 steps, ends 8.5e-05 to 8.8e-05 from c03 and 1.0e-04 to 2.3e-04 from c04, |D| 4.7e-03 to 7.7e-02 and 2.4e-03 to 9.0e-03).
X as registered (the ladder cell, 1e-8) therefore **fails for both candidates** and stays failed; the `RESULT` line's verdict
(c03 *growing*, c04 *sign not resolved*) is computed from cells that did not converge and is not read as a sign. The README's
contingency applies: route B runs, and its result is reported next to X with the route named, under new ids.
The secant steps from each start by 1e-4, a hundred times the width of the needle (1e-6, #512), which is not a statement that
#6's D has no zero near a candidate.

Code: `indep_ell3_548_needle.py` (commit c0988f2) runs #512's `cmd_needle` unchanged (scan and fit, #366's secant, and the 8 variants on
a converged root) on the same a1.3000 snapshot as step 3 (a copy in `needle/stars/snap`, sha256 compared on start), with
`F.WIN_IM` = 0.55 in place of #512's 0.499 on this star. Jobs `jobs_B.txt`, logs `ref6/logs/n/`, JSON `needle/out/`.

| id | claim | bar | `--mutate=` (fails the check) |
|---|---|---|---|
| XB | per candidate: the needle run ends `converged` (|D| <= 1e-8, last step <= 1e-10, #512's bars) within 1e-8 of #501's s(60, 631) | 1e-8 | `xb_ell` (the l = 4 run at c04 read in place of c04's) |
| XBK | positive control: the needle run from #544's (60, 541) cell of the upper zero (`kn_up`) ends within 1e-8 of #6's upper zero | 1e-8 | `xbk_ell` (the l = 4 run read in place of `kn_up`) |
| XBP | planted, no star: #512's saturating D (`--cone`) at c03 and at c04 is recovered | 1e-9 (#512's BAR_PLANT) | `xbp_shift` (the zero moved 1e-6 after the expectation is fixed, `plant_c04_shift`, read in place of `plant_c04`) |
| XBW | the window is what lets the secant reach c04: the planted cone at c04 with `--wim 0.5` does **not** converge, its status is `window` | status `window` | `xbw_on` (the 0.55 run `plant_c04` read in place of `plant_c04_wim05`) |
| XBS | information: the verdict of the 9 values (root and 8 variants), growing or damped only if |Re s| > 10 x the spread of Re s over them, and its agreement with SIGN (opposite resolved signs are a disagreement) | report | none |

The gates `NP` (XBP, XBW and the shifted plant behave) and `NK` (XBK) run in `scripts/chain5.sh` before the candidates; a failed gate
stops route B and is reported. The real-star `ell` run is made at c04 only (cost). `L3-box` of `cmd_needle` (Im s in (0.005, 0.3)) is
for the upper zero, fails at c03 (Im s 0.388) and c04 by construction, and is not used. The 8 variants are #512's own and run
unchanged. Compute: a needle run on the real star cost 693 s to 841 s of scan in #512, so I expect 900 to 1300 s for each of kn_up, c03,
c04 and the `ell` run.

| quantity | prediction | probability |
|---|---|---|
| XBK, XBP, XBW | pass | 85 % |
| XB, c03 | the needle ends converged within 1e-8 of c03 | 40 % |
| XB, c04 | the needle ends converged within 1e-8 of c04 | 30 % |
| XBS, if XB holds for both | c03 resolved growing, c04 not resolved | 55 % |

### After route B's result (gates passed, runs of record read; no bar changed)

Gates NP and NK passed as declared (`logs` of `ref6/logs/n/`). Read: XBK, XBP, XBW pass; XB passes for c03 (the needle ends 5.6e-10 from
#501's s(60, 631), `|D|` 8.0e-10, last step 9.9e-15) and fails for c04 (no root: the secant ends at `|D|` 3.2e-3, last step 4.9e-7, on the
plateau, 4.2e-7 from the start). Of the two predictions c03 (40 %) came true and c04 (30 %) did not.

One mutation was added after the result, `xb_ell3` (the l = 4 run `x_ell_c04` read in place of c03's run): `xb_ell` targets c04, where XB
fails without it on the real data, so it shows nothing there; it is still shown on the planted logs. `xb_ell3` fires on a check that
passes on the real data. No bar, no check text and no declared mutation was changed.

Three of #512's own checks in the `cmd_needle` list are printed and not part of XB: `L3-box` (above), `NP-fit` (every round's linear model
nearer than its grid point: it fails whenever the start is already within a grid step of the root, as it does for `kn_up`, ratio 200 in
round 1, and for c03, 388) and `L3-variants` (each variant root meets `|D|` 1e-8 and last step 1e-10: at c03 4 of 8 variant roots miss the
`|D|` bar, at 1.3e-8 to 2.1e-8, while all 8 agree in s to 2.2e-14). XBS reads the 9 values as declared and says how many variants miss.
