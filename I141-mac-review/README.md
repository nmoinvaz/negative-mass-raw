# I141-mac-review: the coordinator's rerun of #141 on the Mac

Issue: https://github.com/nmoinvaz/negative-mass/issues/141. Code: wip/i141-tanh-sizes 44c3c25. Runs compared: `I141-dh610` (1d01c318).

One thread, nice 10, Apple M5 (Accelerate), against dh610 (OpenBLAS):

| run | Mac | dh610 |
|---|---|---|
| planted, sigmaR 8, P 200, 160 panels | PASS, rho 1.000000000000, worst 1.2e-14, 49 s, 0.85 GB | PASS, rho 1, worst 7.1e-15 |
| the same with --mutate=half | FAIL as intended, rho 2, worst 2.3, exit 1 | FAIL, rho 2, worst 2.3 |

The worst level errors differ at roundoff (different LAPACK), both far under the 1e-10 bar. The P = 340 runs (13 GB, 3 h) were not
rerun here.
