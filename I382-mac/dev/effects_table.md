| `--mutate=` | what it breaks | checks that fire in development (count of lines) | passes of 30 |
|---|---|---|---|
| `fate_swap` | label LT and ET swapped in the driver's labels | PF1, PF2, PF3, PF4, PF5 | 25 |
| `scan_dir` | the scan read in the opposite direction | PF1, PF2, PF4, PF5 | 26 |
| `grid_off` | the first BH-like point taken one grid point late | PF1, PF2, PF4, PF5 | 26 |
| `bis_flip` | the bisection's predicate inverted | PF1, PF2, PF4 | 27 |
| `side_swap` | A = p*_h -/+ delta with the sides swapped | E1 x6, R1 x4, S3a x2 | 18 |
| `ps_off` | p*_h shifted by +1e-9 | R1 x4, S3a x2 | 24 |
| `family_B` | B offset (the member is not the stored B) | E1 x3, R1 x4, S3a x2 | 21 |
| `ha_swap` | LT and ET swapped in the second h's labels (HA1, HA2, PF5) | HA1 x2, PF5 | 27 |
| `cls_sign` | sign of r_- in the trapped test flipped: planted LT and planted ET change class | P1 x2, P3 x2, P4d, PF1, PF2, PF3, PF4, PF5 | 20 |
| `rm_sign` | sign of r_- in the reader flipped | P1 x2, P2 x2, P3 x2, P3b x2, P3c, P4d, PF1, PF2, PF3, PF4, PF5, R1 x4 | 11 |
| `rp_sign` | sign of r_+ in the reader flipped (the + to - crossings of r_+) | P1 x2, P2 x2, P3 x2, P3b x2, P3c, P4, P4d, PF1, PF2, PF3, PF4, PF5, R1 x4 | 10 |
| `throat_max` | throat locus taken at the maximum of r on each slice | P3 x2, PF3, R1 x4 | 23 |
| `throat_nodead` | slices with a dead node kept in the throat locus | none (blind in development; no effect is claimed) | 30 |
| `xp_scale` | x+ of the crossings scaled by 1.03 | P2 x2, R1 x4 | 24 |
| `alive_off` | every node taken alive (the dead mask ignored) | P4, P4d | 28 |
| `rm_onesided` | one-sided first-order difference for r_- | P2 x2, R1 x4 | 24 |
| `rm_order1` | r_- scaled by 1 + h/2 (a first-order error) | P2 x2, P3b x2, P3c, R1 x4 | 21 |
| `cls_gap0` | the stretch merge gap set to 0 | P1 x2, P4d, PF1, PF2, PF4, PF5 | 23 |
