# I513-win: what a phantom pulse leaves of a black hole, by zooming on its escape boundary (#513)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/513. Code: main cc92c3f or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i513`. Thresholds
p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_phantom_endstate.py analyze --raw=<this folder>`).

## The setup

The black hole and the pulses are #508's (`I508-win`): family G at D = 4 collapses (A = 0.95 p*_h at #40's h = 0.01, B = 0.3), and a third
field carries a Gaussian of amplitude C at x+ = 5.5, width 0.4: a ghost (eps3 = −1, the phantom pulse) or a normal field (eps3 = +1).
#508's reader lost the apparent horizon after a phantom pulse with C ≥ 0.15; its correction (main 8497c96) traced that to the frozen
excision edge, not to the solution.

Here each outgoing ray x− = const is read whole. It is ESC (alive at x+ = 14 with r_+ > 0), TRAP (alive and r_+ ≤ 0) or CRASH (r < rcut on
it or in its past before x+ = 14; T = the x+ where it dies). Six boxes, each 16× finer in x− only, zoom on the boundary between the last ESC
ray and the first non-ESC ray, down to a gap of h/16⁶. A horizon makes the crash time diverge at the boundary, T = a − b ln(x− − x_c), and
the escaping rays' least r tends to the event horizon's least radius r_min (where r_+ = 0, so M = r_min/2 there). A singularity seen from
outside makes T finite at the boundary.

## What runs

| lane | steps |
|---|---|
| 0 | `planted`; h = 0.000625: C = 0, the phantom scan, the normal controls (19 runs, rcut 0.02); rcut 0.01 at C = 0, 0.15, 0.2, 0.3, 0.5 phantom; the planted mutations `hm_coarse`, `row_off`, `cls_flip` (each expected to exit 1) |
| 1 | h = 0.0003125: the same 19 runs |
| 2 | h = 0.00015625: C = 0, phantom 0.15, 0.2, 0.3, 0.5, normal 0.2 |

Phantom scan: C = 0.10, 0.12, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.20, 0.22, 0.25, 0.30, 0.35, 0.40, 0.50. Normal controls: C = 0.15,
0.20, 0.30. On the Mac a run takes 6 s (h = 0.000625), 30 s (0.0003125) and about 2 min (0.00015625); memory is small (the march keeps two
rows). Cap 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-01)

The class of a run (`classify` in the driver): **H** (a horizon remains) if the deepest level's first non-ESC ray is TRAP, or if the log fit
of T over ≥ 10 CRASH rays of levels ≥ 1 spanning ≥ 5 in −ln d has b ≥ 0.02 with its near half (smaller d) keeping b_near ≥ 0.02 and
b_near ≥ 0.5 b_far; **E** (no horizon: the boundary rays see r → small at finite x+) if b_near ≤ 0.005 and the last three levels' T agree
within 0.05; **U** otherwise.

- PL: `planted` exits 0: exact Schwarzschild (horizon x− = 2, radius 0.6, b = 1/kp = 0.5) through the same march and zoom; PL1 the boundary
  converges to x− = 2 at first order (|x_c − 2| ≤ 0.01 h at h = 0.0025, ratio ≥ 1.6 from h = 0.005), PL2 the escaping rays' least r is 0.6
  within 2e-4, PL3 b within 2 % of 0.5, PL4 the rule reads a synthetic horizon H, a synthetic finite endpoint E and planted Schwarzschild H.
  Each of `mut_hm_coarse`, `mut_row_off`, `mut_cls_flip` exits 1.
- CTL: C = 0 is H at every h with r_min ≥ 0.9.
- NRM: each normal control is H at every h with r_min ≥ r_min(C = 0) − 0.01.
- CONV: for each (C, sign), the class is the same at consecutive h, and where H, r_min agrees within 2 %.
- RCUT: the rcut 0.01 runs have the class and r_min (within 2 %) of the rcut 0.02 run.
- Reported, not gated: the class over C at h = 0.0003125, r_min(C) and the x+ where it is reached, b, b_far, b_near, the crash times per
  level, the Misner–Sharp mass at x+ = 14 per ray. If some phantom C reads E at the two finest h, the coordinator files a bisection to
  bracket the C where the horizon first goes to 0.01 (#513's last criterion); if every phantom C reads H, that criterion does not apply and
  the result is that no C ≤ 0.5 removes the horizon.
- Analysis mutation: `analyze --mutate=rmin_scale` (the finer h's r_min × 1.05) makes CONV fail.

Found while writing the driver, before any run of record, and reported here rather than fixed:
- PL1 was first a fixed bar of 2e-5 at h = 0.005 and failed (x_c − 2 = −2.72e-5): the discrete horizon is offset at first order in h
  (−2.72e-5, −1.49e-5, −7.7e-6 at h = 0.005, 0.0025, 0.00125), not second. PL1 became the convergence check above.
- PL3's b is 1.6 % above 1/kp at all three h (0.5087, 0.5080, 0.5082), so it is not a discretization error; cause open. b is used here
  only to tell a horizon (b > 0) from none (b ≈ 0), not as 1/κ.
- Development runs on the Mac (h = 0.000625, scratch only): C = 0 H, r_min 0.9936; phantom C = 0.15 H (TRAP at depth), r_min 0.4111;
  C = 0.2 H, b = 0.144, r_min 0.1241; C = 0.3 H, b = 0.034 (b_near 0.040), r_min 0.0716; normal C = 0.2 H, r_min 1.000.

Prior work: Hayward & Koyama 2004 (PRD 70, 101502) turn a Schwarzschild hole into a wormhole with impulsive phantom null dust; see
`notes/bh_to_wormhole.md`. The runner reports numbers only.

## Run history

(The runner fills this in.)
