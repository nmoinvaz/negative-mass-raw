# I110-rpi5: κ_eff(l) of the phantom star ω = 0.7603, l = 2..40, against κ_c(R, l)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/110

Scripts are in the negative-mass repository, branch `wip/i110-kappa-eff-l`: `phase2/nonradial/kappa_eff.py` (unchanged, the stored
l = 2, 4, 5, 6 outputs), and the new ones in `phase2/ill_posed/` (named in the table below once they exist).
Runs use `OMP_NUM_THREADS=1 nice -n 10 ~/Source/negative-mass-venv314/bin/python -u`, at most 3 processes while choptuik-large-d is idle, 1 otherwise.

## Plan (written before the pilot)

| step | what | pass criterion, fixed now |
|---|---|---|
| pilot | `kappa_eff.py 40`, `/usr/bin/time -v`, stop condition 4 h wall | finishes, or the cause of the failure is found before going on |
| reproduction | the code used for l = 7..40 run on l = 2, 4, 5, 6 | every row of q_int, q_ext, κ_eff, κ_ext, κ_c within 1e-6 relative of the stored CSV (the printed 7 digits); the header line's R, κ_c(R), −(l+1)/R equal as text |
| mutation | q_int sign flipped; g dropped from the map Ψ̂ = (∂ₓ − g)Z | the reproduction fails for each |
| planted | a κ_eff table with a known crossing of 0 and of κ_c | the table script reports the crossing at the planted γ |
| runs | l = 3 and 7..40, 31 γ in [1e-4, 150], ω = 0.7603 | one output and one CSV per l, written as each finishes |

Nothing is stopped because of memory use.

## Files

| path | what |
|---|---|
| `pilot/` | `kappa_eff.py 40` unchanged: output (kappa_eff = nan at all rows), `.err` (overflow warnings, `time -v`: 13:32 wall, 810.8 s user, 222 MB, exit 0), its CSV |
| `jobs.txt`, `launch_I110.sh`, `queue.log`, `done/` | the queue: reproduction, mutations, then l = 3 and 7..40; at most 3 processes, 1 when other work uses more than 100 % CPU |
| `repro/` | `kappa_eff_run.py` at l = 2, 4, 5, 6 (output, CSV, `.err` with the time per gamma and `time -v`) |
| `mut/<name>/` | the five mutations at l = 4, gamma rows 0, 15, 30 |
| `runs/` | l = 3 and 7..40, one output, CSV and `.err` each |
| `run_checks_I110.sh`, `checks_I110_output.txt` | the controls below, run after the repro and mut jobs finished |

## Pilot result

`kappa_eff.py 40` ends with exit 0 after 13:32 but prints `kappa_eff=nan`, `kappa_ext=nan` at every row: the float lambdify of g_x has a degree-88
denominator that overflows at l = 40. About 7 of the 13.5 minutes are the `sp.simplify` identity check. `phase2/ill_posed/kappa_eff_run.py` takes g, g_x, V_Z and
kappa_c(R) from exact rationals (V_Z - g^2 - g_x = 1.2e-64 at l = 40) and has the same q_int, q_ext to the printed digits. A full l takes 4 to 7 minutes.
Rows at l = 40, gamma = 1e-4 and 0.12 at rtol 1e-12 against 1e-10: q_int differs by 4.8e-14 and 4.9e-14 relative, kappa_eff - kappa_c by 2.8e-5 and 1.9e-11.

## Controls (`checks_I110_output.txt`, exit 0)

| control | result |
|---|---|
| reproduction l = 2, 4, 5, 6, 31 rows each, 1e-6 relative, header text equal | PASS, largest deviations q_int 1.0e-9, q_ext 6.1e-12, kappa_eff 4.5e-8, kappa_ext 6.1e-12, kappa_c 1.1e-16 |
| mutation qsign (q_int -> -q_int) | reproduction FAIL, q_int and kappa_eff off by 2.0 relative in 3 of 3 rows |
| mutation nog (G = G_x = 0 in the map) | reproduction FAIL, kappa_eff off by up to 0.33 in 2 of 3 rows |
| mutation qext (q_ext in the map of the interior) | reproduction FAIL, kappa_eff off by 2.0 in 3 of 3 rows |
| mutation wrongnull (the wrong singular vector for the scalar match) | reproduction FAIL, q_int off by 1.2, kappa_eff by 6e2 |
| mutation vz (Regge-Wheeler potential for V_Z) | the run exits 3 at its identity check (V_Z - g^2 - g_x = -3.0e-10); it writes no CSV |
| planted tables P1 (crossings of 0 and kappa_c), P2 (none), P3 (a dip, two of each) | read as planted (crossings to 1e-9 relative, minima to 1e-12) |
| the reader's mutations lininterp, argmax | both fail the planted tables |

The first P3 had the wrong planted crossings of 0 (my derivation, the code was right); the planted truth was corrected before any real table was read.
