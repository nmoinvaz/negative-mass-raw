# I35-mac-review: the coordinator's review of #35 (the 1/n expansion of the test field fixes no ghost-sector rate)

Machine: the coordinator's Mac, issue https://github.com/nmoinvaz/negative-mass/issues/35. Under review: branch
`wip/i35-parity-test-field` at ba0b615 (`notes/wormhole_next/parity_test_field.{py,sh,md,log}`), raw `I35-mac` at 25a4a20b, CLD
read only from `~/Source/negative-mass-i34-cld` at 82e991a0.

Criteria, written before any rerun:

| tag | what | passes when |
|---|---|---|
| B1 | `parity_test_field.sh` from the branch, into this folder: run_o2, run_o3, ctl_planted, ctl_dc, ctl_cubic34, ctl_mux, ctl_taunox | the script's own comparison of each run's failed set with the declared one passes (exit 0), and each run's log equals the stored `*_run01.log` of I35-mac after removing its timing fields (`[n.n s]`, `seconds`) |
| B2 | a reading of the note's induction (steps 1 and 2) against the equations it states | every parity claim follows; any gap is named |
| B3 | the CLD discrepancy (`expand_pert.py` lines 128–129 against `largeD_expand.py` line 92) read in the clone at 82e991a0 | the two lines differ in the sign of `rhs / x` as the note says |

B1's mutation is the runs themselves: five of the seven declare failed criteria, and `parity_test_field.sh` exits 1 if a failed set
differs from the declared one.

## Results

| tag | verdict | number |
|---|---|---|
| B1 | pass | `parity_test_field.sh` exit 0: run_o2, run_o3, ctl_planted exit 0 with no failed criterion; ctl_dc (C3, C5), ctl_cubic34 (C5), ctl_mux (C1, C2, C3, C5), ctl_taunox (C1 to C5) exit 1 with their declared sets (`B1_sh.log`). Each log equals the stored one after its timing field is removed (seven of seven). |
| B2 | pass | Step 1: the numerator's three terms are in x²E for S̃ ∈ x²E, D̃ ∈ xE, and 1/(c(1 − ε)(1 + B)) is a series in ε over E. Step 2: x²S̃_x, x∂τS̃ ∈ x³E; cBD̃ ∈ x³E; (x∂ₓ − 1) kills xK̃ and maps x^{2m+1} to 2m x^{2m+1}; so R̃ₖ ∈ x³E and D̃ₖ = x∫R̃ₖx⁻² + xK̃ₖ is odd from x³. One point the note leaves implicit: [cBD̃]ₖ₊₁ needs D̃ only to order k − 1 because B₁ = 0 (the B equation at order 1 is (1)B₁ = 0); the code (`B.a[k+1]`, `cBD.a[k + 1]`) relies on the same. No gap. |
| B3 | pass | `expand_pert.py` lines 128–129 integrate `rhs.a / x`, `rhs.b / x`; `largeD_expand.py` line 92 integrates `-rhs / x` (clone at 82e991a0). CLD fixed it in 01e45764 (its #1113, reported by this project). |
