# I47-rpi5: raw output of the boost-rotating CSS search (normal plus ghost pair)

Machine: rpi5-ubuntu (Raspberry Pi 5). Issue: https://github.com/nmoinvaz/negative-mass/issues/47

Code: `notes/lorentzian_css/` on branch `wip/i47-o11-css` of nmoinvaz/negative-mass (design `o11_css.md`, committed
before any run as e2460b8; results in its section 12). CLD sources copied from choptuik-large-d a69777e.
Each file below was written by the command named in `o11_css.md` (sections 9 to 12), run from `notes/lorentzian_css`.

| Files | What |
| --- | --- |
| `controls_equations*.log` | `o11_equations.py` and its three mutations |
| `controls_lateral_selftest.log`, `controls_lateral_mutations.log` | `o11_lateral.py` selftest (11 controls) and the five mutations |
| `controls_pert_selftest_first.log`, `controls_pert_selftest_mutate_pert_nu.log` | `o11_pert.py` selftest (PH2, PF2 fail as declared) and its mutation |
| `diag_pf2_flat.log`, `check_ph3.log`, `check_ph4_cld_unchanged.log`, `check_pf3.log`, `check_ph5.log` | the PH2 / PF2 diagnoses and PH5 (20.0000 at both radii) |
| `pilot_D4.*` | the hardest-case pilot |
| `map_D4.*` | stage 1: one shot per grid point (nu x P, both signs) |
| `search_D4.*`, `accept_D4.*`, `accept2_D4.*`, `analysis_D4.txt` | pass 1: 389 Newton starts, acceptance before and after the polish |
| `search2_D4*.{jsonl,log}`, `accept_pass2_D4.*`, `analysis2_D4.txt` | pass 2: 3898 starts, acceptance of the 57 converged ends |
| `pa_he_D4*.log` | planted acceptance check on the HE kappa = 0 solution, and with a 1e-4 shift (fails as intended) |
| `pa2_base_D4.log`, `pa2[a-d]_*_D4.log` | PA2: the S5 to S8 tests made to fail by a mutation or a planted point |

`analysis_D4.txt` was made with `accept_D4.jsonl`, and `analysis2_D4.txt` with `accept_pass2_D4.jsonl` (the commands are in
`o11_css.md` section 12).
