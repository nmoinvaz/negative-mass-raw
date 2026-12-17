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
