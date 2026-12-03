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

(Filled in after the runs.)
