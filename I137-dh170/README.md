# I137-dh170: the certified Type III count along the speed, Le's and Rodal's tanh walls (#137)

Machine: dh170-fedora (x86-64, 8 cores, shared), runner `negative-mass-dh170-i137-me2`. Code: `notes/warp/he_type3_speeds.py` on
`wip/i137-type3-speeds` (the commit of the run is in `logs/commit.txt`), importing `he_type3_count.py` of main unchanged. Issue:
https://github.com/nmoinvaz/negative-mass/issues/137.

## Method (runner, 2026-12-23, before the run of record)

- Design: `notes/warp/he_type3_speeds.md` on the branch (committed before the run). Grids: `GRIDS` in the script, 55 speeds at Le (σ = 8, R_b = 1)
  and 50 at Rodal (σ = 4, R_b = 5), from 0.002 and 0.005 to 1000, finer around the equator end of branch A (v = 7.35585 and 19.9373).
- Controls first, through the same code path (`--checks=...` and `--mutate=NAME`), logs in `controls/`. Then the grids, one process per wall,
  `jsonl/le.jsonl` and `jsonl/rodal.jsonl`, one line per speed as it finishes. Then `--bisect` of each count change to a relative width of 2e-5, then
  `--summary`, then `--checks=bracket` and `--mutate=sigma-1e-3` on the final brackets.
- `pilot/`: the first runs at the speeds nearest the end of A (Le 7.356, 7.36, 7.355, 7.3558; Rodal 19.94) used for the cost projection.
- All runs: `nice -n 19`, `OMP_NUM_THREADS=1`, 50 digits, with a retry at 90 digits for a speed left unresolved by a leaf, a cell or a box.

## Criteria (declared now; the issue's)

- Planted merge family M(μ), μ = ±1e-2, ±1e-6, ±1e-10, ±1e-14: the certified count equals the exact one (4 below, 6 above); at μ = 0 the cover is
  unresolved and a leaf holds z = 1/3. Planted crossing family X(λ), λ = 2/3 ± 3e-2, ±1e-8, ±1e-14: exact counts (3 below, 2 above); at λ = 2/3 a
  box straddles w = 1.
- Paper speeds: count 3 at Le v = 1/2 and at Rodal v = 1; radii against the table of he_type3.md (5e-7) and he_type3_output.txt (1e-11).
- At least 40 speeds per wall, each certified or unresolved with the leaf, cell or box where the cover stopped. Every change of count between two
  certified speeds is bracketed by two certified speeds, relative width at most 2e-5 or the reason it stops. Brackets are compared with 7.35585 (Le)
  and 19.9373 (Rodal), and the other ends (v = 0, v = ∞) are reported as outside the grid.
- The tanh-form check (numerical evidence) agrees with the interval cover at every certified speed; a disagreement stops the run.

## Frozen control targets (`CONTROLS` in the script)

A control fires when at least one target fails. The silent targets are printed.

| control | targets | the mutation |
|---|---|---|
| `sigma-1e-3` | `paper`, `bracket` | σ + 1e-3 at both walls |
| `drop-P-term` | `paper` | the first term of P's table (degree 18) is dropped |
| `drop-P-term-low` | `lemmas`, `paper` | the last term (degree 10) is dropped |
| `no-tail-large` | `lemmas`, `paper`, `planted-merge`, `planted-cross` | the proof on [z_t, ∞) is removed |
| `no-tail-small` | `lemmas`, `paper` | the proof on (0, z_s] is removed |
| `zt-fixed` | `lemmas`, `paper` | z_t is fixed at 40 at every speed |
| `cell-gap` | `paper`, `planted-merge`, `planted-cross` | one leaf is removed from the tiling of g |
| `eps-typo` | `paper` | D = 1 + 2Cε + ε² becomes 1 + Cε + ε² |
| `w-range` | `paper`, `planted-merge`, `planted-cross` | 0 < w < 1 becomes \|w\| < 1e4 |
| `T-off` | `planted-merge`, `planted-cross` | T ≠ 0 is dropped from admissibility |
| `krawczyk-nocorr` | `paper`, `planted-merge`, `planted-cross` | the Krawczyk operator drops its correction term |
| `skip-y` | `planted-merge`, `planted-cross` | the roots of y are not classified |
| `family-nomerge` | `planted-merge` | the double root at μ = 0 becomes a pair 1e-5 apart |
| `family-nocross` | `planted-cross` | the member at w = 1 moves to w = 1 + 3.3e-7 |
| `cls-fixed` | `far` | every root cell is classified at the base precision (added 2026-12-23, see Run history) |

## Run history

- 2026-12-23: controls done (14 mutation controls all fire; baseline paper/lemmas/planted pass). Grids started at code commit 0c5f995 (units nm-i137-grid-Le, nm-i137-grid-Rodal).
- 2026-12-23: the first start of the grids (code 0c5f995, records in pilot/grid0_*) stopped after its first two speeds. Le v=0.002 and
  Rodal v=0.005 were unresolved: the branch-B point of P at z = 2590.1 and z = 1031.3 (r = 161.9 and 128.9, w = 0.9999953 and 0.99997)
  was classified at 50 and 90 digits and needs about z / ln 10 more. Fix: a root cell that ends at z is classified at a raised
  precision (`cls_dps`), the new check `far` (Le v = 1/100 and 1/500) and its mutation control `cls-fixed` were added and fire as
  intended, the paper check gives the same radii as before (3.58e-12 and 3.34e-12). Evidence of the failure and of the fix:
  pilot/far_classify_Le_0.01.txt (dps 50: 87 unresolved boxes after 214 s; dps 235: one box in 1.2 s), pilot/far_scan_Le_0.002.txt (the
  tanh-form P changes sign at z = 2590.1 only). The 14 other controls ran before this change; their targets run on cells that end at
  z <= 43.5 (paper) or on planted problems (no rebuild), where the precision rule changes nothing. The baseline (all checks) is rerun
  at the final code and logged in controls/baseline2.log. The grids are restarted from empty files.

## Results (2026-12-23, code 8478029, `logs/commit.txt`)

- `jsonl/le.jsonl` 56 records (55 grid + 1 bisection: 7.3559) and `jsonl/rodal.jsonl` 51 (50 + 19.9372). All 107 certified at 50 digits, tanh-form check
  agreeing at every one. `logs/le.log`, `logs/rodal.log`, `logs/exits.txt` (grid and bisect of each wall exit 0).
- Count 3 up to v = 7.3558 and 2 from 7.3559 at Le; 3 up to 19.9372 and 2 from 19.9374 at Rodal. Brackets [7.3558, 7.3559] (relative width 1.36e-5)
  and [19.9372, 19.9374] (1.0e-5) contain 7.35585 and 19.9373.
- Controls on the code of record: `controls/baseline2_*.log` (planted-merge, planted-cross, lemmas, paper, far: all pass), `controls/bracket_check.log` (pass),
  `controls/mutate_cls-fixed.log` and `controls/mutate_sigma-1e-3_after.log` (fire; with the brackets file both targets `paper` and `bracket` fail).
  The other 13 mutation controls ran at 0c5f995 (`controls/*.log`, `controls/exits.txt`).
- `pilot/grid0_*`: the first start of the grids (0c5f995), unresolved at Le v = 0.002 and Rodal v = 0.005, kept as the evidence for the precision rule.
- Derived and committed on the branch: `notes/warp/he_type3_speeds_output.txt`, `he_type3_speeds_brackets.json`, `he_type3_speeds.svg`.

