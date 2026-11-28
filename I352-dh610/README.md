# I352-dh610: G at D = 6 on the static wormhole (B = 0), the h² part of the throat speed

Machine dh610-fedora (Fedora, i7-12700, 20 threads shared with choptuik-large-d's runners, 62 GB), Python `~/Source/negative-mass-venv314/bin/python` (numba 0.68.1, numpy 2.5.4, scipy 1.18.1, Python 3.14.10), one thread
per process, `nice -n 10`, at most 4 processes, every run a transient systemd user unit `nm-i352-*` writing log, err, time and rc here (`scripts/run1.sh`).
Issue https://github.com/nmoinvaz/negative-mass/issues/352 ("Measure the h² part of the D = 6 throat speed on the static wormhole"). Worktree `~/Source/negative-mass-i352`, branch `wip/i352-h2-static`, from main 756d063
(with #228's, #325's and #326's code). Code, all unchanged and read-only here: `threshold.py`, `dn.py`, `checks.py`, `throat_locus.py`, `throat_drift.py`, `g_d6.py`, `drift_b6.py`, `ellis_spectrum.py`; the new file is
`notes/wormhole_evolution/drift_b6_static.py` (it imports the others). Status words as in AGENTS.md: every number is *numerical evidence*. No sentence says a result is new.

sha256 of the code at the start: threshold.py 2332ed8167509ad2… (differs from #325's 8abeaacaeeb4a9da…: #228's task 4, `not_run` removed on main), dn.py a3902d27fa294d71…, checks.py 3ded2bc07f28cd98…,
throat_locus.py db40c30c3a981df4…, throat_drift.py 1d77958df7f48a94…, g_d6.py 91402f3924cb4604…, drift_b6.py cc79395657bac1df…, ellis_spectrum.py e1275c0a1f5a7ad7….

This README is written in parts. **Part 1** (this one) is written before the pilot. **Part 2** (the criteria, the planted controls, the mutations with their computed effects, the runs of record) is appended, dated, after
the pilot and the development runs and before any run of record; nothing declared in it is changed after the first run of record without a ruling over hc.

## The question

#325 measured the D = 6 local throat speed ṙ(8) = dr_th/dτ at t = 8 of family G (ghost pulse A tuned to p*ₕ plus a normal pulse B on the same ray) at B = 0.01 as −2.1e-4, +2.4e-4, +3.4e-4 at h = 0.005, 0.0025, 0.00125,
against 3.7e-4 extrapolated: an additive h² part of about −1.3e-4 at h = 0.0025. The static wormhole (B = 0) has no drift in the continuum, so the same quantity at B = 0, from the pair around A = p*ₕ(0, h), is a
planted null for it. The issue's acceptance: ṙ(8) at B = 0 equal to −5.8e-4, −1.3e-4, −2.9e-5 (B = 0.01's difference from its extrapolation) within 30 %.

## Inputs, as #228's and #325's runners declared them (nothing here changes a constant of `g_d6.C6`, `throat_drift.CRIT` or `drift_b6.C`)

| quantity | value |
|---|---|
| family, D | G of #40, D = 6 (n = 4), a = 1, 8πG = 1, pulses centre 3, width 0.5 on the ray x⁻ = 0; ghost pulse A = p*ₕ(0, h) ∓ δ, normal pulse B = 0 |
| h | hk = 0, 1, 2: 0.005, 0.0025, 0.00125 (`threshold.CRIT["H"][4]`) |
| bisection | `drift_b6_static.py bisect` = `throat_drift.job_bisect` at B = 0 to hi − lo ≤ 1e-12, from the **hand bracket (0.3, 3) × 89 h²** (the declared bracket (0.3, 3) × (B/0.1)² p*ₕ(0.1, h) is empty at B = 0); an end without its fate moves by a factor 2, at most 4 times, as #228's |
| pair | `g_d6.py drift stall --B=0`: A = p*ₕ ∓ δ, δ = 1e-10 (the primary) and 1e-11, kept whole; the pair's mean is the tuned member |
| local ṙ | dr_th/dτ by a linear fit over ±0.5 in τ (±0.25 and ±1 give the window part) at t = 8 (`g_d6.rdot_at`, #325's reader), valid where |odd| ≤ 3e-4 over the window |

## Pilot

The B = 0 bisection at h = 0.005 (hk = 0), `dev/bisect_B0_hk0`, timed, stop at 2 h (`timeout 7200`), then the pair at δ = 1e-10 and 1e-11 beside it (`dev/`). It is a development run, not a run of record; the h = 0.005 run of record
is a rerun after part 2 and should reproduce its p*ₕ bit for bit.

## Stops and limits

- Any single run: 2 h (`timeout 7200`), stopped and reported with its bracket. Logs are never overwritten; a rerun is a new directory (`*.partialN` for the dead one).
- Only my own units are stopped, by unit name (`systemctl --user stop nm-i352-…`). Nothing of choptuik-large-d's is touched; the raw folders I228-dh610, I325-dh610 and I326-dh610 are read, never written.
- A dependency (a pair on its bisection) is waited for inside the run (`WAITFOR=`), not by a queue line.
- Memory is reported, never a stop condition.
