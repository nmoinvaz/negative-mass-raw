# I344-mac: the departure threshold ε below 1e-3 for the 24 settled-mass members (stored runs only)

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded), at most two processes, `NUMBA_NUM_THREADS=1 nice -n 10`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/344 (from #323's recommended task 2; related #296, #317, #318, #323, #343).
Code: negative-mass branch `wip/i344-eps-below`, `notes/wormhole_evolution/settled_mass_eps_below.py` at 200864a (imports `settled_mass_eps_scan.py` (#323), through it
`settled_mass_speed.py` (#314) and `settled_mass_eps.py` (#296), unchanged). Independent reader: `ind344.py` in this folder (the coordinator's reader of `I323-mac-review/ind323.py`,
imports nothing from the repository). Nothing is evolved; every number is read from the stored runs of #266, #267, #283, #295, #305, #313.

## Stage 1: criteria, written before any real reading at ε < 1e-3

No real member (the 24, B0) was read at ε < 1e-3 by any code of this issue before this file was committed: `--part=dev` raises on such a reading (`install_guard`), and the development
runs used the proxy grid ε = 1.778e-3 and 1.334e-3 (eps values #323 read post hoc, printed in no control). The planted cases (synthetic data) run at 3e-4 and 1e-4 in development.
Real readings seen before this file, at ε ≥ 1e-3 only, and not used to choose any criterion except where stated: #323's output (all four ε, the fifteen's refit and the nine's residuals),
the coordinator's `ind323_run2.txt` (the fourteen's X residuals at 1e-3 to 1e-2: X2 +1.77e-4, +1.31e-4, +9.67e-5, +7.35e-5; X3 +1.44e-4, +1.22e-4, +9.99e-5, +7.78e-5 under V3), #343's note
(over all 24 at 1e-3: in-sample 9.9e-5 at e12; without e12 5.99e-5), and the development run's own proxy-grid output (`dev/analyze_dev.1.log`, ε = 1.334e-3 and 1.778e-3).
The bars below that were set from data are marked "(measured)" with the source; all of them are at ε ≥ 1e-3 or on planted data.
What I expect (a prior, not a criterion): X2 and X3 stay beyond 6e-5 at 3e-4 and 1e-4 under both fit sets; N and Y stay within; the fifteen's and the fourteen's X rows approach each other as ε falls, because e12's
first-order mode (#318) falls as ε and the second-order part as ε²; B0's second-order coefficients stay at −1.41 and −3.24 within the reader's wobble.

### What is read

Per member (the 24 and B0) and ε, from the stored `member.json` rows and `locus.npz` (the pair p* ∓ 1e-8, h = 0.005, D = 4), with #323's four readings imported unchanged:

| reading | what |
|---|---|
| REF | #266's `member_at` at the departure of \|odd\|/r = ε (r_th and γ₁ linearly interpolated in t between the two bracketing profile slices, 0.5 apart), #267's `speed_at` there |
| WJ | the same departure; (r_th, s_th) fitted jointly from M₊ and M₋ with equal weights (#314), the speed REF's |
| REF-V3, WJ-V3 | REF or WJ with B0's reading at the same ε subtracted from every member: r_th − (r_th(B0) − 1), rdot_th − rdot_th(B0) (#296's V3) |

Fits: P4 of #295, y = M/r_th − M₀ = aγ₁ + bγ₁² + c·ṙ_th, M₀ = 0.223086 fixed, plain least squares, no intercept, no weights, refit at each ε over
**the fifteen** (B0.025, B0.05, B0.1, B0.125; e7, e9, e10, e11, e12; W1–W3; C1–C3; e12 in) and over **the fourteen** (the same without e12). Each predicts the nine (N1–N3, X1–X3, Y1–Y3), residual M − r_th(M₀ + aγ₁ + bγ₁² + cṙ_th), and e12.
Grids. New (gating): ε = 3e-4, 1e-4. Control: 1e-3, 2e-3, 5e-3, 1e-2 (#323's). Bar 6e-5.
Post hoc (declared here, gates nothing): the fine grid ε = 1e-4 × 10^(k/8), k = 0..8, with #323's fine grid, 2e-2 and 5e-2; the speed that would close the miss; the form over all 24 (23) members (#343's ALL),
the fit over the 21 (20) non-X members predicting X; e12's own residual under the fourteen's fit against ε; the figure (REF and REF-V3, both fit sets, ε from 1e-4 to 2e-2).

### Declared verdicts (each can fail; a failure is a result, not something to fix)

| id | statement | count |
|---|---|---|
| PN_r_f@ε, PX_r_f@ε, PY_r_f@ε | reading r (REF, WJ, REF-V3, WJ-V3), fit f (15, 14), ε (3e-4, 1e-4): the refit predicts N1–N3 (X, Y) within 6e-5 | 3 × 4 × 2 × 2 = 48 |
| E12_r@ε | reading r at ε: e12 is predicted within 6e-5 by the fit over the fourteen | 4 × 2 = 8 |
| XCLOSE_r_f | reading r, fit f: at some new ε all nine are within 6e-5 and the fit set's in-sample error is at most 6e-5 | 4 × 2 = 8 |
| B0R@ε | B0: (r_th − 1)/ε² within 10 % of #296's −1.41, i.e. [−1.55, −1.27] | 2 |
| B0V@ε | B0: rdot_th/ε² within 2 % of #296's −3.24, i.e. [−3.305, −3.175] | 2 |

B0R's 10 % is the planted reader's interpolation wobble (±8 % about its mean, B0PL: gain 1.010 to 1.176 on a planted exact −1.41ε² over a 41-value sweep of ε from 1e-4 to 1e-2) plus a margin; #296's four printed
values at ε = 1e-3 to 1e-2 are within 6 % of −1.41 (−1.496, −1.358, −1.411, −1.412). B0V's 2 % is the planted gain's constancy (1.1493 to 1.1512, 0.15 %) and #296's printed values (−3.261, −3.241, −3.239, −3.240, within 0.7 %) plus a margin.
"X's miss moves with ε" (reported, #323's rule, gates nothing): the largest |M − predicted| over X1–X3 at 1e-3, 3e-4, 1e-4 changes by more than 25 % of its 1e-3 value at some ε; per reading and fit.
Item 6 (the graph) and the 24-member refit are post hoc.

### Controls (reproduction and consistency; they gate the record)

| id | what | bar |
|---|---|---|
| CFG, RUNS | M₀, P4, the fifteen and the fourteen (the fifteen without e12 only), the nine, the grids and the bar as declared; every member and B0 reads at every ε with finite readings under REF and WJ | exact |
| DEPIN | **item 2**: at both new ε every member's and B0's departure lies inside the stored rows and locus: t_dep − 6 ≥ 1 (clear of #266's t ≥ 6 clip), t_dep − first row ≥ 0.5 and last row − t_dep ≥ 0.5 (both bracketing slices and the speed window), 1 clear of the locus ends | margins stated; reported: earliest t_dep (expected 9.6, e7 at 1e-4) |
| DEPX | `settled_mass_speed.dep_own` (ln-linear departure) equals #266's `departure_time` at every member, B0 and ε read | 3e-6 (#323's; its measured 1.8e-6) |
| MONO | t_dep rises with ε between every adjacent pair of ε read, at 1.9 to 2.4 per decade of ε, at every member and B0 | #323's (its measured 1.949 to 2.065) |
| B0CTRL | B0's t_dep, r_th − 1, rdot_th at 1e-3, 2e-3, 5e-3, 1e-2 equal #296's printed table | half a unit of the last printed digit |
| **CTRL323** | **item 1, the control**: at 1e-3, 2e-3, 5e-3, 1e-2 and all four readings this code path reproduces #323's printed row: (a, b, c), in-sample and leave-one-out maxima and the nine residuals (14 numbers × 16 rows = 224) | half a unit of the last printed digit of `settled_mass_eps_scan_output.txt` (record 4). That is #323's own reproduction: the coordinator's rerun (`I323-mac-review/rerun_analyze.txt`) equals the output of record apart from its header. In development: 224 of 224 |
| CTRLIND | the REF-V3 refit over the fifteen and over the fourteen at 1e-3, 2e-3, 5e-3, 1e-2 reproduces the coordinator's independent reader (`ind323_run2.txt`, three digits): X1–X3 (both fits) and the fifteen's largest N, Y | 2e-6 (measured 9.5e-7, the printed digits' half unit is 5e-7) |
| FRZ | the refit over the fifteen at 1e-3 (REF) returns #295's frozen (a, b, c) | 1e-9 (measured 3.4e-11) |
| ind344 K1–K3 | the independent reader `ind344.py` (nothing shared with the repository: departure by linear interpolation of \|odd\|/r, a quadratic speed fit in a ±0.5 window of τ) reads the REF-V3 refit at 1e-3, 3e-4, 1e-4: the nine under the fifteen (K1), the nine under the fourteen (K2), e12 under the fourteen (K3) against this code's rows | 5e-6 each (the readers agreed to 9.5e-7 at 1e-3 to 1e-2) |

### Planted cases (pass criteria written first; bars of mine, measured on synthetic data in development)

Planted pairs as in #323 (`planted_parts`, `planted_entry`: #283's drift in r_th and γ₁, a second-order part α(q/r)²r with α = −1.41, τ = 0.97 t, rows every 0.5 in t, δ = 1e-8), run at ε = 1e-3, 3e-4, 1e-4.

| id | what | bar | measured in development |
|---|---|---|---|
| PRD_REF | four planted trajectories at h = 0.01 and 0.005 through `member_at` and `speed_at`: the reading equals the expected reading of an independent implementation (root-found departure, interpolated rows, #314's S0) | t_dep 2e-5, γ₁ 1e-5, r_th 1e-7, rdot_th 5e-6 (#323's) | 7.2e-6, 4.8e-10, 8.9e-9, 4.6e-7 |
| PRD_WJ | the same through WJ | γ₁ 1e-5, r_th 1e-7 | 4.3e-10, 8.9e-9 |
| PL2 | 24 planted members (15 + 9) and a planted B0 through the readers, the refit and the nine's prediction at the four readings, against the analytic expectation (normal equations, the planted B0's offset) | 1e-6 (#323's) | 6.0e-7 at 1e-4 (the planted drift makes the expected misses 3.8e-4 and 1.7e-3 at 3e-4 and 1e-4) |
| B0PL | a planted static member (α = −1.41) through the reference reader at 1e-3, 3e-4, 1e-4 and a 41-value sweep: r_th and rdot_th equal the expected reading of an independent implementation | r_th 2e-9, rdot_th 1 % relative | 6.4e-10, 4.5e-3 (the reader's speed and #314's S0 differ by that on a static member) |
| PL4 | 24 planted members: an ε-independent offset at X1–X3 (9e-5, 2.1e-4, 2.0e-4) and a first-order contamination (−0.5 ε) of one fit member's speed (the stand-in for e12): over the fourteen N, Y residuals are 0 and X equals the offset; over the fifteen the scan equals the normal equations, the deviation from the fourteen falls with ε (1e-4 over 1e-3 below 0.2), X's miss does not move over the fourteen and moves over the fifteen (S.moves, 25 %) | 1e-10 on the table, ratio < 0.2 | 2.8e-17, 4.0e-17; deviation 1.57e-4, 4.17e-5, 1.33e-5 (ratio 0.085); moves True and False |

Reported, not gated (B0PL): the reader's gain on the exact planted second-order part is 1.010 to 1.176 on (r_th − 1) (interpolation of rows every 0.5 in t, depending on where the departure falls between two slices)
and 1.149 to 1.151 on rdot_th (the ±0.5 window). Both are properties of the readers shared by every earlier note; B0R and B0V are judged against #296's printed coefficients, which carry the same gains.

### Mutations (effects computed in `dev/mut/` on the proxy grid before any real reading below 1e-3)

Baseline `dev/analyze_dev.1.log` (82 checks; the only failures are 32 outcome checks at the proxy ε: PX 24 of 24, E12 8 of 8, XCLOSE 8 of 8... see the log; every control and planted check passes).
"Newly fires" excludes outcome checks (`PN_`, `PX_`, `PY_`, `E12_`, `XCLOSE_`, `B0R_`, `B0V_`), which a mutation may flip and which are printed apart.

| mutation | what it breaks | newly fires (computed in development, proxy grid) |
|---|---|---|
| `dep_eps` | departure criterion × 10 | B0CTRL, B0PL, CTRL323, CTRLIND, FRZ, MONO, PL2, PRD_REF, PRD_WJ |
| `eps_swap` | the smaller new ε reads the larger one | DEPX, MONO |
| `speed_t1` | the speed read at t_dep(1e-3), not t_dep(ε) | B0CTRL, B0PL, CTRL323, CTRLIND, PL2, PRD_REF |
| `wj_swap` | M₊ and M₋ swapped in WJ | CTRL323, PRD_WJ |
| `coef_c` | prediction with c × 0.8 | CTRL323, CTRLIND, PL2, PL4 |
| `m0_shift` | M₀ = 0.223095 | CTRL323, CTRLIND, FRZ, PL2, PL4 |
| `no_rscale` | prediction without the r_th factor | CTRL323, CTRLIND, PL2, PL4 |
| `drop_pt` | e12 dropped from every fit | CTRL323, CTRLIND, FRZ |
| `e12_keep` | the "without e12" fit keeps e12 | CFG, CTRLIND |
| `v3_sign` | B0's offset added, not subtracted | CTRL323, CTRLIND, PL2 |
| `b0_stale` | V3 uses B0 at ε = 1e-3 for every ε | CTRL323, CTRLIND, DEPX, MONO, PL2 |
| `moves_never` | the "moves" classifier returns False | PL4 |
| `rows_cut` | the stored rows lose t < 13.5 | DEPIN, RUNS |
| `b0_scale` | B0's second-order part × 1.5 | B0CTRL, CTRL323, CTRLIND |

14 mutations, each check of the controls and planted cases is fired by at least one (CFG: `e12_keep`; RUNS, DEPIN: `rows_cut`; DEPX: `eps_swap`, `b0_stale`; MONO: `eps_swap`, `dep_eps`, `b0_stale`; B0CTRL: `b0_scale`;
CTRL323, CTRLIND: most; FRZ: `m0_shift`; PRD_REF, PRD_WJ, PL2, B0PL, PL4: see the table). `run_muts.sh` runs them two at a time. The effects were computed with the proxy grid (ε = 1.778e-3, 1.334e-3) in the role of the new ε, so
DEPIN and MONO see stored departures at 11.9 to 22.1 there; on the record the same sets are expected, and a difference is reported. The outcome checks that a mutation flips are printed apart in each log (`mut/*.log`).
`ind344.py`'s mutations (`no-sub`: V3's subtraction dropped; `one-eps`: every ε read at 1e-3) are run against the development output (`ind344_*.log`, effects below).

### Stop conditions and logs

A single analysis not finished in 2 h of wall time (the shared Mac's load average is about 120; the development run took 6 min) is stopped and reported. Every log is kept; reruns are numbered.
`dev/`: `analyze_dev.1.log` (the baseline; its code differs from the final only by an early exit of a mutated run whose readings fall outside the stored rows), `mut/` (the 14 mutations of the table, `exits.txt`), `ind344_*.log`.

### The independent reader's mutations (computed on the development output, proxy grid)

`python3 ind344.py dev/analyze_dev.1.log --eps=0.001778,0.001334` (`scripts/run_ind.sh`): K1, K2, K3 pass, worst 6.2e-7, 3.5e-7, 3.0e-7 (bar 5e-6 each). `--mutate=one-eps` fires K1, K2, K3 (3.0e-5, 4.1e-5, 3.2e-5).
`--mutate=no-sub` does **not** fire (4.1e-6, 4.0e-6, 5.4e-7 against 5e-6): V3's subtraction is −1.4ε² in r_th, 2e-6 to 4e-6 at the proxy ε and 1.3e-7 and 1.4e-8 at 3e-4 and 1e-4. `no-sub` is therefore declared blind on
the record: K1 to K3 cannot see V3's subtraction at the new ε (nor can the scan's own REF-V3 against REF differ there by more than a few 1e-7); `one-eps` is the mutation that fires. The bar was not moved after this was seen.

### Declared record procedure

1. Commit this file and push the raw clone. 2. `settled_mass_eps_below.py analyze --part=record` (log `record/analyze_record.1.log`), exit 1 expected (outcome checks fail by data; every control and planted check must pass:
a control that fires stops the work until the cause is known). 3. `ind344.py record/analyze_record.1.log --eps=0.001,0.0003,0.0001`. 4. The 14 mutations on the record (`run_muts.sh record/mut record record/analyze_record.1.log`) and the
`one-eps` mutation of `ind344.py`. 5. The figure (`eps_below_graph.py`, graph-data skill). 6. The note. A mutation whose record effect differs from the declared set is reported, not edited.

## Stage 2: the record (written after the runs)

Code: `settled_mass_eps_below.py` at 200864a (record 1: the output of record); bce6735 only skips the post hoc block in mutated runs. The note, the output and the figure's numbers are of the same functions.

| log | what |
|---|---|
| `record/analyze_record.1.log` | the record: `analyze --part=record`, 807 s, exit 1: 82 checks, 50 fail, all outcome checks (PX 16 of 16, PY 16 of 16, E12 6 of 8, XCLOSE 8 of 8, B0R and B0V 4 of 4); the 14 controls and planted checks pass |
| `record/ind344_base.log`, `ind344_no-sub.log`, `ind344_one-eps.log` | the independent reader at ε = 1e-3, 3e-4, 1e-4: K1, K2, K3 pass (worst 3.6e-6, 2.9e-6, 4.9e-8; bar 5e-6); `no-sub` passes (blind, declared); `one-eps` fires K1, K2, K3 (1.95e-3, 1.95e-3, 1.9e-5) |
| `record/mut/` | the 14 mutations on the record (`exits.txt`): all 14 exit 0, each newly fires exactly its declared set |
| `record/route_state.1.log`, `route_state.2.log` | post hoc (not in stage 1): 1 stopped on a `KeyError` (stored rows are not on round t), 2 is the result |
| `record/b0_floor.1.log` | post hoc (not in stage 1): B0's reading at h = 0.02, 0.01, 0.005: the excess over −1.41 ε² and −3.24 ε² at 3e-4 and 1e-4 scales as h² (ratios 3.9 to 4.0) |
| `record/graph.1.log`, `graph.2.log`, `graph.3.log`, `eps_below.svg` | the figure: 1 and 2 were redrawn (y range, the 5e-2 points off the axis); 3 is the figure |

Result: no criterion of stage 1 was moved. A correction to stage 1: its baseline sentence says "PX 24 of 24"; the baseline's 32 failures are PX 16 of 16, E12 8 of 8 and XCLOSE 8 of 8.
