# I568-rpi5 report: box_n4 and the energy mutations that can fail

Issue: https://github.com/nmoinvaz/negative-mass/issues/568. Code: branch `wip/i568-mutations` at `36a2076` (code `8ce0bc3` box_n4, `8d9aae6` E job, `36a2076` note `mut568.md`).
Declared checks, bars and predictions: README.md (written before every run of record; amendments 1 and 2 are dated before the runs they govern). Compute counted by
`scripts/compute_used.py`: 0.32 h of the 3 h cap, 25 jobs. Every log is kept (`logs/`, `done/`, `queue.log`).

## Result

Every prediction of the README was met. Two staging events are in the amendments: the wall-clock field in the byte comparison (amendment 1) and the `CP_SNAP`
of BN2 (amendment 2, no code ran).

| id | claim | result |
|---|---|---|
| A0 | nominal outputs unchanged by the edits | **met**: 21 runs, `compare_nominal.py` 75 files, 0 differ (`nominal/compare.txt`); `box_dump.out` `cmp`-identical; exit codes equal; selftest of the comparison reports both planted changes |
| A1 | `box_n4` fires at c03 1.1344, 1.2000, U0 | **met**: R4 FAILS, max step 1.107, 1.534, 1.570 (bar 1.047); nominal R4 passes at each (0.785, 1.040, 0.887) |
| A2 | `box_n4` fires in S2 | **met**: S2 24 of 120 (nominal 120 of 120) in `compact_polar_upper552.py`, `chain559.py`, `thresh565.py`, exit 1 each |
| A3 | BN1 equals #565's `box_n4` record | **met**: 0 fields differ (wall-clock `seconds` ignored) |
| A4 | noBW fires E1, Ecut3 fires SETTLED, each with the other passing | **met** at c03 1.1281: noBW ratio 0.2500, E1 FAILS, SETTLED ok (9.1e-4); Ecut3 spread 0.1096, SETTLED FAILS, E1 ok (ratio 1.0295) |
| A5 | `mut568_energy.py` nominal exit 0, first line equal | **met**: exit 0, E1 ratio 1.0000, spread 9.1e-4; first line of `chain559_energy.py`'s output equal (wall clock masked) |
| A6 | drop_H0F refused; fires E1 at three low-sigma modes | **met**: exit 3; E1 FAILS ratio 2.0952 (130l2n1), 1.1273 (130l3n1), 1.0622 (110l2n1), nominal ok at 1.0023, 1.0070, 1.0079 |
| A7 | the five older E mutations still exit 1 | **met**: swapab, csign fail E0 only; c2, noH0p, noi fail E0 and E1 |

### box_n4 (BN)

| anchor | record | nominal max step | box_coarse (old) | box_n4 max step | exit |
|---|---|---|---|---|---|
| c03 1.1344 | `runs/star_c03_1.1344__m_box_n4.json` | 0.785 | silent (0.785) | 1.107 | 1 |
| 1.2000 | `runs/star_1.2000__m_box_n4.json` | 1.040 | fired (1.498, #551) | 1.534 | 1 |
| U0 1.0771 | `runs/star_1.0771__m_box_n4.json` | 0.887 | fired (1.568, #558) | 1.570 | 1 |

The 1.2000 record carries the nominal 1e-12 box (`--tols=1e-10` mutates one tolerance); its R4 failure is the 1e-10 box. `runs/box_dump_with_box_n4.out`
(analytic D, 12 more lines than the nominal dump): box_n4 raises the max step above pi/3 at six of six zeros in #552's box and at five of six in #551's; it stays at 0.245 in #551's wide box at Re p = 3e-7.
So `box_n4` fires only where four nodes are too few; a mutation cannot fail on a box that four nodes resolve, and that is not a gap of the check.

### Exit codes at c03 1.1281 (`exit_table.txt`)

| run | exit | check that fired | other checks |
|---|---|---|---|
| nominal | 0 | | E1 ratio 1.0000, spread 9.1e-4 |
| swapab | 1 | E0 | |
| c2 | 1 | E0 | E1 fails (ratio 0.2505) |
| noH0p | 1 | E0 | E1 fails (46.9) |
| noi | 1 | E0 | E1 fails (389.9) |
| csign | 1 | E0 | |
| drop_H0F | 3 | refused (retired) | |
| Ecut3 | 1 | SETTLED (0.1096 > 0.10) | E1 ok (1.0295) |
| noBW | 1 | E1 (0.2500) | SETTLED ok |

Reference, `chain559_energy.py` (no bars, the E job of #565, `nominal/before`): nominal 0, swapab 1, c2 1, noH0p 1, noi 1, csign 1, drop_H0F 0, Ecut3 0, noBW 0.

### Not met, or limits

* **Ecut3 is silent at c03 1.1344** at #557's bar 0.10 (spread 0.0994, margin 0.6 %); it fires at 1.1281 by 10 % and at U1 (0.1533). It passes the bar of record and reads FAIL against 0.01.
  A bar of 0.01 would fire at all three and no nominal spread of the 13 stored stars exceeds 9.1e-4. The 0.01 is a proposal for #567 (`mut568_energy.py --settled=0.01`), not a bar of record:
  it would be chosen after seeing those numbers (README D3).
* **drop_H0F is retired from the star E job**, not made to fire there: at a star its ratio is 1.0003 and the cross term 5e-4 of E, inside every check. It fires G1 (I557, bar 1e-4: 0.107, 0.527,
  1.002; stored `I557-rpi5/gate/`, not rerun) and E1 at the three low-sigma modes (run here).
* The summaries (`chain559_summary.py`, `gzero558_summary.py`) and `thresh565_lists.py` are not edited: they keep their own E0/E1 columns and their `BOX_MUT` list, which does not name `box_n4`.
  `thresh565_boxn4.py` stays as #565's record script; `thresh565.py parts --mutate=box_n4` is now the same run.
* The bars of E1 (0.05) and SETTLED (0.10) are the #558 and #557 bars; the I565 E records, which show where each mutation lands, were read before the README was written (README, D3).

## For #567

Use `mut568_energy.py --key=<star> [--mutate=...]` as the E job (exit 0 / 1 / 2 crash / 3 refused); `--e1=off` at a star where C-S is not resolved. The three box mutation commands of
`lists/A.txt` and `lists/C.txt` are the template for `box_n4` at a new anchor.

## Files

| path | content |
|---|---|
| `README.md` | checks, bars, predictions, amendments |
| `lists/{A,B,C}.txt`, `scripts/` | job lists, launcher, `nominal.sh`, `compare_nominal.py`, `exit_table.py`, `compute_used.py`, `env568.sh` |
| `nominal/before`, `nominal/after`, `nominal/compare.txt`, `nominal/diff_raw_before_after.txt` | A0 |
| `runs/` | `star_*__m_box_n4.json`, `synth_*__m_box_n4.json`, `E_c03_*`, `E_real_*`, `box_dump_with_box_n4.out`, staged inputs |
| `logs/`, `done/`, `queue.log` | every job |
| `dev/nominal_before_try1_missing_keys` | the staging crash of the first baseline |
| `inputs/`, `hist/`, `stars*` (links to I551, I558, I565) | read-only inputs with `SHA256SUMS_originals` |
