Step 4, arm A (old D, #517's stars, cubic guess through the four nearest roots): 10 of 12 NP-repeat checks pass. NPR1 (root equals #517's within 1e-8) passes at all four stars. NP-scan:

| alpha_0 | NP-scan | cubic guess error | quadratic (#517) | root - estimate | grid edge |
|---|---|---|---|---|---|
| 1.0300 | PASS | 6.45e-04 | 1.65e-03 | 2.29e-10 | False |
| 1.0250 | FAIL | 1.20e-03 | 2.86e-03 | 1.68e-06 | True |
| 1.0225 | PASS | 5.74e-04 | 1.47e-03 | 1.62e-10 | False |
| 1.0200 | PASS | 3.97e-04 | 1.18e-03 | 3.17e-10 | False |

NP-scan and NP-fit pass at three of the four stars and fail at 1.0250, where the scan stops on the grid's edge (NP-fit has no qualifying round there). Arm B (steps of 0.0025 with the old D from 1.035) is therefore running; its result follows. The `scan_stop` and `predict_sign` controls at 1.03 both exit 1; their reports are read after the runs.
Real track, ray D: accepted 1.0175 (anchor), 1.0150, 1.0137 (Im s 0.30680 against 1 - w 0.33342, h 0.0013). Attempts that did not converge: 1.0125, 1.0112, 1.0125 (steps 0.0025 and 0.0012; the scan stopped on the grid's edge). The step is halved down to 0.000625 by the declared rule.
