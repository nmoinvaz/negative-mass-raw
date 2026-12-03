# I536-mac-review: the coordinator's cross-machine recheck of two #536 points that #98 will use

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/536. Code: main f886859
(`zero_modes_sectors.py points`, unchanged). Data: `I536-win` at 5ac601d8 (read only).

## Criteria (declared by the coordinator before any run, 2026-12-03)

- RC1: `points --sigma=2 --m=0.5 --sign=-1 --nth=64 --at=70` on the Mac equals the laptop's `p_s2_m0.5_e-1_nth64.json` at 70 v_c within 1e-9.
- RC2: `points --sigma=4 --m=0.5 --sign=-1 --nth=48 --at=20` equals the laptop's `p_s4_m0.5_e-1_nth48.json` at 20 v_c within 1e-9.
- RC3 (mutation): RC1 with `--mutate=offset` differs from the laptop's value by more than 1e-9.

## Run record

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, OMP_NUM_THREADS=4. Logs `rc1.log` to `rc3.log`, values `rc1.json` to `rc3.json`.

| check | Mac | laptop | result |
|---|---|---|---|
| RC1, σR 2, nth 64, 70 v_c | 0.083563150232 | 0.083563150223 | 9.0e-12: pass |
| RC2, σR 4, nth 48, 20 v_c | 0.187110672772 | 0.187110672772 | 1.4e-13: pass |
| RC3, RC1 with `offset` | 0.083563160232 | 0.083563150223 | 1.0e-8: fires |
