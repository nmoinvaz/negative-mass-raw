# I367-rpi5: axial potential on the compact phantom stars (snapshots, runs, controls)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, aarch64, 8 GB), one process at `nice -n 10`, 1 thread.
Issue: https://github.com/nmoinvaz/negative-mass/issues/367
Code: `phase2/nonradial/axial_compact.py` of nmoinvaz/negative-mass, branch `wip/i367-axial-compact` (base 6009132).
Python 3.14.10, numpy 2.5.4, scipy 1.18.1.

## Criteria, written before any run of record

With B(r) = -6m/r + 8 pi eps V(phi^2) r^2 and LL = l(l+1): V_ax = alpha^2 (LL + B)/r^2 and
ratio = r^2 V_ax / (alpha^2 LL) = 1 + B/LL.

Verdicts per star, l = 2 and 3 (results, not controls):
- bar (the issue's, as written): min ratio >= 1 - 1e-6;
- positivity: min ratio > 0.

Planted truth, through the same evaluation function as the stars:
| id | input | pass |
|---|---|---|
| P1 | eps = -1, vacuum, m = M = -10 and +10, phi = 0, r in [21, 400] | max abs(ratio - (1 - 6M/(r LL))) <= 1e-12; M = -10: bar and positivity pass; M = +10: bar fails, positivity passes |
| P1b | eps = -1, m = 0, phi^2 = s_b (the local maximum of V), r in [1, 200] | min ratio = 1 - 8 pi V(s_b) 200^2/LL to 1e-12 relative; bar fails, positivity fails |
| P2 | the five stars of `axial.py` | the ten lines of `axial_output.txt`, character for character |
| P3 | eps = +1, omega = 0.75 | bar fails at l = 2 and 3, positivity passes |
| P4 | for check G: vacuum M = -10 on a mesh r = 21, 22, ..., 400 plus a mass bump A exp(-((r - 100.5)/0.1)^2), A = 100.5/6, between two nodes | G fires (mesh and dense minima of B differ by > 1e-8) and the dense min B = 60/100.5 - 1 to 1e-9 |

Checks on the 35 stars:
| id | check | pass |
|---|---|---|
| S | the snapshot against its row of `phantom_family.txt` | omega, N, M, max abs(2m/r) each within half a unit of the last printed digit |
| G | minima on the BVP mesh against a grid 10 times denser (100 times in the wall) | min ratio (l = 2, 3) and min B differ by <= 1e-8; the wall-window differences are reported |
| I | added beyond the task: B against (8 pi eps/r) int_0^r (s^3 dV/ds - 3 s^2 kin) ds, which does not use m | max abs difference <= 1e-4 on the dense grid |

Regions, by phi/phi_c: inside > 0.99, wall 0.01 to 0.99, outside < 0.01.
The script exits 1 when any planted case, check or verdict fails. A planted case or check that fails on real data
stops the work until the cause is known.

## Mutations, effects computed before they run

| mutation | changes | must fire | cannot fire |
|---|---|---|---|
| `eps_sign` | sign of 4 pi eps (rho - p_r) in V_ax | P1b; P2 on the 2 eps = +1 lines; I on the 35 stars | the bar and positivity on the 35 stars (B only gains 16 pi V r^2 >= 0); P1; P3; P4; S; the 8 eps = -1 lines of P2 |
| `m_sign` | sign of 6m/r^3 in V_ax | P1; P2 (10 lines); P3; P4; I on the 35 stars; the bar on all 35 (B <= -6 abs(m)/r); positivity at l = 2 on at least the 21 rows alpha_0 >= 2.2 (3 max abs(2m/r) > 6) and at l = 3 on at least the 13 rows alpha_0 >= 3.0 (> 12) | P1b; S |
| `stale` | each row is checked against the next row's snapshot (the last against the first) | S on all 35 | everything else |

## Status

The minima are numerical evidence: a grid does not prove positivity between its points.

## Observed, added after the runs

All planted cases and checks passed, and both verdicts pass on all 35 stars at l = 2 and 3 (numerical evidence). The
run of record is `axial_compact_output.txt` (exit 0), the same file as in `phase2/nonradial/`.

Every control under "must fire" fired, and all three mutations exit 1. One firing was not predicted: G under
`m_sign`, on 34 stars. The flipped sign moves the global minimum off the shared first point r = 1e-3 into the wall,
where the BVP mesh and the dense grid differ by sampling. The same difference is in the unmutated run at the wall dip
(2.6e-9 to 7.7e-5, above 1e-8 on 34 stars); G passes there only because both grids contain the point of the global
minimum. The table above is left as written.

Found on the way, not part of the criteria:
- (R - rs) k of the snapshot's box is below 30 on 34 of 35 (8.75 on the last): `dip/dip_check.txt`.
- max abs(2m/r) at alpha_0 = 4.017906 is sampled on 6000 points; the converged value 7.49896 rounds to 7.4990, not the
  table's 7.4989. Check S therefore depends on R there: `rbox/`.

## Files

| path | holds |
|---|---|
| `pilot/` | snapshots at 1.10 and 1.50, logs, times, their evaluation |
| `stars/` | `run.sh`, the 35 snapshots in `snap/`, follow log, times, exit code |
| `planted.txt` | `axial_compact.py --planted-only` |
| `axial_compact_output.txt`, `eval_time.txt` | the run on the 35 stars |
| `mutations/` | the three mutation logs and exit codes |
| `dip/` | continuous minimization of each dip, box margins |
| `rbox/` | the last star re-solved at larger R; max 2m/r on a fine grid |
| `graph.py`, `data_graphs.py`, `graph.txt`, `axial_dip.svg` | ratio at the wall dip against alpha_0 (`python graph.py`) |

The scripts in `dip/` and `rbox/` run from `phase2/nonradial/` of nmoinvaz/negative-mass, as their docstrings say.
