# I372-rpi5: #172's actual-solution step checked with #347's independent code, N = 0 integrated at 40 digits

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, aarch64, 8 GB, shared with choptuik-large-d), one process at nice 10, one thread.
Issue: https://github.com/nmoinvaz/negative-mass/issues/372 (checks #172's step; code of #347 and #159).
Code: worktree `~/Source/negative-mass-i372`, branch `wip/i372-conical-actual`, script `notes/warp/conical_actual_ind.py`
(commit 88fd17b). It imports `conical_closure_ind.py` (#347) and `conical_limit.py` (#159) unchanged. Python
`~/Source/negative-mass-venv314/bin/python` (mpmath 1.3.0, sympy 1.14.0).

This README is written before the run of record. Sections 1 to 5 fix the checks, tolerances and mutations; the effects of the
mutations (section 6) come from development runs that precede the run of record (logs in `dev/`). Any later edit is an amendment,
dated and listed at the end.

## 1. What is computed

u = F(x/ρ) on ds² = −dt² + (dx + u dt)² + dρ² + ρ² dφ², η = x/ρ. N = 8ρ⁶ det R₃ = 0 is a second-order ODE for F. In
t = ln η, with G = F, p = ηF′, q = η²F″ + ηF′ and ν = 1/η, N = A0 + ν²A1 + ν⁴A2 is cubic in q. The state is (G, p); q is the root of
N = 0 found by Newton from q₀ = −p²/(2Gν²) with the guard |q − q₀| ≤ |q₀|/2.

For each (F_∞, C) in (1, 0), (−1, 2), (1/3, −1), (2, 1/2):

1. Start at η = 1000 from #159's series F = F_∞ + Σ a_{n,j} ν^n T^j (T = ln η, even n), order K = 8 (the issue's K) and K = 13
   (the order #172 used). The coefficient table is #159's formal solver run here (21 entries, n = 2..12) and compared with
   #347's typed table (n ≤ 8).
2. Integrate N = 0 inward to η = 200 and η = 100 with my own integrator (section 2). Not `mpmath.odefun`.
3. F‴ by implicit differentiation of N(η, G, F′, F″) = 0 along the flow: F‴ = −(N_η + F′N_G + F″N_F′)/N_F″. The partials of N come
   from the 32-monomial expansion of det R₃ with #347's `jets_rho1` and `block_polys`.
4. ρ³O± at ρ = 1, x = η from the jets (G, F′, F″, F‴): the Ricci entries and their η-derivatives by forward-mode dual numbers (mine),
   then #347's `pair_ser` and `frob_rho1`.
5. The reference: #347's O series (`obstruction_ser(K)`) evaluated by `ser_value`, at K = 8 (typed table) and K = 13 (the table
   extended with #159's n = 10, 12 entries).
6. The mirror u = F(−x/ρ) at −x: jets (G, −F′, F″, −F‴) at −η, with F‴ also recovered by the implicit step at −η.

Acceptance (issue): relative difference of ρ³O± from the series below 1e-8 at η = 200 and 100, for four pairs and both roots.

## 2. The integrator

Gragg–Bulirsch–Stoer: modified midpoint with h² extrapolation, n_j = 2j, kmax = 10, first step H₀ = 0.25 in t, H halved on a
rejected step, error estimate the larger relative difference of the last two entries of the last extrapolation row, tolerance 1e-35. mpmath at 40 digits. State (G, p) in
t = ln η, G′ = p, p′ = q(G, p). About 2 s per pair for 1000 → 100. It shares nothing with `mpmath.odefun` or with #172's integrator.

## 3. Checks

All checks are in `conical_actual_ind.py`, exit non-zero when any listed check fails (apart from the declared one in section 5).
"Planted" means a closed-form case through the same integrator, q root and F‴ step, run before any (F_∞, C) is read.

| check | what it tests | pass criterion |
|---|---|---|
| `ode_n` | N from det R₃ equals #347's typed A0 + ν²A1 + ν⁴A2 symbolically; partials of N against central differences (relative step 1e-12) | exact; partials within 1e-18 |
| `planted_rk` | integrator on y″ = (y − t²)(cos²t − sin t) + 2, y = exp(sin t) + t², t = ln 1000 → ln 100 | relative error below 1e-33 |
| `planted_manuf` | N(η, G, F′, F″) = c(η) with c from forward-mode differentiation of N on a closed-form G: integrator, q root and F‴ step recover G, F′, F″, F‴ at η = 200 and 100 | worst relative error below 1e-28 |
| `start_series` | #159's formal table equals #347's typed table (n ≤ 8); N residual of the start series at η = 1000, relative to the monomial scale | table exact; residual below 1e-16 (K = 8) and 1e-24 (K = 13); fall-off exponent between η = 1000 and 2000 steeper than −(K_last − 2) (−6 for K = 8, −10 for K = 13) |
| `pair_planted` | the O± evaluator on the exact jets of the K = 13 series (F‴ by exact differentiation, no ODE) against #347's K = 13 series | below 1e-9 at η = 100, 200; 1e-15 at 1000; 1e-22 at 10000 (the series truncation falls with η) |
| `integrator_log` | the error estimate of every real leg (4 pairs, K = 8 and 13, two legs) | below 1e-30 |
| `actual` | the issue's acceptance with the K = 13 O series as reference: K = 8 start, N = 0 integrated, O± at η = 200, 100 | worst relative difference below 1e-8 |
| `actual_k8` | the issue's acceptance as written, with #347's K = 8 O series as reference | worst relative difference below 1e-8 |
| `start_trunc` | K = 8 start against K = 13 start: O± at η = 200, 100 | below 1e-8 |
| `f3_fd` | F‴ of the implicit step against a five-point difference of F″ along the flow (h = 1e-5 η) | below 1e-15 |
| `mirror` | {O+, O−} at −η from the mirrored jets equals {O+, O−} at +η (isometry (t, x) → (−t, −x); the labels may swap); F‴ at −η from the implicit step equals −F‴ at +η; the pair at −η against the K = 13 series | pair and F‴ below 1e-25; series below 1e-8 |
| `compare172` | my numbers against #172's printed table `conical_closure_output.txt` (jets_num, coord_num, mirror blocks) digit by digit | every printed number equal at its printed digits (10 digits; mirror 8 digits; coord_num is 8·ρ³O) |
| `eta_r` | η_R of #180's certificate (`I180-rpi5/logs/eta_table.csv`) for each pair on #180's grid is below the start η = 1000 | η_R < 1000; pairs off the grid are stated as such |

`compare172` also prints the two-digit relative-difference columns of #172's table next to mine. These are information, not a
check: they measure each side's integrator and rounding error.

The task's control on F‴ is `--mutate=f3-sign`: it flips the sign of the F′N_F term of F‴ (F the function, `F1 * NG` in the code) and must
make `actual` report a relative difference above 1e-8 at η = 100 and 200. The integrator controls are `int-loose` and `int-crude`.

## 4. The mutations

Every mutation is `python3 conical_actual_ind.py --mutate=NAME --no-controls`. A control fires when exactly its declared set of
checks fails (beyond `actual_k8`, section 5). The run of record runs all 15 as subprocesses.

| `--mutate=` | what it breaks | declared failing set |
|---|---|---|
| `ode-a1` | adds p⁶ to #347's typed A1 before the comparison with N from det R₃ | `ode_n` |
| `rk-expect` | the closed-form y expected with a 1e-30 relative offset | `planted_rk` |
| `int-loose` | integrator with kmax = 4 and tolerance 1e-10 | `planted_rk`, `planted_manuf`, `integrator_log`, `compare172` |
| `int-crude` | integrator with kmax = 3 and no error control | `planted_rk`, `planted_manuf`, `integrator_log`, `actual`, `mirror`, `compare172` |
| `man-sign` | the wrong sign of the shift derivative in F‴, manufactured problem only | `planted_manuf` |
| `f3-sign` | flips the sign of the F′N_F term in F‴ (F the function, `F1 * NG` in the code) | `planted_manuf`, `actual`, `f3_fd`, `mirror`, `compare172` |
| `f3-zero` | F‴ = 0 | `planted_manuf`, `actual`, `start_trunc`, `f3_fd`, `mirror`, `compare172` |
| `ci-frob` | #347's own `frob-rho` mutation (a wrong ρ-derivative) in `frob_rho1`, numerical evaluator only | `pair_planted`, `actual`, `mirror`, `compare172` |
| `ci-vieta` | #347's own `pair-vieta` mutation (a wrong Vieta relation for the small pencil root) in `pair_ser`, numerical evaluator only | `pair_planted`, `actual`, `mirror`, `compare172` |
| `ci-frob-shared` | `frob-rho` in the numerical evaluator and in the series pipeline that gives the reference (a fault shared by both sides) | `mirror`, `compare172` |
| `start-coef` | a₄,₁ = F(F² + 8) instead of F(F² + 7) in the start series | `start_series`, `pair_planted`, `actual`, `mirror`, `compare172` |
| `trunc-k2` | cuts the K = 8 start to its n = 2 term | `start_series`, `actual`, `start_trunc`, `mirror` |
| `mirror-sign` | does not flip the sign of F‴ in the mirrored jets | `mirror` |
| `cmp-digit` | scales my numbers by 1 + 1e-9 before the digit comparison | `compare172` |
| `etar-off` | adds 10⁴ to η_R | `eta_r` |

`ci-frob-shared` is the shared-fault control: `actual` and `pair_planted` stay silent, as they must when both sides use the same
broken step. `mirror` (the isometry) and `compare172` (#172's printed digits) catch it because neither depends on the series pipeline.

## 5. Declared failing check and what is shared

`actual_k8` is declared failing before the run. Its reference, #347's K = 8 O series, carries only the n ≤ 8 terms of the F series
and is truncated near η = 100: development runs gave a worst relative difference of 1.26e-6 at (F_∞, C) = (2, 1/2), η = 100, while the
same integrated jets agree with the K = 13 O series to 6.06e-11 (`actual`) and the K = 8 and K = 13 starts give the same O± to 1.03e-14
(`start_trunc`), so the integrated jets are not the cause. No tolerance is moved: the acceptance as written (K = 8) is reported
as FAIL, and the K = 13 reference (the order #172 used) as PASS. The baseline run therefore exits 1.

Shared with #347 and #172 (so not independent): #159's typed series and solver, the metric and Ricci expressions through
`block_polys` and `jets_rho1`, #347's `pair_ser`, `frob_rho1`, `obstruction_ser` and `ser_value`, the k/m normalization (#162),
sympy 1.14.0 and mpmath 1.3.0.

Independent of #172 (its `conical_closure.py` is not read; only its printed numbers are used): the integrator, the q root, the
F‴ implicit step, the dual-number evaluation of the Ricci entries and their η-derivatives, the K = 13 extension of #159's series, and
the mirror construction.

## 6. Development runs (before the run of record; logs in `dev/`)

| item | value |
|---|---|
| `planted_rk` | 8.88e-38 (tolerance 1e-33) |
| `planted_manuf` | 8.49e-36 (tolerance 1e-28) |
| `start_series` | N residual at η = 1000: 1.7e-18 (K = 8), 7.6e-27 (K = 13) |
| `integrator_log` | 2.78e-38 |
| `actual` | 6.06e-11 |
| `actual_k8` | 1.26e-6 (FAIL, section 5) |
| `start_trunc` | 1.03e-14 |
| `f3_fd` | 5.58e-19 |
| `mirror` | pair 3.67e-32, F‴ exact, series 6.06e-11 |
| `compare172` | 76 of 76 printed numbers equal |
| `f3-sign` on `actual` | relative differences 0.5 to 18 (O+) and 7.5e-5 (η = 200), 3.0e-4 (η = 100) (O−), all above 1e-8 |

Findings and changes during development, kept for the record:

- `ode_n` partials with an absolute step of 1e-12 gave 2.4e-19; the step is now relative (1e-12), giving 4.6e-24 against the tolerance 1e-18.
- `start_series`: the N residual relative to the monomial scale falls like ν^K_last, not ν^(K+2). The criterion was rewritten to the
  residual limit and the exponent above before the run of record.
- `compare172` first run: 2 of 76 printed numbers differed, both in coord_num. #172's coord_num block builds O from the exact jets of the
  K = 13 series, not from the integrated flow. The check now takes that route for coord_num and mirror (`series_jets_o`) and the integrated
  flow for jets_num. This changed my reading of #172's table, not a tolerance.
- The inward error amplification of N = 0 is about e^(2Δt) ≈ 100 over 1000 → 100.
- Two-digit relative-difference columns of #172's table: the O+ column matches mine to 2 digits; its O− column is 2 to 3 orders larger
  than mine (for example 3.6e-15 against 4.1e-18 at (1, 0), η = 200). No printed O or series digit differs. The cause is not examined
  (its code is not read); #172 states an `odefun` tolerance of 1e-24 and numerical derivatives in coord_num.
- η_R: (1, 0) is on #180's grid with η_R = 45 (start η = 1000 above it); the other three pairs are not on the grid.

## 7. Layout

    README.md
    dev/                    development logs, drivers, trace_dev.csv
    record/launch_run_01.sh launcher of the run of record
    record/run_01/          run.log, run.rc, mutate_<name>.log, trace.csv, ser13.txt, script_commit.txt
    graph/                  data_graphs.py (vendored, unchanged), graph_actual.py, SVG, graph_table.txt

Reproduce from `notes/warp` of the worktree: `python3 conical_actual_ind.py --sercache=ser13.txt --trace=trace.csv` (about 25 minutes
with the controls; the first call computes #159's series, 76 s).

## Amendments

2026-11-29, after the run of record (no check, tolerance or mutation changed):

- Run of record `record/run_01`: script commit 88fd17b (`script_commit.txt`), exit code 1 (`run.rc`) by the declared failing `actual_k8`,
  wall time about 11 minutes (2 minutes for the 13 checks with #159's series computed uncached, then the 15 controls with the cached series).
- Checks: 12 of 13 pass. `actual_k8` fails as declared (1.26e-6). Numbers equal the development runs of section 6.
- Controls: all 15 fired on their declared sets only (`mutate_<name>.log`). The development effects were not changed.
- `compare172`: 76 of 76 printed digits equal; the O+ two-digit column of #172 equals mine in 16 of 16 rows, its O− column differs in 16 of 16
  rows (theirs 2 to 3 orders larger).
- A rerun of `python conical_actual_ind.py --no-controls` from `notes/warp` as quoted in `conical_actual_ind.md` reproduces the output of
  record line for line apart from timings.
- Graph: `graph/graph_actual.py record/run_01/trace.csv` writes `conical_actual_agreement.svg` and `graph_table.txt`
  (the SVG was not opened in a browser on this machine; it was checked as well-formed XML).
