# I245-dh610: a second double-null code run on [SH02]'s Table I data, planted Tangherlini first

Machine dh610-fedora (Fedora, Linux 7.3.3, 20 threads shared with other projects), Python 3.14 (`negative-mass-venv314`), numpy 2.5.4, scipy 1.18.1, numba 0.68.1, one thread per
process (`NUMBA_NUM_THREADS=1`), `nice -n 10`, at most 4 processes. Issue https://github.com/nmoinvaz/negative-mass/issues/245 ("Read Shinkai–Hayward's threshold mass
with a second code on their own data (#41)"). Worktree `~/Source/negative-mass-i245`, branch `wip/i245-sh02-second-code`, from main at 756d063. Code:
`notes/wormhole_evolution/sh02_second_code.py` at **16ea4e6** (the code of record; first commit 31365c7). This README is written before the runs of record. Status words as in AGENTS.md:
every mass here is *numerical evidence*. No sentence claims novelty.

## Question and plan

#41 finds the settled mass 0.2231 a (family S; [SH02]'s own data give 0.2232 to 0.2603 at the end of its zoom chain) and does not reproduce [SH02]'s Table I values 0.296 to 0.42.
Its *conjecture*: [SH02]'s uniform grid (9601 points over x⁺ ∈ [0, 20]) cannot resolve a horizon whose e^{−f} is 1e3 or more at their reading points x⁺ = 12, 16, 20, so their E is
not a resolved horizon's. #41's own test of it used #41's kernel and lost the horizon at e^{−f} ≈ 100 to 140. This issue repeats the test with a second code, independent of
`dn.py`, on a uniform grid of [SH02]'s size, and reads E(x⁺, x⁻) at x⁺ = 12, 16, 20 as their Fig. 7 does.

## What is built, and what it shares with the first code

`sh02_second_code.py` (one file; imports numpy, scipy, numba only; no import of `dn.py`, `checks.py`, `settled_mass.py`, `threshold.py`).

- **Equations** (D = 4, one ghost field in [SH02]'s normalization R_ab = −2∂_aφ∂_bφ; derive.py Part B read as equations, and [SH02] (2.4) to (2.8)):
  r₊₋ = −(r₊r₋ + e^{−f}/2)/r, f₊₋ = −(2r₊r₋ + e^{−f})/r² − 2φ₊φ₋, φ₊₋ = −(r₊φ₋ + r₋φ₊)/r, E = r/2 (1 + 2e^f r₊r₋), constraint r₊₊ + f₊r₊ = rφ₊² (monitored in the
  ray data, not enforced in the evolution).
- **Scheme.** First-order dual-null system: state per node (r, f, φ, r₊, r₋, f₊, f₋, φ₊, φ₋). A node N is updated from W (x⁺ − h) and E (x⁻ − h) in two trapezoid routes: along x⁺
  from W (r, f, φ with the x⁺-derivatives; r₋, f₋, φ₋ with the mixed equations) and along x⁻ from E (r, f, φ with the x⁻-derivatives; r₊, f₊, φ₊ with the mixed equations);
  r, f, φ at N are the mean of the two routes; the right-hand sides at (W + N)/2 and (E + N)/2 are iterated `nit` = 4 times (nit = 8 changes M_c by 6e-10, check NI). The
  structure follows [SH02] Sec. II B (their steps 1 to 5); `dn.py` is described in #39's README as a cell update (predictor plus one corrector) on (r, f, φ); its source was not read. The two-route gap is the integrability residual (reported).
- **Data.** Both rays by RK4 from the corner (8 substeps per cell) with f = 0, from [SH02] (2.35), (3.1): ℘₊ = a/√(2a² + (x⁺)²) + c_a exp(−c_b(l − c_c)²), l = x⁺/√2, c_c = 3
  (variant `l`, as (3.1) is printed; #41's reading); variant `x` puts the Gaussian in x⁺ (the sentence "the pulses will hit the wormhole throat at x⁺ = x⁻ = 3"); the other ray is the
  static wormhole. Table I's six rows were read from the paper's PDF (sha256 04ae107d…, the same file as #41's): (c_a, c_b, E₀, x⁻_H, M) = (−1e-4, 3, 4.39e-5, 8.42, 0.296),
  (−1e-3, 3, 4.38e-4, 6.98, 0.310), (−1e-2, 3, 4.32e-3, 5.64, 0.325), (−1e-1, 3, 3.70e-2, 4.46, 0.420), (−1e-1, 6, 2.60e-2, 4.82, 0.38), (−1e-1, 9, 2.12e-2, 4.90, 0.35). E₀ here is
  E(20, 0) minus the static value, from the ray data (D1: 0.962 to 0.966 of theirs; the 3.4 to 3.8 % shortfall is #41's finding too; E(20, 0) = 0.035, so it is 1.6e-6 in E, the size of a 1e-5 tolerance's error: a possible cause, not tested).
- **Shared with the first code:** the field equations; [SH02]'s data definition (the runner read `settled_mass.py` lines 819 to 950, the `sh02_rays` and `SH02_ROWS` of #41, before writing the data code; the
  ray integrator was written from (2.4), (2.35), (3.1) and is checked against the closed form, D0); the Gaussian-in-l choice (checked here independently through E₀: variant `l` gives
  0.962 to 0.966, variant `x` 0.83 to 0.88, `dev/scripts/e0_variants.py`); numpy, numba. **Shared with neither:** no code, no cell update, no grid, no horizon finder, no mass formula.
  The cross-check against #41 (RC3, RC4) reads #41's `sh02_h0.005.json` from its raw folder, read-only.

## The reading, declared

The grid is uniform in x⁺ and x⁻ with Δ = 20/N (N = 9600 is [SH02]'s 9601 points), x⁺ ∈ [0, 20], x⁻ ∈ [0, 10] ([SH02] judge fates at x⁻ = 10), **no zoom, no excision of large e^{−f}**. Cells
whose r ≤ 0 or whose values are not finite are dead (with their future); nothing else is cut.

- **R1, the common point (primary; this is what Fig. 7 reads).** The three curves E(x⁺, x⁻), x⁺ = 12, 16, 20, at the grid nodes. x_c is the node of the minimum of the spread
  (max − min)/mean over the nodes where all three are finite (window [0, last live node of the earliest-ending column]); M_c is the mean of the three there. The estimator range [M_lo, M_hi] is the range
  of that mean over the consecutive nodes whose spread is at most max(1e-3, 2 × the minimum). It is *an estimator range*: the minimum is flat where the curves merge and E rises there. It is not a bound
  and not a fit spread. [SH02]'s caption: "the energy for different x⁺ coincides at the final horizon location x⁻_H … M = E(∞, x⁻_H)".
- **R2, the last live node** of each column (E there, x⁺ = 12, 16, 20), the value the unresolved layer produces. Reported, not a mass.
- **R3, the apparent horizon** (first + to − zero of r₊ along x⁻ in each column). On a uniform grid it is not found at x⁺ ≥ 12 (the table says how many columns).
- **R4, #41's chain** (settled M_AH, x⁻_H of `sh02_h0.005.json`) for the cross-check.

Secondary runs, reported: **S1** [SH02]'s excision rule (a node is cut with its future if |ϑ±| = 2|r±| or e^{−f} exceeds 25; `--exc=25`); **S2** the Gaussian in x⁺ (`--variant=x`); **S3**
nit = 8.

## Grids of record

Primary: N = 800, 1600, 3200, 4800, 6400, 9600, 19200, 38400, 76800 (801 to 76 801 points; [SH02]'s Fig. 2 grids 801, 1601, 3201, 6401, 9601 are N = 800, 1600, 3200, 6400, 9600; 19200 to 76800
are 2, 4, 8 times finer than theirs), six rows each (variant `l`, no excision, nit 4). S1 and S2 at N = 9600 and 19200, S3 at N = 9600. A run not finished in 2 h of wall time is stopped
(`timeout 7200`) and reported. Pilot: the heaviest runs (N = 76800) are launched first; development estimates 20 min for row 0.

## Planted cases and controls (in `planted`, 10 checks; each also runs under every equation mutation)

| id | what | bar (set from the development runs, ~3 times above the observed value) |
|---|---|---|
| D0 | ray data against the closed static wormhole r = √(1 + l²), a, b, u, v, φ, q, p | max error ≤ 1e-12 (observed 5e-14) |
| D1 | E₀ of the six rows against Table I | each ratio within 5 % (observed 0.962 to 0.966) |
| ST | static Ellis wormhole, x⁺ ≤ 6, x⁻ ≤ 3, h = 0.04, 0.02, 0.01 | orders of max error in r and E in [1.75, 2.25] (observed 1.98 to 1.99) |
| PL1a | **planted Schwarzschild**, M = 0.3, f = 0 on both rays of the corner r = 1, r₊ = 0.5, x⁺ ≤ 4, through its horizon (x⁻_H = 1), h = 0.02 … 0.0025: E = M | max \|E − M\| ≤ 1e-3 at h = 0.0025 (observed 3.1e-4), in the exact-regular region r ≥ 0.3, e^{−f} ≤ 20 |
| PL1b | same run: r, f, E against the exact (Kruskal) solution | orders in [1.75, 2.25] (observed 1.93 to 2.14) |
| PL1c | same run: apparent horizon at x⁻_H, r = 2M, E = M | at h = 0.0025: 1e-4, 3e-4, 2e-4 (observed 3.0e-5, 9.5e-5, 5.9e-5) |
| PL2a | **planted Schwarzschild on [SH02]'s grid size** (M = 0.3, r₊ = 1/√2 on the ray, x⁺ ≤ 20, N = 4800, 9600, 19200; exact e^{−f} on the horizon 1.3e7, 4.2e8, 7.2e8 at x⁺ = 12, 16, 20): E at n nodes before the last live node of each column | ≤ 1 % at n ≥ 5 and ≤ 0.1 % at n ≥ 20 (observed 0.37 %, 0.029 %) |
| PL2b | same runs: the last live node itself | reads E above M by ≥ 3 % (observed +4.5 % to +51.7 %: the unresolved-layer overshoot; this is why the reading is R1 and not R2) |
| PL3 | exact dynamical ghost solution (Roberts, r² = a(x⁺² + x⁻²) − x⁺x⁻, f = 0, a = 3/4), h = 0.04 … 0.005 | orders in [1.75, 2.25] for r, φ, E, f; E error ≤ 3e-5 at h = 0.005 (observed 1.0e-5) |
| RD | the reading R1 on planted curves with a known crossing (4.25, 0.25) that then end in garbage | x_c within half a node, M_c to 1e-12, M_c inside the range |

## Checks on the runs of record (`read`) and results that are not checks

| id | check | bar |
|---|---|---|
| D2 | the stored runs carry Table I's E₀ in each row | within 5 % |
| RC1 | a common point exists at N = 9600 | spread at x_c ≤ 1e-2 in all six rows (observed ≤ 7e-4) |
| GR | **the grid-size mutation** N = 9600 → 4800 changes M_c | relative change ≥ 3e-3 in every row (observed 0.8 to 1.8 %) |
| RC3 | cross-check against #41's chain at the finest N: E on a column is at most M_AH (first law, ∂₋E = ½e^f ℘₋²ϑ₊ ≥ 0 outside the apparent horizon) | M_c − M_chain in [−0.01, +0.002] in all six rows |
| RC4 | cross-check: x_c against the chain's x⁻_H at the finest N | within 0.05 in rows 1 to 5 (row 0's x⁻_H depends on the truncation seed p*ₕ(h), which differs between the codes) |
| NI | nit = 8 against nit = 4 at N = 9600 | M_c within 1e-7 (observed 6e-10; first set at 1e-4, tightened before the runs of record) |

Results reported, not checks: **AC1** M_c within 5 % of [SH02]'s six values (the acceptance criterion; a mismatch is stated, and does not make `read` exit non-zero); **TR** M_c against N
(monotone or not, row by row); table C (R2, the last live node, against N); S1, S2 tables; x_c against [SH02]'s x⁻_H.

## Mutations, with their effects computed in development (`dev/`, logs `*_dev03.log`, `*_dev05.log`; each fired set equals its declared set)

| mutation | what it breaks | checks that fire |
|---|---|---|
| `sphere_coef` | r₊₋ coefficient (n − 1) → n | PL1a, PL1b, PL1c, PL2a, PL2b, PL3, ST |
| `f_coef` | the geometric term of f₊₋ doubled | PL1a, PL1b, PL1c, PL2a, PL3, ST |
| `ghost_sign` | ghost → normal field in f₊₋ | PL3, ST (the vacuum plants are silent by design: φ = 0) |
| `scalar_coef` | φ₊₋ coefficient n/2 → n | PL3, ST (silent in vacuum) |
| `mass_coef` | E = r/2 (1 + 2e^f r₊r₋) → r/2 (1 + e^f r₊r₋) | D1, PL1a, PL1b, PL2a, PL3, ST (PL1c is silent: E = r/2 where r₊ = 0; PL2b silent: the overshoot stays) |
| `window` (`planted`) | R1's window ends at x⁻ = 2 | RD |
| `window` (`read`) | same, on the runs | GR, RC1, RC3, RC4 |
| `grid_ignored` (`read`) | the N = 4800 run replaced by the N = 9600 run | GR |

## Changes made during development (before the runs of record), in order

1. First planted Schwarzschild comparison included nodes beyond the singularity (NaN). The mask became the exact-regular region (r_exact ≥ 0.3, e^{−f}_exact ≤ 20).
2. PL2a/PL2b were added after the first run of the planted Schwarzschild on [SH02]'s grid size showed E reading +15 to +24 % high at the last live node (`dev/scripts/t5.py`, `t6.py`, `t10.py`); the
   bars are set from those numbers.
3. The reading R1 was first tried on x⁻ ∈ [2, end] (`t9.py`); the declared window is [0, last live node], which gives the same x_c and M_c in the six rows at N = 4800, 9600 and 19200 (the N both development readings share; `dev/scratch_logs/t9_N*.log` against `dev/read_dev05.log`).
   The six rows were looked at in development at N = 600 to 38400 (`dev/scratch_logs`), with and without excision, before R1 was declared. R1 was chosen from the caption of Fig. 7, not from
   Table I's numbers, and no alternative reading is selected: R2, S1, S2 are reported beside it.
4. The estimator range [M_lo, M_hi] was added after a development N = 38400 run showed M_c non-monotone in N (row 3: 0.2584 at N = 19200, 0.2551 at 38400; row 4: 0.2486, 0.2432): the minimum of the
   spread is flat there and E rises about 0.75 per unit x⁻. M_c itself is unchanged by it.
5. Bars RC3, RC4, GR, NI, PL1, PL2, PL3 were set after the development runs `runs_dev01` (N = 1600 … 19200), as the observed values allowed (~3 times above them), not before them; NI was tightened from 1e-4 to
   1e-7. `RD1` was renamed `D2`.
6. The `dev02` logs were made by an unpatched file (the patch script aborted on a bad anchor): `declared []` in them is that. `dev03` is the patched code. Same firing sets.
7. S1 (excision at 25) and S2 (Gaussian in x⁺) were added to see whether [SH02]'s printed numbers could come from their excision rule or from the x⁺ = x⁻ = 3 reading of the pulse; both are reported, neither is chosen.

## Limits (declared)

- D = 4, [SH02]'s six rows, one second code. Their scheme is not available; this code follows their described step structure, not their source. A match or a mismatch is about this code on their data.
- E on a column near the layer is accurate to the planted bias of PL2a (≤ 0.37 % at 5 or more nodes before the last live node); closer to the layer it is not (PL2b).
- The uniform grid never contains the horizon at x⁺ ≥ 12 for these data (e^{−f} on it 1e7 and more by the planted count); R3 is expected empty.
- x⁻ ≤ 10, as [SH02]'s judging line; row 0's horizon at x⁻ ≈ 8.3 is inside it at every N.

## Files

`dev/` (development logs: planted, mutation, read; `runs_dev01` = 48 runs, N = 1600 … 19200, S1, S2, S3 at N = 9600; `scripts/` the scratchpad scripts t1 … t10, `e0_variants.py`;
`scratch_logs/`), `scripts/` (`run_jobs.sh`, job lists, the launch command), `runs/` (the runs of record: one `.json` and `.npz` per run, logs `runs_logs/`), `mut/` (mutated analyses of record).

## Launch log

- 13:14 first launch of the runs of record: the transient unit ended at once with no run started (the job file was given as a relative path and a user unit does not start in the launcher's
  directory; `journalctl --user -u nm-i245-rec`). No output was written. The launcher now passes absolute paths.

## Runs of record

Code: `planted`, `run`, `read` at 16ea4e6 (the later 57113ff adds the report commands `coincide` and `graph` and changes nothing else; `git diff 16ea4e6 57113ff` touches only the docstring, `coincide_cmd`, `graph_cmd` and the dispatch).

| what | unit / command | exit codes |
|---|---|---|
| 84 runs (`scripts/jobs_record.txt`): the primary set N = 800 … 76800 × six rows (54), S1 and S2 at N = 9600 and 19200 (24), S3 at N = 9600 (6) | `nm-i245-rec` (transient user unit, `scripts/launch_record.sh`, 4 processes, nice 10, `timeout 7200` per run), 13:15 to 13:46 | 84 of 84 rc = 0 (`runs_logs/rc.txt`); none stopped |
| `planted` | `runs/planted_record.log` | 0 (10 of 10 pass) |
| `read` | `runs/read_record.log` | 0 (6 of 6 pass; AC1 0 of 6, TR 0 of 6, as results) |
| `coincide` | `runs/coincide_record.log` | 0 (report; added after the runs of record) |
| the eight mutated analyses | `mut/*.log`, `mut/analysis_rc.txt` | 8 of 8 rc = 0, each fired set equals its declared set |

Wall time per run of the primary set (one thread, load 14 to 24 of 20 from other users):

| N | runs | wall (s) | total (s) |
|---|---|---|---|
| 76800 | 6 | 621 to 982 | 4699 |
| 38400 | 6 | 168 to 275 | 1274 |
| 19200 | 6 | 44 to 70 | 322 |
| 9600 | 6 | 10 to 15 | 76 |
| 6400 | 6 | 4 to 7 | 33 |
| 4800 | 6 | 2 to 4 | 19 |
| 3200 | 6 | 1 to 2 | 10 |
| 1600 | 6 | 0 to 1 | 3 |
| 800 | 6 | 0 to 0 | 1 |

The N = 76800 runs were the pilot (heaviest first): the longest took 982 s against the 2 h stop. Memory is a few MB per run (one row of state; only the three columns are kept).

## Results (the note holds the discussion)

- Planted Tangherlini recovered (PL1a to c); the grid-size mutation changes M_c by 0.8 % to 1.8 % (GR).
- M_c at N = 9600: 0.2159, 0.2145, 0.2176, 0.2502, 0.2406, 0.2356 against [SH02]'s 0.296, 0.310, 0.325, 0.420, 0.38, 0.35: 0 of 6 within 5 % (AC1).
- Mistakes of the runs of record: the first launch (see Launch log). `dev02` logs (patch aborted). The README's statement that the window [2, end] and [0, last live node] agree was checked only at N = 4800, 9600, 19200.
