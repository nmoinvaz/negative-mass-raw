# I515-mac-review: the second code on #515's narrowest strong pulse

Machine: this Mac (the coordinator's review of #515). Issue: https://github.com/nmoinvaz/negative-mass/issues/515. Code: main,
`notes/wormhole_evolution/bh_endstate_second.py` (the second double-null code of `I513-mac-review`, now with `--w3`), against
`bh_phantom_endstate.py` as run on the laptop in `I515-win` (e35e2f58).

## What it checks, and what it shares

#515 reads its strongest narrow pulse (w3 = 0.05, C = 0.143, E = −2.40) as S: no slope of a horizon shows, but the escaping rays' least r
stays at 0.0213 at rcut 0.02, 0.01 and 0.005, so a horizon that small survives. The second code integrates a different first-order system
with its own data builder, march and zoom (see `I513-mac-review`); it shares the equations, the data's definition and the classification
rule. #514 found its r_min 3 to 15 % above the first code's for small holes.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

Runs: second code, w3 = 0.05, C = 0.143, eps3 = −1, h = 0.0003125, XP = 14, YM = 3, R = 16, 6 levels, rcut 0.02, 0.01 and 0.005.

- IC1: the second code's final class by `final_class` of `bh_phantom_endstate.py` (H, E, S or U) equals the first code's, S.
- IC2: its r_min at rcut 0.02 is within 20 % of the first code's 0.02126 (h = 0.00015625).
- Mutation: comparing against twice the first code's r_min makes IC2 fail.

## Results

Runs 2026-12-02 on the Mac, code main (see `logs/code_commit.txt`), `runs/`, readings in `logs/check.txt`.

- **IC1 passes**: the second code reads U at rcut 0.02 (b = 0.006, crash x+ 5.53, 5.57, 5.59 over the last levels) and its escaping
  rays' least r is 0.03232 at rcut 0.02, 0.01 and 0.005, so the final class is S, as the first code's.
- **IC2 fails**: r_min 0.0323 against the first code's 0.0213 (+52 %, bar 20 %). The second code's r_min is not converged in zoom depth
  here (0.0289, 0.0302, 0.0323 at levels 4 to 6), as #514 found for small holes; #516 is that question.
- The mutation (twice the first code's r_min) also fails IC2, which shows nothing since IC2 fails without it; IC1 does not use the
  reference.
