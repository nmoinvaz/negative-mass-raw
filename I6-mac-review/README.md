# I6-mac-review: the coordinator's review of #6 (polar stability of compact phantom stars)

Machine: the coordinator's Mac, issue https://github.com/nmoinvaz/negative-mass/issues/6. Under review: branch `wip/i6-compact-polar` at
dacad99 (`phase2/nonradial/compact_polar.{py,md}`, output), raw `I6-mac` at 5b27059.

Criteria, written before any rerun or any run of `ind6.py`:

| tag | what | passes when |
|---|---|---|
| A1 | rerun `compact_polar.py report` in the runner's worktree (RAW = I6-mac) | exit 0, and `compact_polar_output.txt` unchanged in git after it (`git diff --quiet`) |
| A2 | rerun `compact_polar.py dcmp a1.10` with RAW a scratch copy of I6-mac | each D_T8 and D_T10 equals `dcmp_a1.10.json` to 1e-12 relative |
| K1 | `ind6.py scans`: own parse of the six scan CSVs (α₀ = 1.10, 1.20, 1.30; l = 2, 3) | 100 points each, every D < 0, no sign change |
| K2 | `ind6.py kappa`: own parse of the six κ tables | κ_eff − κ_c < 0 at 9 of 31 γ for α₀ = 1.30, l = 2 and at none in the other five; min over all of κ_eff − κ_ext rounds to 4.5e-7 |

Mutations (certain by construction): `scans --mutate=flip` negates one D (one sign change): K1 fails; `kappa --mutate=shift`
subtracts 1e-6 from κ_eff − κ_ext: K2 fails.

Reported: |D| at the largest γ of each scan against the solver's rtol (1e-10), and the note's convergence variants.

## Results

| tag | verdict | number |
|---|---|---|
| A1 | pass | `report` exit 0; `compact_polar_output.txt` unchanged in git |
| A2 | pass | `dcmp a1.10` in a scratch copy: three rows, D_T8 and D_T10 equal to the stored values bit for bit (largest relative difference 0) |
| K1 | pass | six scans, 100 points each, D < 0 throughout, no sign change (`ind6_scans.log`); `flip` fires |
| K2 | pass | κ_eff − κ_c < 0 at 9 of 31 γ for α₀ = 1.30, l = 2 only; min κ_eff − κ_ext 4.47e-7 (`ind6_kappa.log`); `shift` fires |

Reported: |D| at γ = 300 is 3.5e-10 to 1.5e-9, near the solver's rtol of 1e-10 in relative terms only; the scans' signs rest there on
the note's five convergence variants (sign unchanged at 8 γ) and on T8 against T10 (2.6e-10 relative at γ = 100).
