# I12-rpi5: 3.5PN radiation reaction on the +/- pair (issue #12)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/12

Contents:

- `tex1310.1528/`: arXiv:1310.1528 sources (v2 article.tex = printed Eq. (203) `acc3PN`; v6 LRR_2024_v3.tex), PDFs and
  their text, with SHA-256 of the two .tex files recorded in `phase4/radiation/pn_reaction12_tex.py`.
- Run output (logs, jsonl, npz) is added below as each stage runs; the scripts live in the negative-mass repository,
  branch `wip/i12-pn-reaction`, directory `phase4/radiation/`.

## checks/ (2026-12-17)

Logs of `pn_reaction12_checks.sh` (worktree commit a0d2944, branch wip/i12-pn-reaction): P1, P2 as written (exit 1),
P2n, P2s and every mutation; `checks/exit_codes.txt` lists the exit codes.

## checks/ctl/ (2026-12-17, worktree commit 1ed58c7)

Rigid-pair control and its diagnostics (`pn_reaction12_run.py --check=pt1|ctl`, `pn_reaction12_ctl_diag.py`). The control
FAILED (`ctl_base.txt`, exit 1); PT1 passes (`pt1_base.txt`, exit 0) and its three mutations exit 1; `schott_base.txt`
passes and `schott_schott_coef.txt` exits 1. `ctl_run1_bell.txt` is the first run with the wrong rigid definition
(a1 = a2), kept as a record. `diag_full.txt` is D1-D6 (same text as `pn_reaction12_ctl_diag_output.txt` in the repository
except for one column added to D4 afterwards). `exit_codes_ctl.txt` lists the exit codes. `run_all.sh` is the queue that
ran them.

## Closing state (2026-12-17)

`checks/p2n_*.txt` were regenerated with the residual-slope test and `resid_flux` (the first P2n logs predate the slope
test). `pn_reaction12_table.py` in the repository reads `checks/` and prints the acceptance and control tables. The
from-rest runs were not made (coordinator ruling: the conservative offset of ~430 L0 in d'' would dominate them), so this
folder holds no run data beyond `checks/`.
