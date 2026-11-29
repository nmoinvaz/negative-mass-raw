# I428-rpi5: result of the run of record

Script `notes/warp/conical_closure_eta0_ind2.py` at e79bab1 (sha256 63e8a5d6…6856), run_02: exit 0, 23 of 23 checks pass
(261 s), 30 of 30 controls fire exactly the declared checks, wall 2 h 10 min 08 s, peak 134 MiB, stderr empty. Stdout:
`logs/run_02.log`. The criteria in README.md were committed before run_01 and run_02 and did not change after.

| acceptance item | verdict |
|---|---|
| 1. own recursion through the needed orders plus two more | met: F(0) = ±1 through a₁₂ (needs a₃ for O₋, a₅ for O₊ per #349), even through a₁₄ (a₆, a₁₀) |
| 2. planted case first, same path | met: `plant_jets`, `plant_pair`, run_01 9 of 9 |
| 3. F(0) = ±1 against #349's printed series, exact | met: five g for F(0) = 1, three for F(0) = −1, g a symbol in ℚ(g), mirror |
| 4. even solution against #349's printed series, exact | met: O₊ η⁶…η¹⁰, O₋ η²…η¹⁰, h η⁴…η¹⁶, S₁₁ η⁻²…η¹⁰ |
| 5. jets mutation that fires, one control per check | met: 30 controls, every check in at least one declared set |

Discrepancy, reported and not fixed: #349's note and output (and the issue) give m = 5 (F(0) = ±1) and m = 10 (even) as the
order of F at which the leading coefficient of O₊ is first known and final. Here it is known and final from m = 3 and
m = 6 (`truncation`); the coefficient is equal at #349's m. #349's code was not read, so the cause is undecided.

`dev/check_note_numbers.py` checks that the numbers quoted in the note occur in `logs/run_02.log`;
`dev/make_note_tables.py` writes the check table of the note from the script's `MUTATIONS` table.
