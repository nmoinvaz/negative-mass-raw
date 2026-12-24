# Report, #243: polar ℓ = 1 and ℓ = 2 modes of the M-AdS wormholes

## Answer

- **ℓ = 1 has one growing real mode at every c from 0.03 to 10** (W = 0.0203 … 13.894 per b, e-folding time 49.4 … 0.072 b; none in [0.01, 24] for c ≤ 0.01, where the root is below 0.01: W/c = 0.675 at
  c = 0.03). **ℓ = 2 has none for c ≤ 5 and two at c = 10** (W = 1.0495 and 10.572); supplementary R1 members: none at c = 6, two at c = 7, 8, 9. *Numerical evidence*, real W only.
- The gravitational Dirichlet condition was derived (*checked symbolically*, `polar_mads.py derive`, E1–E6): ℓ = 2 keeps 2 of the 4 solutions at the AdS end (K → const and the 1/r scalar term are removed);
  ℓ = 1 has no graviton source and keeps 2 of 3 (the scalar-source solution is removed; the gauge solution of #218 is kept and satisfies the condition identically). Conditional on reading Dirichlet as
  "sources fixed up to boundary diffeomorphisms and Weyl rescaling, scalar in the standard quantization".
- **The issue's first criterion is not met as posed**: the complex roots of the M-AdS determinant do not approach #218's Ellis polar quasinormal modes (|D| at the Ellis mode is 0.184 at ℓ = 2 and 0.301 at ℓ = 1,
  independent of c for 1e-4 ≤ c ≤ 1e-3). What holds is a real-W limit (added after the failure, rule declared before it ran): |D| of the new code approaches #218's Ellis determinant linearly in c.
  The cause is a hypothesis (the AdS end reflects), not tested.
- Counts at two resolutions agree (24 of 24; roots to 4.7e-9). A control changes the count (`L_sign`: 0 → 12 at ℓ = 2, c = 0.5). Several declared tolerances are not met (below).

## Acceptance criteria

| criterion | result |
|---|---|
| The limit c → 0⁺ reproduces #218's Ellis polar QNMs (P2, P3) | **Not met as posed.** #218's P2 and P3 reproduce with `polar.py` unchanged (`planted`, exit 0). The M-AdS determinant has no root near the Ellis mode: `limit 2` and `limit 1` exit 1 (L1–L3 fail at c = 1e-4, 3e-4, 1e-3), `limitdiag` shows \|D(ω_E)\| = 0.184, 0.301 for c = 1e-4 … 1e-3. Real-W limit L5 passes (8.5e-5 at ℓ = 2, 2.3e-4 at ℓ = 1 at c = 1e-4; a factor 10 below c = 1e-3). |
| The counts at two resolutions agree | **Met for counts and roots**: n equal at 24 of 24 members, roots to 4.7e-9, every counted root stable under two other start seeds (\|D\| ≤ 5.1e-14). **The declared 1e-6 on \|D\| at the probes is not met** at W = 0.01 for ℓ = 1, c ≥ 0.2 (relative 1.9e-6 … 1.5e-4, absolute ≤ 6.5e-10); `report` exits 1. |
| A control changes the count | **Met by `L_sign`** (ℓ = 2, c = 0.5: 0 → 12). `ads_flip` and `rmax` do not change the counts (they move the ℓ = 1 root, 0.4622 → 0.3643 and 0.5210). |
| S6 spectral check (from the notes) | ℓ = 2: real counts agree at all 9 members (root at c = 10 to 3.3e-4). ℓ = 1: a growing eigenvalue near the root at c = 0.2 … 5 (1–3.4% in S-B), but the count criterion holds at c = 1, 2, 3 only; spurious eigenvalues at W ≈ 0.10–0.14 at 4 members (shown to move with N and X_R). |
| Complex eigenvalues refined by complex shooting (from the notes) | 14 start values (ℓ = 1: c = 0.03 … 5; ℓ = 2: c = 0.03, 0.1, 0.2, 2): none converged to a root (|D| 0.33 … 0.54 at the end, or W → 1e-7 where the ℓ = 1 determinant vanishes trivially, or no move); the two ℓ = 2 starts with the largest \|Im W\| reached the 420 s cap. Not an argument-principle count. |
| Derivation checks can fail | E1–E6 pass (`derive`, exit 0); `data_sign`, `kappa`, `ads_series` each exit 1 with the target lines. N1–N4 pass (`check`, exit 0); `ser_coef`, `emit_coef` exit 1. |

## Commands run (exit codes)

| command (from `notes/black_universe`, `nice -n 10`, OMP_NUM_THREADS=1) | exit |
|---|---|
| `polar.py planted` (reproduction of #218: P2 ℓ = 2, 3, 4, P3a, P3b, P4, P5; same lines as `polar_output.txt`) | 0 |
| `polar.py mads 0.001 --res=R2` (W = 1.1827579902764753; #218 stored 1.182757990276475) | 0 |
| `polar_mads.py derive` (record, and again with the final file: `logs/derive_final_script.txt`) | 0, 0 |
| `polar_mads.py check` (record, and again with the final file) | 0, 0 |
| `polar_mads.py count ELL c --res=R1\|R2` (48 runs, 3 workers, `run_counts.sh`) | 0 (48 of 48) |
| `polar_mads.py report results/` | 1 (the W = 0.01 probes of ℓ = 1) |
| `polar_mads.py spectral ELL c --ref=...` at 18 members (`run_spectral2.sh`) | 0: ℓ = 2 at 9 members, ℓ = 1 at c = 1, 2, 3; 1: ℓ = 1 at c = 0.03, 0.1, 0.2, 0.5, 5, 10 |
| `polar_mads.py refine ELL c Wre Wim` (14 start values; `run_refine.sh`, `run_refine_capped.sh`) | 0 at 12 (converged: none, see the output file), 124 at 2 (420 s cap) |
| `polar_mads.py limit 2`, `limit 1` (first version, both ends rotated) | 1, 1 |
| `polar_mads.py limit 2` (left on the real axis) | 1 |
| `polar_mads.py limitdiag 2`, `limitdiag 1` | 0, 0 |
| `polar_mads.py limitreal 2`, `limitreal 1` | 0, 0 |
| `count 2 0.5 --mutate=L_sign` / `ads_flip`; `count 1 0.5 --mutate=ads_flip` / `rmax`; unmutated at ℓ = 1, 2 (R1) | 0 (each; the control is the count in the JSON) |
| `derive --mutate=data_sign` / `kappa` / `ads_series` | 1, 1, 1 |
| `check --mutate=ser_coef` / `emit_coef` | 1, 1 |
| `limitreal 2 --mutate=L_sign` | 1 |
| `spectral 2 0.5 --mutate=L_sign`, `spectral 1 0.5 --mutate=kappa` | 1, 1 |
| supplementary `count 2 c --res=R1`, c = 6, 7, 8, 9 | 0 |

## What failed or disagrees

1. **The c → 0⁺ limit of the quasinormal modes** (above). I did not loosen a threshold. The first version integrated both ends on the rotated contour; the second put the left frame on the real axis (the stable
   direction). Both fail; at c = 3e-4 and 1e-3 they give the same |D| = 0.184 at the Ellis mode, so the function is evaluated consistently; at c = 1e-4 the rotated version gives 1.2e-4 (a frame spanning e^{60}).
2. **`polar.find_roots` (#218) counts a simple root next to a grid point three times**, and the sign of det[QL | QR] with a random start frame flips where the frame's overlap with the dominant subspace passes
   through zero (W = 0.89 with seed 3). `polar_mads.py` classifies such sign changes by |D| at the Brent root (jump if > 1e-6 of the neighbors) and does not count them; this is a rule I introduced before
   the runs of record (design §0.5). `polar.py` is unchanged and #218's counts (all zero) are not affected.
3. **R2 tolerance** 1e-10 instead of 1e-12 (design §0.5): at 1e-12 one determinant took 111 s against 2 s, with the same frame to 2.6e-14.
4. **The first S6 rule** (an eigenvalue had to appear in both resolutions) left the `L_sign` spectral control silent; it was changed to per-resolution counts (design §0.6) and all 18 spectral runs and the two controls
   were redone; the first outputs are kept in `results/spectral_v1_both_resolutions_filter`.
5. **Silent controls**: `ads_flip` and `rmax` do not change the counts. `ads_flip` at ℓ = 2 does not change anything at c = 0.5 (not investigated).
6. **`polar_mads.py emit`** was introduced to remove digit loss at the AdS end; check N4 shows `polar.py`'s tables are accurate to 2e-13 there, so it was not needed. The noise that made rtol 1e-12 expensive has another origin.
7. The ℓ = 1 growing mode depends on the AdS condition (0.4622 against 0.3643 with the flipped kept space) and rests on E6 and on the choice of the scalar quantization. It is confirmed by the Chebyshev check only to 1–3%
   and only at c ≥ 0.2; no independent check of the condition itself (for example a time-domain run) was done.

## Recommended follow-ups

1. Decide what the first criterion should say: a reflecting AdS end has no QNMs near the Ellis ones. Options: keep L5 (real-W limit) as the planted case; or track open-system resonances (scattering poles, outgoing at the
   throat side) separately.
2. An independent review of E5/E6 (the data map and κ), and an independent confirmation of the ℓ = 1 mode: evolve a perturbation of an M-AdS wormhole at c = 1 (#244 does the radial one); or a Chebyshev problem in
   gauge-invariant ℓ = 1 variables (reduction of order along g), which removes the right-end gauge issue of S6.
3. ℓ = 1 at c ≤ 0.01 with W below 0.01 (the rate looks like 0.68 c), to confirm W → 0 linearly; find where the ℓ = 2 pair appears between c = 6 and 7 (and whether it comes from a complex pair, which the S6 at c = 5
   does not show); ℓ ≥ 3.
4. The complex plane for the M-AdS polar systems with #242's method (S6 here only finds box artifacts).
5. The other scalar quantization (F₁ free) and its effect on the ℓ = 1 rate.
6. In `polar.py`: the double count of a simple root beside a grid point and the orientation flip of the start frame; no change made here.

## Files

`notes/black_universe/polar_mads.md` (design first, §0), `polar_mads.py`, `polar_mads_output.txt`; one pointer line (and a blank line) at the end of `polar.md` §4. Raw folder `~/out243/raw/I243-negative-mass-sprite2/`
(`README.md`, `DESIGN_0_saved_23-52.md`, scripts, `logs/`, `results/`, `dev/`); `~/out243/DESIGN.md` (saved 23:52, 2026-12-23), `~/out243/DESIGN_amendment.md` (before the runs of record), this report.
No commit, push or post. No AI tool is named in any file written. Development logs (not results) are in the raw `dev/`.
