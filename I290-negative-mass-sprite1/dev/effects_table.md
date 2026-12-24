| mutation | what it changes | fires in development (and nothing else in the stage run) |
|---|---|---|
| `ref_pert` | REF1: the second path integrates g × (1 + 1e-6); REF4: the second path's equation has one coefficient × (1 + 1e-6) | REF1; REF4 (D = 4 even, D = 5 odd) |
| `scan_a` | REF2: the scanning code's planted potential has a = 1.001 | REF2 |
| `ref_box` | REF3: the independent winding of the P1 box is taken on a box that excludes the pole | REF3-P1 |
| `across_branch` | C1b: the ray beyond −π/2 is taken 0.2 rad past the nearest singularity of the background | C1b (D = 4, 5; even, odd) |
| `no_weight` | J without the weight r₀′² r₀ⁿ | C1a and C2 (D = 4, 5; even, odd) |
| `scan_c` | P stage: the scanned potential has c × 1.01 | P1, P3-A, P3-B, P3-C, P3-F, P4 |
| `empty_pole` | P2: the empty box is given the potential with the pole | P2 |
| `shift_off` | the shifted control boxes (P3, E3) are moved so the zero lies outside | P3-A, B, C, F; E3-A, B, C (D = 4 odd) |
| `no_split` | a flagged box at depth 0 is accepted as resolved | P4 |
| `first_sheet` | for Im W < 0, J is replaced by conj J(conj W), the first sheet from below, with no continuation through the cut | planted: P1, P2, P3-A, B, C, F, P4; D = 4 even: E1-A, B, C, E3-A, B, C |
| `coarse_edges` | edge spacings 0.2 and 0.1 | planted: P1, P3-A, B, C, F, P4; D = 4 even: E1-B, E1-C, E2, E3-A, B, C |
| `mono_ray` | rays limited to θ ≥ −π/2 (no continuation below the axis) | planted: P1, P2, P3-A, B, C, F, P4; D = 4 even: E1-A, B, C, E2, E3-A, B, C |
| `x1_shift` | X1: the zero is compared after a shift of 1e-4 | X1 (D = 5 odd) |
