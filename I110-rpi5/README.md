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
