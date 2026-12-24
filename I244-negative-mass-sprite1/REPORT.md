# Report: #244, an M-AdS wormhole evolved along its growing radial mode

Worktree `~/w244` (main at 449b659; nothing committed, pushed or posted). Machine: negative-mass-sprite1. Raw folder: `~/out244/raw/I244-negative-mass-sprite1/` (the coordinator moves it).
Design saved before the first run of record: `~/out244/DESIGN.md` (01:58:57 UTC, 2026-12-24; the same text is the opening section of the note).

## Answer

**Phase 1 did not pass its gate, so phase 2 (A\*ₕ at second order and the lifetime slope against 1/W) was not run.**

What holds, with a boundary built on #217's kernel (unchanged) at a finite tortoise coordinate (c = 0.5: ρ_b = −6; c = 3: ρ_b = −3; one data ray, boundary line i = j, r and f held at the member's
values, Neumann on r²(φ − φ_m(r)) at the midpoint of the boundary edge):

- The static member stays static to second order on the strip, at c = 0.5 and c = 3 (orders 2.00, errors 2.5e-5 to 5.2e-5 and 1.1e-6 to 2.8e-6 at the finest h).
- A test scalar in pure AdS reflects off the cutoff to 0.19% of the peak against the exact reflection off the same cutoff, and the cutoff error against the true source-free reflection falls by 3.3 and 5.5 per doubling of R_b.
  The order of the reflection is **first (0.99)**, not the second the design asked for.
- At c = 0 (Ellis) the same strip gives the growth rate of the seed 1.18214 against the cutoff problem's 1.18197 (+1.5e-4).
- The cutoff problem (1D, #218's radial equation through the throat arc, Y′ = 0 at ρ_b) is within 2.1e-5 (c = 0.5) and 1.3e-3 (c = 3) of #218's W.
- #218's W at c = 0.5 and 3 and #217's job at c = −1.5, h = 0.01 reproduce with the code unchanged (the second bit for bit).

What does not hold: **the strip does not carry the growing mode at c > 0.** The growth rate of Y at the observer from the truncation seed is 0.757 at c = 0.5 (W_b = 1.710, −55.7%) and a ±1e-6 pulse's linear response is
0.754; at c = 3 the observer's Y grows linearly in t and the one-row map's linear spectrum has no growing eigenvalue (W_b = 5.211). The rate falls with c as 1.182, 1.186, 1.102, 0.983, 0.757 at c = 0, 0.1, 0.2, 0.3, 0.5 against
1.182, 1.264, 1.359, 1.467, 1.710. The perturbation violates the constraint C₋₋ (C₋₋/Y = −0.38 at c = 0.5 from t = 4 on, 0.000 at c = 0, +1e-4 on #217's kernel at c = −1.5), and the violation enters at the wall.
Ten other boundary closures were tried (`runs/variants.log`, and the development record); the ones that keep r or f dynamic and enforce the constraint are unstable (e^{κt}, κ ≈ 6 to 17), the stable ones are the rigid wall in practice. The cause is not found; two readings fit
and are not separated (note, "What disagrees"). #277's exact family reproduces at c = 0.5 to second order, so the kernel, the potential, the throat and the AdS tail are not the suspect.

## Acceptance of the issue, and of the design

| criterion | result |
|---|---|
| The static member stays static to the truncation error with the AdS boundary condition | met for the scheme as built: orders 2.000 to 2.003 over three h at c = 0.5 (t ≤ 3) and c = 3 (t ≤ 0.8). The scheme is a rigid wall and does not carry the growing mode, so this is a property of the wall system |
| A\*ₕ at second order | **not run** (gate not met) |
| The slope equals 1/W within a stated fit error at two resolutions | **not run** (gate); the growth rate of the linear problem is 0.757 against 1.7098 at c = 0.5 |
| A control with the mode's sign flipped does not separate the outcomes | **not run**; as worded it cannot fail (A → −A swaps the outcomes). The design states what it can detect (a sign or offset error in the family or the fate) and its pass rule |
| design R1, R2 (reproductions) | pass (relative 2.6e-11 and 1.3e-12; lo equal to the stored value, relative 0) |
| design W1 (cutoff problem against #218) | pass (2.1e-5, 1.3e-3; Y = 0 control differs by 2.8% and 9.3%) |
| design B1 (static, second order) | pass at both c; mutations `rb_off`, `bc_f_sign` fire all four sub-checks |
| design B2a (scalar reflection in AdS): accuracy / order | pass (0.19% at m = 1024) / **FAIL** (0.99, bar 1.75); mutations `bc_phi_sign`, `bc_dirichlet` fire accuracy, order and B2b |
| design B2b (cutoff error against the true reflection) | pass (3.3, 5.5 per doubling) |
| design B3 (growth rate against W_b, 1.5%) | **FAIL** at c = 0.5 (0.7567 against 1.7098) and c = 3 (0.4603 against 5.2106); the c = 0 control B3c0 passes (added after the design) |
| design LR (linear response, 1.5%) | **FAIL** (0.7541 against 1.7098) |
| design gate for phase 2 (B1, B2a, B2b, B3 at c = 0.5) | **not met** |

The check exits 1, as a validation script should: 14 of 18 checks pass; failing B2a.order, B3 (c = 0.5), B3 (c = 3), LR.

## Commands and exit codes

All from `~/w244/notes/black_universe`, `~/venv/bin/python`, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, at most four processes. Logs in `raw/.../repro`, `runs`, `dev`.

| command | rc | time |
|---|---|---|
| `polar.py mads 0.5 --res=R2 --out=...` (unchanged; W = 1.7097870028547713) | 0 | 158 s |
| `evolve.py job --c=-1.5 --h=0.01 --out=...` (unchanged; lo = −7.041130273137242e-07) | 0 | 99 s |
| `evolve_mads.py check` (the output of record; written in `evolve_mads_output.txt`) | **1** (4 declared-bar failures) | about 7 min |
| `evolve_mads.py check --only=B1 --mutate=rb_off` / `bc_f_sign` | 1 / 1 | 20 s each |
| `evolve_mads.py check --only=B2 --mutate=bc_phi_sign` / `bc_dirichlet` | 1 / 1 | 1 min each |
| `evolve_mads.py variants` | 0 | 4 min |
| `evolve_mads.py spectrum --c=0 --rho_b=-6 --m=384` / `--c=0.1 --rho_b=-6 --m=256` / `--c=0.5 --rho_b=-4 --m=256 --lmax=3` and `4` / `--c=3 --rho_b=-3 --m=256 --lmax=1.2` | 0 each | 1 to 3 min |
| `planted_family.py case --c=0.5 --beta=±0.05 --h=0.02 … 0.0025 --Xp=2.0 --Xm=2.4` (unchanged script) | 0 (8 runs) | 1 s to 20 s |
| development scripts `dev/*.py` (before the design; the logs were printed to the terminal; their numbers are in the note's Sec. D6 and the runs/ logs where reproducible) | | |

Superseded, kept: `runs/check_first.log`, `check_second.log` (earlier runs of the same checks, same verdicts on the common checks), `spectrum_c0.5_m256.log` (a reflecting right end; edge artifact), and a first `spectrum_c3_m256.log`
that stopped at its print statement (rc 1, fixed; the final log is rc 0).

## What failed or disagrees

1. **B3, LR, B4 at c > 0** (above): rate 0.757 / 0.754 against 1.710 at c = 0.5; no growing eigenvalue at c = 3; C₋₋/Y = −0.38. The design listed these checks to see whether the rigid wall matters, and it does. No
   threshold was moved and no check was loosened or dropped.
2. **B2a.order = 0.99** against the declared 1.75 (the design expected it from development). One boundary step on exact nodes has errors falling by 8 per halving of h; the full reflection converges at first order. Cause not found.
3. The declared scheme is a rigid wall: it fixes r and f, and the two null constraints then require ∂_T r₊ = (r/4)(φ₊² − φ₋²) there, which nothing in the interior enforces (derived by hand, in the note). The B4 numbers
   and `runs/cprofile.log` (r·C₋₋ constant along the row, larger at the wall) fit that reading, and a reading in which the code's linear problem at c > 0 differs from #212's equation for another reason also fits (note, (b)).
   Nothing here separates them; B4 is a diagnostic, not a proof.
4. Development numbers in Sec. D6 of the note that were later superseded by the checks of record: the growth rates at c = 0.1, 0.2, 0.3 (1.20, 1.11, 0.99 in development; 1.186, 1.102, 0.983 in B3x, a different window).
5. `evolve.py check` was not run here (#240 found its E0 bar, bit identity, fails on this x86 machine at 2.5e-33). The R2 job (`evolve.job`) is bit-identical to #240's stored value on this machine.

## Recommended follow-ups

1. A stable boundary closure that keeps C₋₋: the wall node solved implicitly with the first interior cells; constraint damping at the wall (a kernel change, as #217 did for the potential); or the boundary at r = ∞ with rescaled variables
   in a new kernel. Acceptance for each, each able to fail: the c = 0 control B3c0 must pass; B3x follows W_b at c = 0.1, 0.2, 0.3, 0.5, 3 to 1.5%; B4 gives C₋₋/Y ≈ 0 as on #217's kernel; B2a at second order; the mutations.
2. Separate the two readings without a wall: a time-domain solver of #212's Y-equation through the throat (a series through ρ = 0) for the same pulse, against the kernel's linear response before the first reflection (t < 2|l_b|), at c = 0.1, 0.5, 3.
3. Find which term of the midpoint rule loses an order in B2a.
4. Only then phase 2 as designed (note, D4): A\*ₕ at three or four h, the slope at two h against 1/W_b and 1/W with the three error bars, the sign-flip control, the √2 `time_unit` mutation, the outcome rule with its planted check,
   and #240's analytic route or the extraction route (the extraction needs the one-ray geometry used here).

## Files

- New: `notes/black_universe/evolve_mads.md` (the note; the design is its opening section), `evolve_mads.py`, `evolve_mads_output.txt`.
- Changed: `notes/black_universe/evolution.md`, one pointer line at the end of "What this does not show". `evolve.py`, `evolve_potential.py`, `dn.py`, `stability.py`, `polar.py`, `planted_family.py` are unchanged.
- Raw folder `I244-negative-mass-sprite1`: README, DESIGN.md, repro/, runs/, dev/.
