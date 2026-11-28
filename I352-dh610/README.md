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

# Part 2: runs, criteria, planted controls and mutations (2026-11-28 about 11:06, dh610 clock; before any run of record)

No run of record has started. The runs of record wait inside their run for the file `README_2_DONE`, created after this part is pushed. The script of record is `notes/wormhole_evolution/drift_b6_static.py`, committed
as 5347d82 on `wip/i352-h2-static` (sha256 d57389aafbc8dc8d…); development runs: `dev/bisect_B0_hk0` (the pilot), `dev/pair_B0_d1e-10_hk0`, `dev/pair_B0_d1e-11_hk0`, `dev/stall_drift`, `dev/mut/`, `dev/pl_time/`.

## What the pilot and development showed (not runs of record)

1. **The pilot** (B = 0, h = 0.005, from the hand bracket (6.675e-4, 6.675e-3) = (0.3, 3) × 89 h²): 78 s, 37 runs, 213 MB, rc 0, hi − lo = 7.0e-13, p*ₕ(0, 0.005) = 2.232927032205e-3 = 89.317 h². No end moved. The
   pairs at δ = 1e-10 and 1e-11 took 16 s each (fates (−1, +1) both; t_L = 9.85 and 10.90).
2. **I saw its ṙ(8) before writing this part**: −5.8330e-4 at ±0.5 in τ (−5.8333e-4 at ±0.25, −5.8319e-4 at ±1; the two δ agree to 1.8e-5 relative), against the issue's −5.8e-4 (ratio 1.006); r_th − 1 = −5.4e-3 at t = 8.
   So NUL at h = 0.005 is not blind. The criteria below are the issue's, written without changing a number after that look; **h = 0.0025 and 0.00125 have no run before the runs of record**, so NUL, ORD, DLT there are blind.
3. `PHREF` (a line of the analysis) recomputes the issue's numbers from #325's record (read only): B = 0.01, δ = 1e-10, ṙ(8) = −2.1107e-4, +2.4042e-4, +3.4152e-4 at h = 0.005, 0.0025, 0.00125, observed order 2.159,
   extrapolated +3.7069e-4, differences −5.82e-4, −1.30e-4, −2.92e-5. The issue's three numbers are these to two digits; the criteria use the issue's.
4. #228's planted checks (`g_d6.chk_planted6`: PL1_6, PL2_6, PL3_6) take 12 s (196 MB). The analysis takes 1 s without them. PL1_6's planted exact static throat (radius 1.2, t ≤ 2.7) has max |ṙ| = 4.3e-5 at h = 0.00125, the size of the
   smallest target (2.9e-5), and its bar (5e-4) is far above it: those bars do not bound the reader at the scale of the targets, which is why PLS is added.

## Runs of record (`scripts/chain.sh HK`, one systemd unit `nm-i352-chain-hk<K>` each, three in parallel)

| hk | h | hand bracket (0.3, 3) × 89 h² | cost from #325's ratios and the pilot |
|---|---|---|---|
| 0 | 0.005 | (6.675e-4, 6.675e-3) | pilot's: 78 s, pairs 16 s each (a rerun of the pilot; should reproduce its p*ₕ bit for bit, line `PHREP`) |
| 1 | 0.0025 | (1.66875e-4, 1.66875e-3) | about 4 min, pairs about 3 min each |
| 2 | 0.00125 | (4.171875e-5, 4.171875e-4) | about 11 min, pairs about 10 min each |

Each chain: the bisection (`drift_b6_static.py bisect --hk=K`, `throat_drift.job_bisect` at B = 0, hi − lo ≤ 1e-12, an end without its fate moves by a factor 2), then the pairs A = p*ₕ ∓ δ at δ = 1e-10 and 1e-11
(`g_d6.py drift stall --D=6 --B=0 --hk=K --delta=δ`, #228's driver unchanged). Stop: 2 h per run.

## Criteria (`python3 drift_b6_static.py analyze`; each can fail; a failure is a result and no criterion is moved)

Estimators are #325's, unchanged: ṙ = dr_th/dτ by a linear fit over ±0.5 in τ on the pair's mean at t = 8 (`g_d6.rdot_at`), valid where |odd| ≤ 3e-4 over the window (`drift_b6.window_stats`); ±0.25 and ±1 give the window part.

| id | criterion | mutations that must fire it |
|---|---|---|
| BIS[h] | the bisection ends with hi − lo ≤ 1e-12 and is not stopped | `bis_tol` |
| BRK[h] | the bracket in the bisection's summary is the hand bracket (0.3, 3) × 89 h² (relative 1e-12); ends that moved are reported, not failed | `brk_scale` |
| JOB0[h, δ] | the pair p*ₕ ∓ δ has fates (collapse, expansion) on #40's events, δ = 1e-10 and 1e-11 | `fate_swap` |
| WIN8[h] | |odd| ≤ 3e-4 over τ ± 0.5 of t = 8 at δ = 1e-10 | `odd_scale` |
| DLT[h] | ṙ(8) of the pairs at δ = 1e-11 and 1e-10 agree within 2 % (relative) | `dl_scale`, `odd_scale` |
| **NUL[h]** | **the issue's acceptance**: ṙ(8) at B = 0 (δ = 1e-10, ±0.5) equals −5.8e-4, −1.3e-4, −2.9e-5 at h = 0.005, 0.0025, 0.00125 within 30 % | `rd_scale`, `tgt_swap`, `odd_scale` |
| ORD | the observed order log₂((x₀ − x₁)/(x₁ − x₂)) of ṙ(8) at B = 0 over the three h lies in [1.7, 2.3] (`throat_drift.CRIT["cv"]["order"]`); skipped, and said so, if a h is missing | `ord_swap` |
| PLS | the reader on planted r(τ) = 1 + s x + a x²/2 (x = τ − τ(t = 8), τ = 0.9 t on a run's slice spacing, noise 1e-9) returns s at t = 8 to 3e-6 (10 % of the smallest target), for s = −5.8e-4, −1.3e-4, −2.9e-5, 0, +3.7e-4 | `tau_unit` |
| PLN | NUL and ORD on planted triples through the same functions: −d h² (d = 23.2) passes both; zeros, B = 0.01's own ṙ(8) (−2.1e-4, +2.4e-4, +3.4e-4) and −k h (k = 0.116) fail NUL; zeros and −k h fail ORD | `tgt_swap`, `ord_swap`, `nul_tol` |
| PL1_6, PL2_6, PL3_6 | #228's planted static and moving throats and planted ṙ(τ), unchanged | `rth_diag` → PL2_6, `tau_unit` → PL3_6 |

**Reported, not gated** (lines of the output): `DR` (p*ₕ, r_th − 1 at t = 8, 10, 12, ṙ(8) at the three windows and the window part), the series ṙ(t) at t = 6 … 11 for both δ with the linear flag, `PHPS` (p*ₕ(0, h), p*ₕ/h², the observed
order, the extrapolated p*(0)), `PHREP`, `PHREF` (above), `PHADD` (ṙ(8) of B = 0.01 minus that of B = 0 at the three h: constant in h if the h² part is additive), `EXT0` (ṙ(8) at B = 0 extrapolated to h = 0, and the fit −d h²).
ṙ(10) and ṙ(12) are not asked for: the δ = 1e-10 pair leaves its window at t_L = 9.85 (pilot).

## Mutations and their computed effects (development: `dev/mut/mutate_all.log` on the pilot's pairs at h = 0.005; the other two h, ORD and the checks of the other h had no data)

| mutation | what it breaks | verdicts changed on the development data | declared set on the record |
|---|---|---|---|
| `bis_tol` | hi − lo × 1000 | BIS[h=0.005] | BIS at every h |
| `brk_scale` | the declared bracket × 10 | BRK[h=0.005] | BRK at every h |
| `fate_swap` | the pair's fates exchanged | JOB0[h=0.005, δ = 1e-10 and 1e-11] | JOB0 at every h and δ |
| `dl_scale` | the δ = 1e-11 value × 1.05 | DLT[h=0.005] | DLT at every h |
| `rd_scale` | ṙ(8) × 2 (the first sweep used × 1.4, which fires NUL only where the ratio to the target exceeds 0.93; changed before this declaration; `dev/mut/mutate_rd_scale_x2.log`) | NUL[h=0.005] | NUL at every h (every value inside the 30 % band fails at × 2) |
| `tgt_swap` | the targets in the reverse order | NUL[h=0.005], PLN | PLN, and NUL at every h whose value is outside 30 % of the swapped target |
| `ord_swap` | the three h in the reverse order | PLN (ORD had no data) | PLN, ORD |
| `nul_tol` | NUL's bar × 10 | PLN | PLN (NUL changes only if a value is 30 % to 300 % off) |
| `odd_scale` | |odd| × 100 | WIN8[h=0.005], NUL[h=0.005] (no value inside the window), DLT[h=0.005] (skipped) | WIN8, NUL, DLT at every h |
| `tau_unit` | τ in units of √2 t (#255's) | PLS, PL3_6 | PLS, PL3_6 |
| `rth_diag` | the diagonal's radius instead of the locus's (#255's) | PL2_6 | PL2_6 |

Baseline on the development data: 12 of 21 checks pass, 9 skipped, 0 fail. Each mutation fires its declared set on the development data; the rows marked "declared set on the record" are checked again on the frozen record
(`runs/mut/`) before the note quotes them, and a difference is reported.

## Stops and limits (as part 1)

2 h per run, stopped and reported with its bracket; units `nm-i352-*`, stopped by name only; at most 4 processes; the three chains use 3. Memory is reported, never a stop condition.

# Part 3: the runs of record and the results (2026-11-28 about 11:36, dh610 clock)

## What ran

Three chains (`scripts/chain.sh 0|1|2`, units `nm-i352-chain-hk0|1|2`, started 11:02:48 after `README_2_DONE`): the bisection at B = 0 from the hand bracket, then the pairs at δ = 1e-10 and 1e-11. 9 of 9 runs rc 0, empty stderr; costs, memory and
load at start in `runs/SUMMARY.txt`. Bisections: 177, 401, 1182 s (37, 35, 33 runs) at h = 0.005, 0.0025, 0.00125, hi − lo = 7.0e-13 each, the hand bracket unmoved. The h = 0.005 run reproduces the pilot's p*ₕ bit for bit (`PHREP`).
Analysis: `runs/analysis/analyze.log` (the script of part 2, 5347d82), `analyze2.log`, `analyze3.log` (the final script cc8255f, sha256 a3453ab17ecf7ffa…; output of record). `diff_analyze_analyze3.txt`: the analyses differ in the header, the timing
and the reported lines added after the runs (below) only. Mutations on the frozen record: `runs/mut/mutate_all.log` (the final script); a first sweep, stopped when the script's reported lines changed, is `runs/mut/partial1/`.

## Results

All 27 checks pass (BIS 3, BRK 3, JOB0 6, WIN8 3, DLT 3, NUL 3, ORD, PLS, PLN, PL1_6, PL2_6, PL3_6). ṙ(8) at B = 0: −5.8330e-4, −1.3335e-4, −3.2488e-5 (ratios to the issue's targets 1.006, 1.026, 1.120; bar 30 %), order 2.157.
Every mutation fires its declared set; `odd_scale` also changes ORD (skipped: no value inside the window), a superset. Numbers and tables: `notes/wormhole_evolution/drift_b6_static.md` and `drift_b6_static_output.txt`.

## Added after the runs of record (analysis only; the runs and every check are unchanged)

- `PHADD` prints the mean and spread of ṙ(8)(B = 0.01) − ṙ(8)(B = 0); `PHREF` is read at B = 0.014 and 0.03 as well as 0.01 (part 2 declared B = 0.01); `PHSUB` prints the exponents between B = 0.01, 0.014, 0.03 from the raw values
  and from the values with the B = 0 value at the same h subtracted. Reported lines; they gate nothing.
- The first mutation sweep on the record was stopped and rerun on the script that has these lines.
- `rd_scale` was × 1.4 in the first development sweep and × 2 from part 2's declaration.

## Things to report

- NUL at h = 0.005 was not blind (the pilot's value was seen before part 2). h = 0.0025 and 0.00125 were.
- The finest target is missed by 12 %, inside the bar: the issue's −2.9e-5 is B = 0.01's ṙ(8) minus an extrapolation (3.7069e-4) that is 0.9 % below the B = 0-subtracted value (3.7401e-4).
- Nothing failed; no criterion was moved.
