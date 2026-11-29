# I197-dh610: #114's capped row (l, γ) = (5, 6000) from #186's crate in quad-double, against double-double (#197)

Machine: dh610-fedora (x86-64, i7-12700), runner `negative-mass-dh610-i197-me`. Code: `phase2/nonradial/taylor_qd197.py` on
`wip/i197-capped-qd` 440d370 (coordinator). Issue: https://github.com/nmoinvaz/negative-mass/issues/197.

## Method (coordinator, 2026-11-29, before the runs)

- `run.sh`: the five variants of the row (base, tol, phi, r90, r0, as #187's CAP5) in dd, in one process, through #187's
  `taylor_polar.get_rows`, unchanged. The crate is built first if needed (`cargo build --release -j 2`, crates.io dependencies only).
- Then the five in qd, one variant per process, on four lanes (phi; r90; base; r0 then tol), one thread each at nice 10. The jsonl is
  streamed to `jsonl/`.
- Then `analyze`, which reads the jsonl only, and `analyze --mutate=scale`.
- Mac pilot at γ = 40 (same commands, `--gamma=40`): qd against dd 3.0e-30 to 2.3e-29, CTRL 4.06e-14, `scale` fails QD. qd took
  1 to 88 s per variant there; #186 put a qd variant at γ = 6000 at 1.5 to 3 h on the Mac.

## Criteria (declared now; the issue's)

- QD: for each variant, |D_qd / D_dd − 1| ≤ 1e-20.
- CTRL: |D_dd(tol 1e-12) / D_qd(base) − 1| > 1e-20, so QD can fail on a real difference.
- Mutation `scale` (D_qd × (1 + 1e-18)): `analyze` exits 1 with QD failing.
- Printed, not gated: dh610's dd strings against #187's stored ones (`I187-mac/jsonl/rows_l5_dd.jsonl`), and each wall time.

## Commands (dh610)

`git -C ~/Source/negative-mass fetch -q origin && git -C ~/Source/negative-mass worktree add --detach ~/Source/negative-mass-i197
origin/wip/i197-capped-qd`, then `systemd-run --user --unit=nm-i197 --working-directory=$HOME/Source/negative-mass-i197 bash
$HOME/Source/negative-mass-raw/I197-dh610/run.sh`.
