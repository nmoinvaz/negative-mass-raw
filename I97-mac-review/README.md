# I97-mac-review: the coordinator's independent check of #97's certified s_min scans

Machine: the coordinator's Mac (Apple M-series, macOS). Issue: https://github.com/nmoinvaz/negative-mass/issues/97.
Data: `I97-win` at 81d150fc (read only). Code: `ind97.py` in this folder; it imports `assemble`, `profile` and `disc` from
`notes/warp/zero_modes_sectors.py` (main 36cbf61 or later) to build the matrices, and nothing else from it.

## What is shared and what is not

Shared with the run: the B-spline subspace, the matrices C and G̃ and the profile (the assembly). Not shared: the reading of
the stored rows, the certificate test, the solver path (numpy's `eigvalsh`, LAPACK syevd, against the run's ARPACK Lanczos
and scipy's `eigvalsh` with a subset, syevr), the points between samples, and the machine (arm64 against the laptop's x86-64).

## Criteria (declared by the coordinator before any run of ind97.py, 2026-12-02)

    python3 ind97.py --raw=<raw root>                    (exit 0 when K1-K3 pass)
    python3 ind97.py --raw=<raw root> --mutate=step      (must fail K1)
    python3 ind97.py --raw=<raw root> --mutate=lip20     (must fail K2)
    python3 ind97.py --raw=<raw root> --mutate=offset    (must fail K3)

- K1 (own parse of the 12 `runs/scan_*.json`): every scan starts at v = 0 and ends at v/v_c = 40; every stored s exceeds
  10⁻³; every step satisfies (t₁ − t₀) v_c ≤ (s₀ − 10⁻³)/L (1e-12 relative slack); each scan's least s equals its
  `smin_min`. `step` lengthens one step of σR = 2, m = ½, −v by 1 % beyond its cone.
- K2 (between samples, σR = 2, m = ½, −v, the scan with the least s): at 8 points v′, four inside the first ten steps and
  four inside later steps (numpy seed 7, uniform within the step), the dense s(v′) satisfies
  s(v′) ≥ s(v_k) − L (v′ − v_k) − 1e-12 for the sample v_k that opens the step, and s(v′) > 10⁻³. `lip20` uses L/20 in
  that bound and must fail it at one point or more.
- K3 (cross-machine): the dense s at v/v_c = 40 equals the stored value within 1e-9 for σR = 2, m = ½, −v (0.120113…)
  and σR = 4, m = ½, −v (0.145838…). `offset` compares against the stored value plus 1e-8 and must fail.

## Run record

2026-12-02, the coordinator's Mac, `~/Source/negative-mass/.venv` (Python 3.14), OMP_NUM_THREADS=2, nice 10, main f6d2319's
`zero_modes_sectors.py` for the assembly (unchanged from 36cbf61 there). Logs: `run1.log`, `mut_step.log`, `mut_lip20.log`,
`mut_offset.log`. ind97.py was not changed between runs.

| run | K1 | K2 | K3 | exit |
|---|---|---|---|---|
| run 1 | pass | pass, 8 of 8 points (least s(v′) − bound 0.0445) | pass: diff −5.1e-13 (σR 2), −6.9e-14 (σR 4) | 0 |
| `step` | **fail**, the lengthened step at v/v_c 3.2715 | pass | pass | 1 |
| `lip20` | pass | **fail** at v/v_c 3.6207 and 3.9385 | pass | 1 |
| `offset` | pass | pass | **fail**, diff −1.0e-8 at both | 1 |

Every check passes on the data, and each mutation fails exactly its declared check.
