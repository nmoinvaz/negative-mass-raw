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
