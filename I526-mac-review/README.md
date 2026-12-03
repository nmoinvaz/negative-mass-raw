# I526-mac-review: the coordinator's check of #526's resolution finding, and a θ and h ladder at 10 and 40 v_c

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/526. Code: `notes/warp/zero_modes_sectors.py`
at main 861f872 (its `assemble`, `profile`, `disc` only) and `ladder526.py` in this folder. Data: `I526-win` at 1ad6149d (read only).

## Why

#526's RES failed: with 32 θ intervals instead of 24, s_min of σR = 2, m = ½, −v is lower by 6.4 % at 40 v_c, 2.3 % at 70 and 30 % at 100,
while r_out = 1600 changes it by at most 4.3e-4. Before #98 fits anything, the size of the θ (and radial) discretization error must be
known.

## Criteria (declared by the coordinator before any run of ladder526.py, 2026-12-03)

`python3 ladder526.py` computes s_min (Lanczos, k = 3, random start, and the dense solver where n ≤ 7000) for σR = 2, m = ½, −v at
v/v_c = 10 and 40, at (h, nth) = (0.1, 24), (0.1, 32), (0.1, 48), (0.05, 32).

- RC1 (cross-machine): (0.1, 24) at 40 v_c equals the laptop's 0.120113 (`I526-win/runs100`, sample at 40) within 1e-9, and (0.1, 32)
  at 40 v_c equals the laptop's 0.112414 (`res_nth`) within 1e-9.
- RC2 (mutation): `--mutate=offset` compares RC1 against the stored values plus 1e-8 and must fail.
- Reported, not gated: the ladder's values and differences; whether |s(48) − s(32)| < |s(32) − s(24)| at 40 v_c (a converging θ
  ladder); the h change at nth 32. No statement on the continuum is made from them.

## Run record

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, OMP_NUM_THREADS=4, nice 10. Logs `run1.log`, `mut_offset.log`; values in
`ladder526.json`. Before any run, the `offset` mutation was made to read the plain run's values instead of recomputing them (commit before
run 1); the criteria did not change.

| (h, nth) | n | 10 v_c | 40 v_c |
|---|---|---|---|
| (0.1, 24) | 4784 | 0.221724113 | 0.120112574 |
| (0.1, 32) | 6256 | 0.221704594 | 0.112414253 |
| (0.1, 48) | 9200 | 0.221701792 | 0.111029105 |
| (0.05, 32) | 9316 | 0.221704339 | 0.112411660 |

RC1: 7.7e-13 and 1.9e-12 from the laptop: pass. RC2 (`offset`): fails both, exit 1: fires. Reading: at 40 v_c the θ steps are 7.7e-3 and
1.4e-3 (converging), the h step −2.6e-6; at 10 v_c 2.0e-5 and 2.8e-6, h −2.6e-7. Lanczos equals dense where both ran (n ≤ 7000) to 1.8e-12.
