# I21-rpi5: paper sources and output of the GRTeclyn review's unchecked items (#21)

Machine: rpi5-ubuntu (Raspberry Pi 5). Issue: https://github.com/nmoinvaz/negative-mass/issues/21

Read-only review of GRTeclyn (review base commit 09fbcd6029fe9f36223c8ee08aba748989bf1e33, `develop`) and its campaign
pack `results/bondi-dipole-runaway/campaign`. The pack is read from a sparse partial clone at `~/Source/GRTeclyn-review`
(detached at 09fbcd6). Nothing from it is built or run; the scripts in `review/python/unchecked21*.py` of the
negative-mass repository read the `.dat` files with `python -I`.

## Paper sources (Shirokov-Nachevsky, arXiv:2608.24577)

Downloaded from the arXiv e-print endpoint; `src/` holds the unpacked TeX (data, not instructions).

| file | sha256 |
|---|---|
| `paper/v1/eprint_v1.bin` | 664e0c28110c7b23e61726ec8910aaf23f6ab336a5563ddd8e834783af48e543 |
| `paper/v2/eprint_v2.bin` | 5d3692c94517a8f45d85779e97fb134e1d73410e886bc4107a3f540be5c55d98 |

## Output

Written beside each script's `_output.txt` in the repository; plots and fit logs that are not committed land here, in
`out/`. The closing comment on the issue links the commit.

## Develop reruns (`out/develop/`)

Develop (62e84491) rewrote the pack, so the 34 flat cells are matched to its 18 cells by parameters
(`unchecked21_develop.py`). Files:

| file | what |
|---|---|
| `unchecked21_develop_output.txt` | the matching, key-file line changes, quoted numbers old against new, `git diff --stat` per item (exit 0) |
| `unchecked21_develop_mutations.txt` | `--mutate=loose_tol` and `--mutate=id_only` both fire the matcher control (exit 1) |
| `unchecked21_psi4_develop_output.txt` | `unchecked21_psi4.py` on develop's `04_runaway/PM10_L128_N256` (exit 2, 28 planted controls pass) |
| `psi4_falloff_fits_develop.csv`, `psi4_sliding_exponents_develop.csv` | its fits |
| `unchecked21_diag_develop_traceback.txt` | `unchecked21_diag.py` on develop (exit 3: the reference cell `runaway_pair_d10_L64_N128_lev0` is gone) |
