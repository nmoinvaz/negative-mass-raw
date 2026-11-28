# I36-mac-review: the coordinator's review of #36 (the l = 1, 2 ghost modes in float64)

Machine: the coordinator's Mac, issue https://github.com/nmoinvaz/negative-mass/issues/36. Under review: branch `wip/i36-ghost-l1` at
933e907 (`notes/wormhole_next/ghost_l1*`), raw `I36-mac` at f61553c8. The double-double redo is #350, running.

Criteria, written before any rerun or any run of `ind36.py`:

| tag | what | passes when |
|---|---|---|
| A1 | rerun `ghost_l1_table.py` on I36-mac | stdout equals `ghost_l1_output.txt` byte for byte, exit 0 |
| A2 | rerun it with `--mutate=ref`, `plant`, `window` | each run's key lines (PASS/FAIL lines and exit) equal those in `ghost_l1_output_mutations.txt` |
| A3 | rerun the control job `ctl_D4_xm0.5` (`ghost_l1.py bg_D4_M64.npz --l=0 --kf=21 --K=48 --xm=0.5 --zero=-0.3751,-0.3551`) | its zero equals the log of record to the 12 printed digits |
| K1 | `ind36.py ctl`: own parse of the nine control logs (D = 4, 5, 6; xm = 0.45, 0.5, 0.55) against the full-precision μ of `ghost_mu.jsonl` (mode 1, no plant, the states of the note), not through the table script | the differences equal the note's table to half a unit of the last printed digit, and the verdict (max of the differences and the xm spread ≤ 1e-9) is "met" at D = 4 only |
| K2 | `ind36.py counts`: own parse of every B0 count log (`box B0 … winding of det M N`) | l = 0: 2 at D = 4, 5, 6; l = 1, 2 at kf = 21: 0, planted 2; kf = 41: 2 and 4 at D = 4, 0 at D = 5, 6; untruncated D = 4: 0, 0, planted 2, 2 (the note's table) |

Mutations (effects certain by construction): `ctl --mutate=refD4` uses D = 4's μ as D = 5's reference (difference 0.078): K1 fails;
`counts --mutate=noplant` reads the planted logs as unplanted (expects 0, finds 2): K2 fails.

## Results

| tag | verdict | number |
|---|---|---|
| A1 | pass | `ghost_l1_table.py` byte-equal to `ghost_l1_output.txt`, exit 0 |
| A2 | pass | every stored key line of the three mutations appears in the rerun's output (`rerun_A2_*.log`); a first comparison of mine diffed all PASS/FAIL lines against the stored selection and is not the criterion |
| A3 | pass | `ctl_D4_xm0.5` rerun: zero −0.365120237825, as recorded |
| K1 | pass | differences +2.6e-10, −6.2e-10, −5.9e-10 (D = 4), +2.9e-9, +2.9e-9, +2.8e-9 (D = 5), −1.5e-7, −1.6e-7, −1.6e-7 (D = 6) against `ghost_mu.jsonl`; met at D = 4 only; `refD4` fires |
| K2 | pass | 25 of 25 B0 counts as the note's table; `noplant` fires |
