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

## Run history

Runner `negative-mass-dh610-i197-me` on dh610-fedora, unit `nm-i197` (`systemd-run --user`), worktree `negative-mass-i197`
detached at 440d370. `run.sh` and the code ran as written; no script was edited and no criterion changed.

- Start 2026-11-29T02:59:15Z, end 2026-11-29T06:08:37Z (`done`), 3 h 09 min 22 s.
- cargo 1.99.1 (5f94df478 2026-08-27), rustc 1.99.1 (58cf8f9c3 2026-10-13); mpmath 1.3.0, numpy 2.5.4 in `negative-mass-venv314`.
- The crate was built by the dd step (`cargo build --release -j 2`, 2 min 59 s, included in its 795 s). The five dd rows took 614.9 s.
- The machine was shared with choptuik-large-d: load average 23 on 20 threads at the start. The qd walls include that contention.
- `analyze_scale` exits 1 by design (the mutation fails QD).

| step | ended (UTC) | rc | s |
|---|---|---|---|
| dd (five variants, one process) | 03:12:30 | 0 | 795 |
| qd_base | 05:15:00 | 0 | 7350 |
| qd_r0 (lane 4, then tol) | 05:15:47 | 0 | 7397 |
| qd_r90 | 05:17:15 | 0 | 7485 |
| qd_tol (lane 4, after r0) | 05:18:11 | 0 | 144 |
| qd_phi | 06:08:37 | 0 | 10567 |
| analyze | 06:08:37 | 0 | 0 |
| analyze_scale | 06:08:37 | 1 | 0 |

## Results

All criteria above hold. Source: `logs/analyze.log`, `logs/analyze_scale.log`, `jsonl/rows_l5_*.jsonl`.

| variant | D (qd) | \|D_qd/D_dd − 1\| | dd: tol, y-steps | qd: tol, y-steps | wall dd, qd (s) |
|---|---|---|---|---|---|
| base | −8.936082928056439e-13 | 6.88e-26 | 1.23e-30, 147678 | 1.50e-62, 1861122 | 146, 7318 |
| tol | −8.936082928056311e-13 | 1.02e-26 | 1e-12, 35626 | 1e-12, 35626 | 33, 108 |
| phi | −4.438951597010439e-13 | 6.54e-25 | 1.23e-30, 209677 | 1.50e-62, 2642470 | 141, 10525 |
| r90 | −8.937095717090068e-13 | 1.61e-25 | 1.23e-30, 147670 | 1.50e-62, 1861016 | 114, 7456 |
| r0 | −8.935196132930172e-13 | 5.38e-26 | 1.23e-30, 147669 | 1.50e-62, 1861016 | 128, 7366 |

| check | value | bar | verdict |
|---|---|---|---|
| QD, max over the five variants (phi) | 6.54e-25 | ≤ 1e-20 | pass |
| CTRL, \|D_dd(tol 1e-12) / D_qd(base) − 1\| | 1.43e-14 | > 1e-20 | pass |
| mutation `scale` (D_qd × (1 + 1e-18)) | QD 1.00e-18 | ≤ 1e-20 | QD fails, rc 1, as declared |
| printed: dd here against #187's stored dd strings | equal as strings, all five variants | not gated | — |

What the differences measure:

- The order is 30 in both lanes. The `tol` variant has the same Taylor tol and step counts in both lanes, so its 1.02e-26 is the
  arithmetic difference alone (dd against qd).
- In the other four the lanes differ in Taylor tol (dd 1.23e-30, qd 1.50e-62) and in step count (about 12.6 times more in qd), so
  their differences are dd's roundoff and dd's truncation at its tol together, against a far finer qd integration.
- CTRL, 1.43e-14, matches #187's E1 (1.4e-14).
