# I538-rpi5: s₁'s crossing of the cut Re s = 0 at α₀ = 1.012575 and boxes that straddle the cut (raw output)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB; at most 2 processes, nice 10, shared with another project).
Issue: https://github.com/nmoinvaz/negative-mass/issues/538 (follows #527, main b4c58f8). Branch `wip/i538-crossing`.
Scripts: `phase2/nonradial/compact_polar_cross538.py` (subcommands) and `compact_polar_cross538_winding.py` (winding2.py's text with three blocks replaced
in memory) of that branch. They import #527's `compact_polar_cross527.py` and through it #520's scripts unchanged, and patch module globals of #527's
(`A0`, `ANCH`, `HIST_JSON`, `HIST_ALPHAS`, `W_ALPHAS`, `tag`).

This file was written before any real reading. Done so far: `merge` (`runs/hist538.json`), the code, and `py_compile`. No star at 1.012575 had been built, no
winding evaluation and no root had been run. Every check, its bar and its `--mutate=` are declared here. A failed check is a result to report. No bar or box is
changed after data is seen, and no box is moved after its count is seen.

## Question

#527: s₁ (the l = 2 polar growing zero of the compact phantom star) has Re s = −5.97e-5 at α₀ = 1.0125 and +1.3569e-4 at 1.01265, so it crosses the cut
Re s = 0 in (1.0125, 1.01265). (1) On which side of it is the root at 1.012575? (2) Does a box that straddles the cut and covers |Re s| < 1e-6 count what the
root says? The strips 1e-6 ≤ Re s ≤ 1e-4 (#527) and the localization boxes (Re s ∈ ±[1e-6, 2e-3]) leave |Re s| < 1e-6 uncovered, because the trivial phase factor of
`winding2.py` jumps across Re s = 0 (k₋'s principal sqrt has its cut there for Im s > 1 − w).

## Inputs

`runs/src520/` (`real_track.json`, `refine_track.json`) and `runs/down_s1_I517.json` are I520-rpi5's files; `runs/src527/polish527.json` is I527-rpi5's polished root
at 1.01265. Their sha256 are in `runs/SHA256SUMS_inputs`. `stars520/` is a working copy of I520-rpi5's `stars520/` (the BVP snapshots, same bytes, not committed here) plus the star built here (`stars520/snap/star_a1.012575.npz`, `stars520/mid/a1.012575`, committed).
`runs/hist538.json` holds exactly four roots (the cubic predictor and the planted function use every entry):

| α₀ | s | source |
|---|---|---|
| 1.0128 | +2.1020344280e-4 + 0.3193148515231i | #520 `refine_track.json` |
| 1.01265 | +1.3568958792e-4 + 0.3210888257195i | #527 `polish527.json` |
| 1.0125 | −5.9659026872e-5 + 0.3227485121941i | #520 `refine_track.json` |
| 1.0122 | −8.7513484583e-4 + 0.3258369154755i | #520 `refine_track.json` |

## Layout

```
README.md          this file
scripts/           env538.sh (environment), launch_I538.sh (queue worker), run1.sh (one detached job)
lists/             job lists of the queue worker (name|command)
logs/  done/       one log and one exit status per job (a log is never overwritten)
runs/              history, root and planted-restart records (json)
dev/               development runs (mutation effects, timing)
cache_strad/       per-evaluation caches of the straddling boxes (raw D and the start point of its scalar plane; file winding2raw538_cache_*.pkl)
graph/             plotting script and SVG of the data
```

## Method

1. Star α₀ = 1.012575, built by #512's `ensure_star` (one α_c step down from #527's 1.01265 snapshot). Labels have four, five or six decimals (`tag6`, the fewest that
   reproduce α₀ to 1e-9; the frozen code's `.4f` would build the 1.0126 star).
2. Root: the secant alone (scan off, #527's polish route) from the cubic through the four history roots, then #520's 11 variants (`T.run_variants`, spread bar 1e-8).
   Stated before reading: the cubic start is +5.4093e-5 + 0.3219312i and a quadratic through 1.0125, 1.01265, 1.0128 gives Re s = +5.31e-5, so I expect Re s > 0
   (bracket (1.0125, 1.012575)) and a start miss of order 3e-5. This is a hypothesis, not a bar. Fallback if P1 or P4 fails: the first moment of box W (`stradcheck`
   passed on it) as `real --start=RE,IM`, as #527 did (that moment is biased by about 1e-4, so it is a start only).
3. Straddling boxes, counted by `compact_polar_cross538_winding.py` (winding2.py on #520's projected ray D). The trivial phase factor uses k₋ **continued** through the cut:
   k₋ = −(principal sqrt) for Re s < 0, so the factor is continuous across Re s = 0; the ray D itself is continuous there (#520 followed s₁ through the cut at 1.0125 to 1.0119).
   The cache holds the raw D with the start point R_s of its scalar plane (`P.Rs_fixed`, read right after the D call), so the factor mutation runs on one cache.
   `--mutate=principal` keeps the principal branch. No scan is used in the real reading, so #527's PR1 to PR5 (planted restart with the scan) are not run: the real route has no scan.

## Boxes (fixed here)

Im s ∈ [0.3185, 0.3235] in every box (the range of #527's localization boxes; the lowest edge is 0.0047 above the branch height 1 − w = 0.3138). The Re s edges are asymmetric
so that Re s = 0 falls at t = 13/23 (N, dev) or 26/41 (W, K) of the top and bottom edges, never on a point of the step grid. The planted zero is at (x0 + w/4, y1 − h/4).

| key | α₀ | Re s ∈ | planted zero | expected count | why |
|---|---|---|---|---|---|
| dev | 1.0119 | [−2.0e-6, +2.6e-6] | (−8.5e-7, 0.32225) | 0 | development: no zero known in it; s₁ is at −2.29e-3 + 0.32873i |
| K1 | 1.01265 | [−1.5e-4, +2.6e-4] | (−4.75e-5, 0.32225) | 1 | known root +1.3569e-4 + 0.32108883i (#527), right of the cut |
| K2 | 1.0125 | [−1.5e-4, +2.6e-4] | (−4.75e-5, 0.32225) | 1 | known root −5.9659e-5 + 0.32274851i (#520), left of the cut |
| N | 1.012575 | [−2.0e-6, +2.6e-6] | (−8.5e-7, 0.32225) | 1 iff the root lies in it | covers \|Re s\| < 1e-6 |
| W | 1.012575 | [−1.5e-4, +2.6e-4] | (−4.75e-5, 0.32225) | 1 iff the root lies in it | holds the predicted root |

Each box runs plain, `--mutate=misplant`, `--mutate=reverse` (dev also `--mutate=principal`) on one cache (`$R538/cache_strad`), under `timeout 14400` (7200 for the principal run;
rc 124: given up and recorded). A count is quoted only if its L1 passes. The expected count of dev, K1, K2 is a hypothesis fixed here; a different count is a result.
Order: star, dev (and its principal run), K1 and K2 pass L0 to L3 → only then the root (`real`) and N, W.

## Checks, bars, mutations

| id | check | bar | `--mutate=` |
|---|---|---|---|
| S0 | w of the new star equals the cubic through w at 1.0128, 1.01265, 1.0125, 1.0122 | 1e-6 | `star --mutate=star_label` |
| S0b | α_c of the snapshot equals 1.012575 | 1e-9 | `star --mutate=star_label` |
| PN1 | planted restart without the scan (start 3e-5 + 1e-5 i off p): root recovered, converged, bars | \|s − p\| ≤ 1e-9 | `plant --noscan --mutate=start_other` |
| PN2 | sign of Re s right (Re p = +3e-5 and −3e-5) | exact | `plant --noscan --mutate=plant_sign --recheck=` |
| PN3 | star identity (α_c and w against the snapshot) | #6's | |
| PN4 | root inside the box that supplied the start (2 offsets around p) | box | `plant --noscan --mutate=box_off --recheck=` |
| L0 | w in the box log's tag equals the snapshot's w | 1e-8 | `stradcheck --mutate=wrong_w` |
| L1 | `check3`: plain rc 0, integer count (0.05), planted difference 1; misplant rc 1, difference 0, same count; reverse rc 1, difference −1, count of opposite sign | 0.05 | `stradcheck --mutate=need2` |
| L2 | largest accepted phase step of the plain run (continuity of D times the factor along the contour) | 0.45 rad | `stradcheck --mutate=principal_log` (L2b on the plain log) |
| L2b | (dev) the `principal` run breaks the box: rc 1, or a count more than 0.05 from the plain one, or a phase step above 0.45 | | `stradcheck --mutate=principal_log` |
| L3 | the count is the expected one (table above) | exact | `stradcheck --mutate=exp_off` |
| P1 | root converged with the bars | \|D\| ≤ 1e-8, last step ≤ 1e-10 | |
| P3 | star identity of the root | #6's | |
| P4 | root within 2e-4 of the cubic start | 2e-4 | `real --mutate=start_far` |
| F7 | the 11 variants agree and are live | spread ≤ 1e-8, each variant root meets the root bars | `real --mutate=variant_noop` |
| R1 | development run at 1.0125 (start = stored root + (3e-5, 1e-5)): the root equals the stored one | 1e-8 | `real --mutate=ref_off` |

Acceptance of the issue, as declared there: (A) the planted control in the straddling box passes before any real reading (L1 of dev, K1, K2); (B) the root at 1.012575 has variant
spread ≤ 1e-8, and the sign of Re s is reported with the bracket it leaves ((1.0125, 1.012575) if Re s > 0, else (1.012575, 1.01265)); (C) N's count is reported with its planted difference,
and W's, each against the root (L3). The old θ = 0 D is not used (X1 of #527 is not repeated unless time allows). The continued-sheet reading to α_c = 1.0095759485 is not part of this
declaration.

Mutation effects are computed in development runs first (`dev/`, `logs/dev_*`), before the real boxes are read.

Development runs of the root checks (not part of the acceptance; their roots are reported as development data): `real_dev_a1.0125` (start = stored root + (3e-5, 1e-5): R1; mutations
`ref_off`, `variant_noop` in `dev/`) and `real_dev_a1.0126` (a star not in the history, cubic start: P4; mutation `start_far`). They run before the real root so that every mutation's effect is
known before the real reading; the `real` mutations are then not rerun on the real root except where noted in the closing table.

## Results (added after the runs; the declarations above are unchanged)

Output of record: `phase2/nonradial/compact_polar_cross538_output.txt` of branch `wip/i538-crossing`, made by `bash scripts/record538.sh` from this folder
(every number below is in it; `graph/graph_cross538.py` prints the plotted numbers). The note with proposed text is `compact_polar_cross538.md` beside it.
29 jobs in `queue.log`, each with a log in `logs/` and an exit status in `done/`; the mutation runs exit 1 by design. `final` (sign, bracket, `stradcheck` of N and W)
was run in the foreground: `logs/final538.log`, no `done/` file.

| quantity | value |
|---|---|
| s1 at α₀ = 1.012575 | +5.470688369409e-05 + 0.321930809859412i, \|D\| 7.6e-16, 6 evaluations, 49 s |
| spread over the 11 variants | 1.40e-10 (bar 1e-8); class growing |
| \|s − cubic start\| | 7.31e-7 (bar 2e-4) |
| development root at 1.0126 | +8.530665262e-05 + 0.321653035791i, spread 1.31e-10 |
| bracket of the crossing | (1.0125, 1.012575) |
| box N, Re s ∈ [−2.0e-6, 2.6e-6] | count 0, planted difference +1; root outside |
| box W, Re s ∈ [−1.5e-4, 2.6e-4] | count 1, planted difference +1; root inside |
| K1, K2, dev | counts 1, 1, 0 as declared, each difference +1 |

Verdicts: S0, S0b, PN1 to PN4, L0 to L3, L2b, P1, P3, P4, F7, R1 pass on every box and root they cover; every `--mutate=` fires (effects in the output of record).
Acceptance A, B, C met. No declared check failed.

Reported, not fixed:

- **Stated expectation missed.** The Method section expected a start miss of order 3e-5. It was 7.31e-7 at 1.012575 and 6.35e-7 at 1.0126. It was a hypothesis, not a bar.
- **The principal-branch factor breaks the straddling box** (dev box: count −1, phase step 2.93 rad, against count 0 and 0.33 rad with k₋ continued).
- **N does not contain the root** (Re s = +5.47e-5), so its count of 0 says only that no zero is in |Re s| < 1e-6 at this α₀. The zero is in N only near α₀ ≈ 1.012536 to
  1.012539 (estimators of the graph table: linear 1.0125391, Lagrange 1.0125363; #527's line 1.012546). A star there is not part of this task.
- **Graph not viewed.** `graph/cross538.svg` parses as XML; no browser renders on rpi5 (headless Firefox: "Couldn't open video device"), so label collisions are unchecked.
- **Not run:** the continued-sheet zero from 1.0100 to α_c = 1.0095759485 (the issue's optional part).
- **Logs modified after the first commit:** `logs/real_dev_a1.0125_m_ref_off.log` and `logs/real_dev_a1.0126.log` were still being written when an earlier commit of this folder was made; the later commit holds the finished logs.
