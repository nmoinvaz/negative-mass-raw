# I286-win: the end of family G's stall in B at four h (D = 4), #266's stall scan on the laptop

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), worktree
`C:\Users\nathan\Source\negative-mass-i286` on `wip/i286-stall-end` (4a31934; scripts by the coordinator). Issue:
https://github.com/nmoinvaz/negative-mass/issues/286, part 2 (the bracket of the stall's end). Part 1 (B = 0.15, 0.155 through the chain
with a larger dxp) is not in this folder.

## Method (coordinator, 2026-11-28, before any run here)

- `settled_mass_b_stall_jobs.py` runs #266's `settled_mass_b.py stallscan --h=H --B=B` unchanged, one (h, B) per group: p*ₕ bisected
  to hi − lo ≤ 1e-12 in (0.02, 0.1), then the lifetimes T at p*ₕ ∓ 1e-6 and ∓ 1e-8 (X = 28). Output
  `runs/stallscan_B<B>_h<H>/stallscan_h<H>.json`, with log, err and rc beside it. Lanes as I285-win (`run_lanes.ps1`, `keepawake.ps1`).
- Mac pilot: the group (h = 0.02, B = 0.155) reproduces #266's stored row (p*ₕ, hi − lo, the four T, both gains) bit for bit, 13 s.
- Stage 1 (`jobs.txt`, 23 groups): h = 0.0025 at B = 0.150 … 0.170 in steps of 0.005; and 0.001 grids inside #266's brackets with their
  ends: h = 0.005 and 0.02 over 0.155 … 0.160, h = 0.01 over 0.160 … 0.165. Stage 2 (0.001 inside h = 0.0025's coarse bracket) is
  added after stage 1, as `jobs2.txt`.

## Criteria (declared now)

- A (B, h) is a **stall** when both gains T(∓1e-8) − T(∓1e-6) are ≥ 2.0, **prompt** when both are < 2.0, and **mixed** otherwise
  (reported). #266: a stall gains 4.4 to 5.8, a prompt threshold 0.00 to 0.04.
- B_c(h) is bracketed to 1e-3 when the grid has a stall at B and a prompt at B + 0.001 with no mixed point and no stall above a prompt.
- Control: at the B values #266 also ran (h = 0.005, 0.02: 0.155, 0.160; h = 0.01: 0.160, 0.165), the classification equals #266's (Mac).
  The p*ₕ and T values may differ from the Mac's in the last digits (I285-win A1); only the classification is compared.
- Mutation: the threshold 2.0 replaced by 6.0 makes every point prompt, so no bracket exists (computed from #266's gains, all ≤ 5.76).
- The trend in h is read from the four brackets; nothing is extrapolated to h → 0.
