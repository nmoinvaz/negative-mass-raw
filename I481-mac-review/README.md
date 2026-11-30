# I481-mac-review: the coordinator's review of #481 (G's last trapped stretch at h = 0.005 on X = 60)

Machine: MacBook Air M5 (the coordinator's). Issue: https://github.com/nmoinvaz/negative-mass/issues/481. Branch `wip/i481-x60-h005` at 32a20e5,
raw `I481-dh610` at eb03b612.

## Rerun (from the stored records)

`settled_mass_prompt_x60h005.py analyze` and `detail` as the note's Commands say: every PASS/FAIL line and verdict equal to the output of record;
numbers equal to 1e-9 relative except one planted residual at the 1e-15 level (PX4). `detail` identical apart from timings.

## Independent check (criteria declared before it ran, 2026-11-30)

`settled_mass_prompt_x60h005_ind.py` (main), plain Python, no numpy and none of #396's or #481's code: it reads `I481-dh610/series/*.jsonl`,
applies the README's inclusion rule (label RC or LTd, `end` = dead, d ≥ max(2 bracket widths, 1e-13), d ≤ 1e-2, ≥ 5 columns), and computes
n, d_lo, S1 = (max − min)/mean of M_max over d ≤ 1e3 d_lo, M_gap = that mean, and κ₆, rrel₆ from the least-squares line M = c + κ ln d over
d ≤ 1e6 d_lo (rrel₆ = rms of the residuals / mean M).
- IND: n, d_lo, S1, M_gap, κ₆ and rrel₆ equal the output of record's table rows (as printed, to its digits) at B = 0.175 and 0.2.
- LOGV: S1 > 0.05 (not LIMIT), κ₆ < 0 (M rises toward the edge, so not POWER) and rrel₆ ≤ 0.03, so LOG, at both B.
- Mutation `floor_off` (the 1e-13 floor dropped): IND fails (n changes).
What it shares with the run: the stored M_max and labels (from #381's reader on dh610) and the declared definitions; not the code.
