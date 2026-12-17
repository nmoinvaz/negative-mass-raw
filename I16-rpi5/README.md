# I16-rpi5: logs and exit codes of the BS mass-sum checks (#16)

Machine: rpi5-ubuntu (Raspberry Pi 5, nice 10, one process at a time).
Issue: https://github.com/nmoinvaz/negative-mass/issues/16 (why the Bonnor-Swaminarayan mass sum is +m^2/d and the
Phase 3 rigidity condition is -m^2/d).

Checkout: `~/Source/negative-mass-i16`, branch `wip/i16-mass-sum`, scripts in `phase4/radiation/`.

| commit  | what                                                        |
|---------|-------------------------------------------------------------|
| 2051e5f | pass criteria in `mass_sum16.md`, written before any script |
| 404e8ab | `mass_sum16_planted.py` (Curzon, Bach-Weyl, energy bookkeeping) |
| cebcb47 | `mass_sum16_map.py` (exact BS metric, the map, Phase 3 checks)  |
| d273f91 | `literature_notes.md`: what PP and Ivanov contain             |
| 8b947c6 | result section of `mass_sum16.md`, `mass_sum16_map_output.txt` |
| f64d0f5 | dated paragraphs in the Phase 3 and Phase 4 RESULTS.md        |

Files:

- `run_all.sh`: runs every script and mutation from the checkout, one log per run, exit codes in `exit_codes.txt`.
  `ONLY=<script.py> ./run_all.sh` reruns one script.
- `mass_sum16_planted.log`, `mass_sum16_planted_mutate-<name>.log`: planted checks, base and 6 mutations.
- `mass_sum16_map.log`, `mass_sum16_map_mutate-<name>.log`: BS checks, base and 8 mutations.
- `exit_codes.txt`: base runs must be 0, every mutation 1.
