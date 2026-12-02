# I519-mac-review: the second code on #519's predicted floor

Machine: this Mac (the coordinator's review of #519). Issue: https://github.com/nmoinvaz/negative-mass/issues/519. Code: main,
`notes/wormhole_evolution/bh_endstate_second.py` (the second double-null code of `I513-mac-review`), against `bh_phantom_endstate.py` as
run on the laptop in `I519-win` (46842098).

## What it checks, and what it shares

#519's declared prediction passed: at w3 = 0.025, E = −1.2 the escaping rays' least r stays at 0.00526 at rcut 0.005, 0.0025 and 0.00125
(class S, a horizon of that least radius). The second code shares the equations, the data's definition and the classification rule, not
the discretization, data builder, march or zoom. #514 and #515 found its least radius for small holes 3 to 52 % above the first code's, not
converged in zoom depth; so only the class is gated here.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

Runs: second code, w3 = 0.025, C = 0.0716, eps3 = −1, h = 0.00015625, XP = 14, YM = 3, R = 16, 6 levels, rcut 0.005 and 0.0025.

- IC1: `final_class` with cuts (0.005, 0.0025) reads S: the two least radii agree within 5 % and are at least 0.005; or H. E (the least r
  at each cut) fails IC1.
- Reported: the second code's least radius against the first code's 0.00526.
- Mutation: `final_class` on the same two radii with the second one replaced by the cut (0.0025) reads E, so IC1 fails on it.

## Results

(Filled in after the runs.)
