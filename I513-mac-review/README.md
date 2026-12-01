# I513-mac-review: an independent check of #513's horizon reading with a second double-null code

Machine: this Mac (the coordinator's review of #513). Issue: https://github.com/nmoinvaz/negative-mass/issues/513. Code: main, the
coordinator's `notes/wormhole_evolution/bh_endstate_second.py` (the check) against `bh_phantom_endstate.py` (under test) as run on the
laptop in `I513-win`.

## What is independent

`bh_endstate_second.py` generalizes #245's second code (`sh02_second_code.py`) to three scalar fields of either sign. It integrates the
first-order system (r, f, r_+, r_-, f_+, f_-, phi_k, phi_k,+, phi_k,-) by two trapezoid routes per node, where the code under test
(dn.py's kernel through settled_mass.row_step2) updates (r, f, phi_k) by a second-order diamond. It builds family G's data itself from
the definition (static Ellis r = sqrt(1 + l^2), phi = sqrt2 arctan l, Gaussian pulses, f = 0 on the rays, r and the transverse
derivatives by RK4 from the throat corner) and has its own march, excision (r < rcut, a non-finite value, or a dead W or E) and zoom
(boxes of 4R + 4 rows, 16x finer in x- per level, the left ray integrated to the box's nodes).

Shared, and so not checked by this: the field equations (derive.py Part B, read as equations); the definition of the data; #40's p*_h
(one number, through throat_locus); the ray classes ESC/TRAP/CRASH and the classification rule (`readings` and `classify` of the code under
test are applied to the second code's rays); numpy/numba.

## Criteria (declared by the coordinator before the record runs, 2026-12-01)

Record runs: second code at h = 0.000625, XP = 14, YM = 3, rcut 0.02, R = 16, 6 levels, for C = 0; phantom C = 0.15, 0.2, 0.3; normal
C = 0.2. Compared with `I513-win/runs/hA_*_rc0.02.json` (the code under test at the same h).

- IC0: `bh_endstate_second.py planted` passes (PL1 the static Ellis wormhole held at second order; PL2 the ++ and -- constraints, which
  the scheme does not enforce, converge at second order on family G's three-field data outside the hole), and `--mutate=normal_sign`
  makes PL2 fail.
- IC1: the class (H, E or U) of each run equals the code under test's.
- IC2: where H, r_min (the escaping rays' least r at the deepest level) agrees within 2 %.
- IC3: the boundary x_c agrees within 2h = 0.00125.
- IC4: at the level-0 rays within 0.01 below the boundary, the least r of each ray agrees within 2e-3.
- IC5: at the level-0 rays that crash in both codes within 0.01 above the boundary, the crash x+ agrees within 0.05.

Found while writing the check, before the record runs (development at h = 0.02 to 0.0025, scratch only): PL1's first bar (1e-5 at
h = 0.01) failed at 1.44e-4 with the order kept (ratio 3.97), because the static wormhole is unstable; it is now 2e-4. PL2's first box
[0.5, 4.5]^2 reached the collapsing core; it is now x+ in [0.5, 7], x- in [0.2, 1.8]. The zoom's boxes were first R + 4 rows and lost the
boundary at level 3 (each box has its own discrete horizon, here shifted by about 0.4 of the previous level's row); they are now 4R + 4.
At h = 0.0025 (development) the second code reads C = 0.2 as a horizon: crash x+ 5.8, 6.1, 7.9, 8.1, 9.2 over levels 0 to 4, then alive
at XP = 10; least r 0.172.

## Results

(Filled in after the record runs.)
