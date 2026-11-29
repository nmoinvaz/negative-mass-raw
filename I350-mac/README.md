# I350-mac: the l = 0, 1, 2 ghost-sector test field of Choptuik's solution in double-double, a Rust copy of CLD's `modecount_cx` test field with the angular term

Machine: the coordinator's Mac (Apple M5), runner negative-mass-mac-i350-me. Issue: https://github.com/nmoinvaz/negative-mass/issues/350.
Branch `wip/i350-ghost-dd` of nmoinvaz/negative-mass (from `wip/i36-ghost-l1`, 933e907). Files in `notes/wormhole_next/`:
`ghost_dd/` (the crate), `ghost_dd.py` (driver), `ghost_dd.sh` (queues), later `ghost_dd_table.py`, `ghost_dd.md`. This file was
written after the development runs of section 8 and before every run of record (section 9).

## 1. Decisions that bound this work

- **Pin.** choptuik-large-d (CLD) at `794247c8` (HEAD of 2026-11-28 20:14 UTC, `hp/` clean). Its `hp/` is extracted with
  `git archive` to `~/Source/negative-mass-i350-cld` (`PIN.txt` there holds the commit); the crate depends on it by path
  (package `hpkernel`) with multidouble =5.1.0 and multishoot =4.1.0 as CLD's `modecount_cx` pins them. Nothing is written in
  `~/Source/choptuik-large-d` or its raw repository. The D = 5, 6 states that live in CLD's raw repository (`T79-win/`) are
  copied beside the extract (`states/`, digests in `states/MANIFEST`). CLD's python (`.venv`, 3.13) runs `ghost_dd.py` from the
  extract's `hp/` with `PYTHONDONTWRITEBYTECODE=1`; `modecount_common.setup` and `modecount_wind.count` are imported from the
  extract, unchanged.
- **What was written.** `ghost_dd/src/test_field.rs` is a copy of `hp/modecount_cx/src/test_field.rs` (CLD's recursions with the a, c
  tangents held) plus (i) the field q = psi with x q_x = p + m, carried in the centre series, the Taylor steps and the horizon
  series with its value lane held at 0, so the background's recursion is untouched; (ii) the angular term `-(L/2) c a^2 q` in the
  p equation and `+(L/2) c a^2 q` in the m equation, L = l (l + n - 1); (iii) the unknowns (q, y = p + m) at the nodes, q_l (the
  coefficient of x^l) at the centre and q_h at the horizon (m_h = -T q_h / 2, c = 1 there), T = omega D + lambda, with the matching
  rows the mismatches of (q, y). The constraint T q + y = c (p - m) / x is algebraic and preserved along the flow (its x-derivative
  vanishes identically given x c_x = G; checked to 1e-14 at Taylor order 60, section 8). `ghost_dd/src/lib.rs` is `modecount_cx`'s
  `CSolver` reduced to `test_det`, `test_matrix`, `block_apply`.
- **l = 0 has two forms.** With `qy = false` (the default at l = 0) the crate's matrix is CLD's, bit for bit (checked below). With
  `qy = true` (l >= 1, and l = 0 under `--qy`) the unknowns are (q, y). The two determinants at l = 0 differ by det T(lambda)
  times a lambda-independent constant (column maps J_b at the K + 2 unknown blocks, row maps J_b at the K + 1 row blocks, each
  of determinant det T times a constant: net one factor det T, with det T = prod over odd k, |k| < M, of (lambda + i omega k)).
  So the (q, y) form has the extra zero of det T at lambda = i omega in U0 (the constant psi), simple; B0 and `full` have none.
- **Taylor order.** Production uses CLD's layout (kt = 36). Section 8 shows that at kt = 36 the high-harmonic content of a
  unit-vector column is not integrated exactly (the constraint is violated by up to 4e-4 relative over a block, 1e-14 at kt = 60),
  which moves ln|det| by 2e-4 smoothly with lambda but not the zeros (the l = 0 control below). Every zero found for l >= 1 is
  re-polished at kt = 60 and its shift reported (criterion C6).
- **Counting.** `modecount_wind.count` on the crate's determinant, planted zeros multiplied in by the driver (`--plant`).
  Because the count's real-axis points (17 of them, to aR = 6.7) fix only the trend, B0-only counts use `--aR=1.0 --a1=0.4
  --a2=0.6` (5 real-axis points); the box B0 does not use these edges.
- **Cost.** One determinant takes 23 s at D = 4, M = 64 on an unloaded Mac at 2 threads, 35 to 44 s at load 20 to 45. The pilot's
  B0 count at l = 1 took 30 determinants (17 of them the real-axis points that fix count's trend, 13 the edges) and 43 with the
  planted pair. The runs are in two tiers (section 5); the tier-2 runs are done as time allows and whatever is not done is reported
  as not done.
- **Float64 shortfalls to be settled** (#36, `ghost_l1.md`): its D = 4 B0 counts for l = 1, 2 depended on the harmonic truncation
  (kf 21: 0, 0; kf 41: 2, 4), D >= 8.25 was unusable, U0 and `full` gave spurious zeros even at l = 0.

## 2. Method

n = D - 2, L = l (l + n - 1), x the self-similar radius (past light cone at x = 1), tau = -ln(-t), c = alpha / a,
G = (n - 1) c (a^2 - 1), p, m CLD's null-derivative fields, y = p + m, T = omega D + lambda with D CLD's folded odd-sector
matrix on the M-point half grid. A test field psi = e^{lambda tau} q(tau, x) Y_l on the fixed background:

    x q_x = y,    T q + y = c (p - m) / x,
    x (x - c) p_x = -x T p + (G - c) p + (n/2) c y - (L/2) c a^2 q,
    x (x + c) m_x = -x T m + (c - G) m - (n/2) c y + (L/2) c a^2 q.

For l = 0 the (p, m) equations are CLD's. The multiple-shooting matrix is CLD's `test_matrix_c` (rows: the p, m rows of each
block, here q, y; columns: p1 (here q_l), the nodes' p, m (here q, y), m_h (here q_h)); its determinant, by multidouble's
complex double-double LU, vanishes at the growth rates. Poles: the horizon poles of CLD (the (q, y) form has the same horizon
solves, so the same poles).

**What is shared with CLD, and what is not.** Shared: the states, the series gate, hp's layout and segment plan, the horizon
solves, `clu_logdet`, the count and zero-location machinery (`modecount_wind.count`, `modecount_test_zeros.find`). New: the q
recursions, the angular term, the (q, y) unknowns, the centre series for l >= 1 (a separate recursion for the tangent starting at
x^l, with the background's a, c series from CLD's own value recursion run once per evaluation). The l = 0 (p, m) form is CLD's and is
the independent determinant of the l = 0 control (C0a). For l >= 1 there is no independent determinant; the checks are the flat
static solution r^l (C0c) and the l = 0 control (C1) through the shared machinery, and #36's float64 code is a different
implementation of the same equations (its bounds are compared in C5).

## 3. Environment

CLD pin 794247c8; crate commit and the digests of the extension modules (`ghostdd`, CLD's `modecount_cx` built from the extract in
`ghost_dd/target/cld_modecount_cx`), of hpkernel's extension in CLD's `.venv`, of `modecount_wind.py` and `modecount_common.py` and of the
state file are in the `-- env:` line of every log. Python 3.13.15 (CLD's), numpy 2.5.4. Build: `ghost_dd/build.sh --cld`
(release, `-C target-cpu=native`, `cargo build -j 2`, nice 10): 3 min 15 s for CLD's `modecount_cx`, 2 min 30 s to 2 min 45 s for the crate.
Two processes at most, 2 threads each, nice 10.

## 4. States, layouts, contours, planted zeros

Two layouts per D (different harmonic sets M); both pass CLD's series gate in `setup`.

| D | layout 1 (production) | layout 2 | nodes K | kc, ks | omega | mu_0 (section 1.3) |
|---|---|---|---|---|---|---|
| 4 | `lowDn_D4.0000_M64` | `lowDn_D4.0000_M48` | 11 | 80, 200 | 1.823617 | -0.365120237200696 |
| 5 | `down_D5.0000` (M 48) | `m64_D5.0000` (M 64) | 10 | 60, 100 | 1.950269 | -0.4430361582119213 |
| 6 | `down_D6.0000` (M 48) | `m64_D6.0000` (M 64) | 10 | 60, 100 | 2.087795 | -0.5052240827037351 |
| 10 | `up_D10.0000` (M 48) | `modecount_state_D10.0000_M32` (CLD's resampling to M 32 by `setup(M=32)` in the extract: \|F\| 8.0e-31, series truncation 7.4e-81 and 4.7e-43, gates passed; `logs/state_D10_M32.log`) | 10 | 60, 100 | 2.492260 | -0.676124203429 |

Contours (CLD's `far` rule as #36's README section 5, from `ghost_dd.py --edges`: aLL the point of (mu_0 - 0.08, mu_0 - 0.03)
farthest from the real parts of the candidate poles, aL the point of (0.08, 0.3) farthest from them):

| D | aLL | aL | omega/2 | 1.5 omega |
|---|---|---|---|---|
| 4 | -0.4451 | 0.0800 | 0.9118 | 2.7354 |
| 5 | -0.5230 | 0.0800 | 0.9751 | 2.9254 |
| 6 | -0.5852 | 0.3000 | 1.0439 | 3.1317 |
| 10 | -0.7061 | 0.2593 | 1.2461 | 3.7384 |

B0 = (aLL, aL) x (-omega/2, omega/2); U0 = (aLL, aL) x (omega/2, 1.5 omega); `full` = (aL, aR = 6.7) x (-1.5 omega, 1.5 omega).
Planted zeros (the driver multiplies det by (lambda - z) for each planted z, for the pair also by its conjugate):
B0: the pair -0.15 +- 0.5 i (+2); U0: -0.02 + 0.75 omega i and -0.02 + 1.25 omega i (two zeros of the upper strip, +2, no conjugates:
the box is the upper half only); `full`: the pair 1.3 +- 0.9 i (+2).

## 5. Declared criteria (fixed before the runs of record)

Tier 1 is declared as the minimum; tier 2 as far as time allows. Nothing is relaxed after seeing data. An amendment is recorded
below (section 9) with its reason before the run it affects.

| id | criterion | pass if |
|---|---|---|
| C0a | **copy**: the crate's l = 0 (p, m) `test_det` against CLD's own (`modecount_cx` built from the extract) at the rates (-0.2, 0.3), (0.1, -0.5), (-0.365120237200696, 0), (0.3, 0.7) at D = 4, M 64 | the four numbers (ln\|det\|, arg, pmin, pmax) equal bit for bit at all 4 rates |
| C0b | **structure**: the l = 0 (q, y) determinant over CLD's, divided by det T(lambda), at the same 4 rates, D = 4, M 48, kt = 60 | ln\|.\| and arg (mod pi) vary over the rates by less than 1e-9 |
| C0c | **flat space** (psi = r^l static, lambda = -l; q = x^l, y = l x^l): the centre block (q_l = 1), a Taylor block at each end of the plan and the horizon block (at n + 0.37: at even n the horizon series' solves are singular at lambda = -l), l = 1, 2, 3, at D = 4, 5, 6, 10 | every block maps the function to itself with relative error below 1e-25 |
| C0e | **cross-check against #36's float64 code** (`ghost_dd_xcheck.py`, same equations, no shared code: DOP853 on the (q, y) system; the Frobenius start of `ghost_l1.Solver`): Taylor blocks 2, 5, 8 and the centre block at kt = 60, lambda = -0.2 + 0.3 i, random complex input vectors, l = 1, 2 (and 0), at each layout-1 state | the worst relative difference below 1e-8 |
| C0d | **series orders**: det at (0.05, 0.4) and (-0.2, 0.3) with kc + 20 and ks + 50 against the layout's | \|d ln\|det\|\| and \|d arg\| below 1e-10 at l = 1 and l = 2 at each layout-1 state |
| C1 | **control (the issue's)**: the real zero mu_0 of the (q, y) form at l = 0 in the bracket mu_0 +- 0.01, Illinois to 1e-12 | \|difference from section 1.3\| <= 1e-9 at D = 4, 5, 6, 10 and each layout |
| C1b | the finder: a planted real zero at -0.17 (D = 4, L1, bracket (-0.26, -0.15), not symmetric about the zero) | returned to 1e-9 |
| C2 | **l = 0 counts**: B0 = 2 (lambda = 0 and mu_0) at each D (layout 1), U0 = 1 (lambda = i omega, the T factor) and `full` = 0 at D = 4 (layout 1), all resolved | the winding equals these |
| C3 | **planted zeros** at l = 1, 2 (and l = 0 B0): B0 pair, U0 two zeros, `full` pair | each count rises by exactly 2 (B0 at each D, layout 1; U0 and `full` at D = 4, layout 1) |
| C4 | **layouts**: each B0 count at layout 2 (l = 0 at D = 4 only; l = 1, 2 at every D) | equals the layout-1 count, resolved |
| C5 | **least-damped zero**: for l = 1 and 2 at each D, layout 1: B0-type boxes (aLL', aL) x (-omega/2, omega/2) with aLL' = -2.0 (one count), then the box narrowed by counts (cached evaluations) until the zeros of the pair are bracketed to 0.1 in Re, then located by Delves-Lyness (`modecount_test_zeros.find`, planted control) and polished | the zero found is converged, inside its box and within 1e-3 of its power-sum estimate; the planted control found to 1e-8 |
| C5b | its error: the same zero at layout 2 | the two Re differ by the quoted error (an estimator range over two layouts, not a bound); compared with #36's float64 brackets (D = 4: l = 1 Re in (-2.0, -1.2); l = 2 pairs in (-2.0, -1.2) and (-0.65, -0.4451)) and bounds (D = 5, 6: none with Re > mu_0 - 0.08 in B0) |
| C6 | **kt**: every located zero re-polished at kt = 60 | shifted by less than 1e-9 |
| C7 | **candidate**: #36's zero near 0.16 + 0.81 i (D = 4, l = 1): B0-type boxes (aLL, 0.30) x (-omega/2, omega/2) with aLL = -0.4451, counts at layouts 1 and 2 | present (the count exceeds B0's by 2) or absent at both layouts; the same answer at both |
| C8 | **floor** (CLD #838): every matrix entry (real and imaginary parts, hi and lo) moved by a random relative 2^-106 (uniform, 10 draws), the determinant of the moved matrix by the same complex LU (`cdet`), at mu_0 +- 1e-4 (l = 0, the (q, y) form) at the layout-1 state of each D, and at the neighbourhoods of the located zeros | the sign of Re det holds in all 10 draws at every point (real points), and the phase of det at the others moves by less than 1e-6. The same at relative 2^-40 (tier 2) gives the sensitivity \|d ln\|det\|\| / rel, reported, not a criterion |
| C9 | each check has a `--mutate=` (or option) whose effect was computed in a development run (section 6) | every mutation makes its check fail |

Tier 1 (queues A and B of `ghost_dd.sh`): C0a, C0b, C0c, C0d, C0e, C1, C1b, C2 (B0 at all D), C3 and C4 for B0 (all D, l = 0, 1, 2 at
layout 1; l = 1, 2 at layout 2; l = 0 at layout 2 at D = 4), C8 at mu_0 (relative 2^-106), C9.
Tier 2 (queue C: the wide boxes aLL = -2.5 at both layouts, the candidate box, the floor's sensitivity at 2^-40; queue D: U0 and `full` at D = 4,
layout 1, l = 0, 1, 2 with planted zeros): C2 (U0, `full`), C3 at U0 and `full`, C5's counts, C7, and then C5's location of
the zeros found, C5b, C6 and C8 at located zeros, by `ghost_dd.py --zeros` in boxes the wide counts bracket (a script written after those counts, not
declared further here: its results are reported with their boxes).
The wide boxes B(aLL = -2.5) have the same aL and Im range as B0; their count N_w is the number of zeros with Re in (-2.5, aL). A count
that rises above the narrow B0's count is reported as zeros in (-2.5, aLL) with |Im| < omega/2; nothing is concluded about their position
beyond what the located zeros show. U0 plants are two zeros of the upper strip (`--plantu`), the B0 and `full` plants pairs (`--plant`:
the zero and its conjugate, as CLD's `--plant`).

### Resolution rule for the conjecture (l >= 1 decays faster than l = 0)

At a D where C0, C1 and C2 hold and the B0 counts for l = 1 and 2 at (aLL, aL) are 0 at both layouts with their planted pairs
counted: **no l >= 1 zero with Re > mu_0 - 0.08 and |Im| < omega/2** (numerical evidence, two layouts, no formal bound). With C5/C5b the
least-damped zero in B0 is quoted with its two-layout spread. A count that differs between the layouts is not a count at that D: the
verdict is 'not resolved' there. The conjecture is **refuted at D** only if a located l >= 1 zero has Re > mu_0 and is the same
zero at both layouts. Nothing is said about |Im| > omega/2 except where C2/C3's U0, `full` runs were done (D = 4), nor about
l >= 3, nor Re > aL.

## 6. Mutations and their computed effects (development runs, before this README)

Rust (`--mutate=NAME`, `ghost_dd.py ... --flat`, l = 1, D = 4 M 64; the unmutated check: 1.0e-27 at l = 1, 1.3e-27 at l = 2):

| mutation | what it breaks | worst relative error of the flat check |
|---|---|---|
| `noL` | L = 0 under the l label (the l = 0 equations with the l start) | 1.00 |
| `signL` | the angular term with the wrong sign | 7.05 |
| `signT` | T -> -T in the map (q, y) -> (p, m) and in m_h = -T q_h / 2 | l = 1: none (4e-27: at lambda = -1 the difference p - m drops out of y' since (T + 1)(p - m) = 0); l = 2: 5.5; l = 3: 0.81 |
| `noqrec` | the -k q_k term of x q_x = y dropped in the Taylor and horizon recursions | 0.15 |
| `noterm` | the centre series started at x^(l+1) | 0.99 |

(C0e's own effects: section 8.)

(C0c is therefore also run at l = 2 and 3 for `signT`.) The other checks:

| check | breakage | effect |
|---|---|---|
| C0a | CLD's rate moved by 1e-13 (`--shift=1e-13`) | the four numbers differ: DIFFERENT, exit 1 (`dev_mut_C0a_shift.log`) |
| C0b | the det T factor left out | the spread of ln\|ratio\| is the variation of ln\|det T\| over the rates, 0.193 against 6.3e-13 with it (`dev_control0_D4_M48_kt60.log`) |
| C1 | `--mutate=signT` at l = 0 (T -> -T in the map from (q, y), and m_h = -T q_h / 2) | no sign change in mu_0 +- 0.01: the zero is lost, exit 1 (`dev_mut_C1_signT.log`) |
| C3 | the planted pair (1.3 +- 0.9 i) outside B0 | the count does not rise (0), exit 0 but the criterion "+2" fails (`dev_mut_C3_plant_outside.log`) |
| C8 | the relative size 1e-6 instead of 2^-106 (D = 4 M 64, mu_0 - 1e-4) | sign flips in 4 of 10 draws, max \|d ln\|det\|\| 2.8, sensitivity 2.8e6 per unit relative change (`dev_mut_C8_rel1m6.log`); at 2^-106 the effect is below the output's resolution (`dev_floor_D4_M64_l0.log`: no change in ln\|det\| or arg) |
| C1b | the finder's tolerance 1e-3 (`--tol=1e-3`) | -0.1695465 against -0.17, difference +4.5e-4, exit 1 (`dev_mut_C1b_tol.log`) |
| C0d | a short series, `--kc=8` (the check's base layout; it is compared with kc = 28) | \|d ln\|det\|\| 81, \|d arg\| 0.55 at lambda = 0.05 + 0.4 i, exit 1 (`dev_mut_C0d_kc8.log`); the check is blind to the operator (a changed operator does not make it fail), it tests the series orders only |

## 7. Not covered

|Im lambda| > omega/2 except D = 4 (U0, `full`, tier 2); Re lambda > aL for l >= 1 except the C7 box; l >= 3; D other than 4, 5,
6, 10; the other parity sector (the line Im lambda = omega); a rigorous bound: an error bar here is the spread over two
layouts of the same estimator, not an enclosure. The count machinery, the horizon poles and the series gate are CLD's.

## 8. Development runs (before this README; logs in `logs/dev_*`)

- Build: CLD's `modecount_cx` from the extract 3 min 15 s; the crate 2 min 30 s (`logs/build_*`).
- **Copy (C0a), D = 4 M 64:** at (-0.2, 0.3), (0.1, -0.5), (-0.365120237200696, 0), (0.3, 0.7) the crate's (p, m) `test_det` equals
  CLD's at all four rates, bit for bit (`dev_control0_D4_M64.log`); 23 to 29 s per determinant.
- **Structure at kt = 36 (C0b's data):** ln|(q, y) / CLD| - ln|det T| = 76.585248403382, 76.585424498934, ... a spread of 4.5e-4 and a
  phase spread of 3.0e-4 over the four rates: the two forms agree on the zeros but not in the absolute value of det at kt = 36.
  Diagnosis: for a random unit-vector column the constraint T q + y - c (p - m) / x is violated over a block by 8e-10 (block 1),
  1e-4 (block 5), 4e-2 (block 10) at kt = 36 and by 2e-14 at kt = 60; the (q, y) flow of #36's float64 code differs from
  the Rust flows by the same amounts. The Taylor series at kt = 36 truncates the high harmonics of such a column, as CLD's
  (p, m) flow does as well, bit for bit the same. That affects the matrix's high-harmonic directions only (the physical modes are
  smooth: mu_0 below is found to 1e-15).
- **mu_0 (C1) at D = 4, M 64:** the (q, y) form at l = 0 gives -0.3651202372007, difference from section 1.3 -1.3e-15, in 7 evaluations
  (`dev_mu0_D4_M64_qy.log`; 255 s).
- **Flat checks (C0c) at D = 4, M 64:** l = 1, 2, 3: centre 3e-33, Taylor 1e-32 and 1e-29, horizon (n + 0.37) 1e-27; at the state's own n the
  horizon block at l = 1 fails with 0.96, because lambda = -l is a pole of the horizon series at even n (kappa_kk + lambda = 0 at kk = l - 1 + n/2): the test is run
  at n + 0.37 (`dev_flat_*`).
- **Cross-check (C0e), D = 4 M 64, kt = 60** (`dev_xcheck_D4_kt60.log`): l = 0, 1, 2: Taylor blocks 2, 5, 8 against DOP853 3e-13 to 7e-13
  (so the angular term, with c and a^2 from the background, agrees with #36's equations to the float64 side's accuracy), the centre block
  against the Frobenius start 3e-13 (l = 0), 1e-13 (l = 1), 4e-14 (l = 2; ghost_l1's start omits the factor x^l, applied here).
  Mutated (l = 1, block 2 and the centre block): `noL` 7.6e-2 and 1.6e-1, `signL` 1.3e-1 and 2.8e-1, `noterm` 3e-13 and 0.99.
  At the state's kt = 36 the same comparison differs by 3.5e-8 (block 2), 4.9e-5 (block 5), 9.4e-4 (block 8) in q for l = 0 (the high harmonics of a random column).
- **Mutations** of section 6: `dev_flat_*_mut*`.
- **Pilot count**, D = 4 M 64, l = 1, B0 (aLL -0.4451, count's default real axis to aR = 6.7), `dev_cnt_D4_M64_l1*.log` (section 8a).
- **Planting bug found and fixed in the pilot.** The first planted run multiplied det by (lambda - z) only; B0's winding assumes
  conjugate symmetry, and gave 1.693 -> 2 (not an integer: the sign that it was not a count). The driver now multiplies by (lambda - z)
  (lambda - conj z) for `--plant`, as CLD's, and by (lambda - z) alone for `--plantu` (a single zero of the upper strip, for U0). The first
  run's cache and log are kept as `*.single_zero_bug`.
- **Floor (C8) at 2^-106,** D = 4 M 64 l = 0 (q, y), mu_0 -1e-4 and +1e-4: ln|det| and arg unchanged in all 10 draws (below the output's resolution);
  at 1e-6 the sensitivity is 2.8e6 per unit relative change, so the 2^-106 test moves ln|det| by 3e-26.
- **Finder control (C1b), D = 4:** with the bracket (-0.20, -0.14) symmetric about -0.17 the secant landed on it in 3 determinants, by symmetry
  (`dev_C1b_zplant_D4_M64.log`): not a test; the record uses (-0.26, -0.15). The first dev run (`..._domain_error.log`) stopped on log(0).

### 8a. The pilot count (D = 4, M 64, l = 1, B0 = (-0.4451, 0.0800) x (-0.9118, 0.9118))

| run | winding of g | determinants | max phase step | resolved |
|---|---|---|---|---|
| plain | 0 | 30 | 0.32 rad | yes |
| planted pair -0.15 +- 0.5 i | +2.000000 | 43 | 0.39 rad | yes |
| (the single-zero bug: -0.15 + 0.5 i only) | 1.693 | 40 | 0.37 | counted as 2, wrong |

So at D = 4, l = 1, M 64 the count is 0 in B0, where #36's float64 count was 0 at kf 21 and untruncated and 2 at kf 41 (the kf 41 zeros were
the truncation's). Not yet a result at two layouts; the runs of record decide.

## 9. Runs of record

`ghost_dd.sh <queue>`: logs in `logs/` (one per job, with an `-- env:` line), evaluations and counts in `counts/`, results in
`results/`. A job whose log ends in `exit 0` is skipped on a restart; a log is never overwritten.

### Run log

Queues of `ghost_dd.sh` (committed at bd50dd6 before the first start; never edited while a queue runs): A (D = 4, then D = 6), B (D = 5,
then D = 10), C (wide boxes, candidate, sensitivity), D (U0 and `full` at D = 4). Each queue is one shell, one process at 2 threads, nice 10.
The D = 10 second layout is CLD's resampling to M 32 (`setup(M=32)`, `logs/state_D10_M32.log`), made before queue B reaches it.

Queue E (`ghost_dd_zeros.sh E`, written 2026-11-28 after the wide counts of queue C at D = 4 and before its first start; the queue's own text is the
record): the zeros of the D = 4 pair at l = 1 and l = 2, layout 1. Both wide counts (aLL = -2.5, both layouts) are 2 with no sign change of det M on
the real axis, so the zeros are a conjugate pair: the half box (-2.5, 0.08) x (0, omega/2) holds one. `ghost_dd.py --zeros` (Delves-Lyness power sums,
panels <= 0.5, 8 Gauss-Legendre nodes, Newton polish, candidate poles multiplied out) runs once plain and once with a planted zero at -0.15 + 0.5 i
in that box (same evaluation cache, so the planted run costs the new nodes only); the planted run must find the planted zero to 1e-8 and the real one
to the plain run's value. The box is not narrowed first (section 5, C5, said it would be, by counts: the wide boxes bracket enough, and a half box
costs one contour); the zero's Re is read from the power sums, not bracketed to 0.1. Layout 2 and kt = 60 by `--polish` from that zero (queue F, same
file; C5b, C6), then C8 at the zero. Any job over 2 h is stopped and reported; its evaluation cache lets a rerun continue (the log is appended).

Events (2026-11-28/29 UTC): `zer_D4_M64_l1` hit the 2 h limit at 111 evaluations (exit 124; the machine's load average was 44 to 83, 40 s per
determinant at the start, 64 s at the end); the queue went on to `zer_D4_M64_l1_plant` (same cache), which finished the contour and found both
zeros (exit 0, 3198 s, 30 new evaluations). The plain run is rerun at the end for its own record (all evaluations cached). At 23:30 UTC I
stopped queue E by PID in `zer_D4_M64_l2` (1 evaluation done, cache kept, log noted) to run the U0 location first.

Queue G (`ghost_dd_zeros.sh G`, written before its start): the U0 count at D = 4 gives 2 at l = 1 (2 -> 4 with two planted zeros) and 0 at l = 2
(0 -> 2), against 1 at l = 0 (the constant psi, lambda = i omega). The sector's period is 2 i omega (odd k), so the two zeros of the l = 1 count
are one zero in Im in (omega/2, omega) and its image conj(lambda) + 2 i omega in Im in (omega, 3 omega/2) (a zero at Im = omega would be its own
image and count once). `ghost_dd.py --zeros` runs on the whole box U0 = (-0.4451, 0.08) x (omega/2, 3 omega/2) (N = 2; panels <= 0.62, 8 nodes),
plain and with a planted zero at -0.2 + 1.2 i (shared cache). The layout-2 count of U0 at l = 1 follows (tier 2, not yet declared a criterion
beyond C4's wording: the same count at two layouts).

Result of `zerU_D4_M64_l1` (exit 0, 141 evaluations, 6186 s; before the next runs): the two zeros are -0.371265760050 + 1.414697757800 i and
-0.371265760051 + 2.232536085703 i, the second the image of the first under lambda -> conj(lambda) + 2 i omega (2 omega = 3.647233844) to 1e-12; both
inside, converged in 2 Newton steps, the power-sum estimate moved by 8e-9 (criterion 1e-3). That is a zero 0.0061 left of mu_0 = -0.36512 at D = 4,
outside B0. The planted run (`zerU_D4_M64_l1_plant`) follows.

Queue P (`ghost_dd_polish.sh P`, written before its start; runs after queue G, then queue E resumes): Newton from each located l = 1 zero (the U0
zero U = -0.371265760050 + 1.414697757800 i; the B-box zero B = -2.398026579562 + 0.445420020347 i) at layout 2 (M 48), at a third layout (M 80, the
U zero only), and at kt = 60 on layout 1 (C5b, C6), then the floor test (C8, relative 2^-106, 10 draws) at two neighbours of each zero, offset by
1e-4 in Re and in Im (the zero itself has det = 0). Pass: the polished zero converged and moved from the layout-1 value by the quoted layout
error (reported, an estimator range); C6 < 1e-9; C8 the phase of det moved by less than 1e-6 and no sign flip of Re det.

Queue H (`ghost_dd_more.sh H`, preceded by `ghost_dd_diag.sh X`; both written before their start, started when queue D ends): the U0 count at
layout 2 (M 48, D = 4, l = 1; the same count as layout 1's 2, or the finding is withdrawn), the zero of the pair the wide counts found at D = 5
(l = 2, M 48) and D = 10 (l = 1, M 48) by the half-box Delves-Lyness of queue E (boxes (-2.5, aL) x (0, omega/2), planted zero -0.15 + 0.5 i), and
the Taylor-order series (`ghost_dd_kt.py`, D = 4 M 64, kt = 36, 48, 60). Wide counts at the other D (aLL = -2.5): D = 5: l = 1 0, l = 2 2; D = 6: 0, 0;
D = 10: l = 1 2, l = 2 0, the same at both layouts. Order of the chain: after queue G, queue P then E; after queue D, X then H. Never more than
two processes: G / P / E is one chain, D / X / H the other.
Added to H before its start (the file was edited while the chain only waited for queue D, so no running shell read it): the strip above omega/2,
where D = 4's l = 1 zero is, at the other D and at l = 2 -- U0 with aLL = mu_0 - 0.08 at D = 5, 6, 10 (layout 1, l = 1, 2), and U0 with aLL = -2.5
at D = 4, l = 2 (the least-damped l = 2 zero may lie there). The D = 4 finding makes these the counts without which no "least damped" claim at
D = 5, 6, 10 stands; they are tier 2 and reported as run.

Result of `zer_D4_M64_l2` and `zer_D4_M64_l2_plant` (exit 0 and 0; 166 + 12 new evaluations, 5863 s + 329 s): the half box (-2.5, 0.08) x (0, omega/2)
holds N = 1 zero at l = 2, D = 4, -0.640689550604 + 0.863581773322 i (inside, converged in 2 Newton steps, the power-sum estimate moved by 2.7e-9),
and the planted -0.15 + 0.5 i is found. Its conjugate and its images under lambda + 2 i omega are the other members of its orbit; none in U0 (the
U0 count at l = 2 is 0). Queue H's `zer_D5_M48_l2` (-1.250319846341 + 0.784632275012 i, 135 evaluations, 1511 s) and `zer_D10_M48_l1`
(-1.065425807770 + 0.788066258198 i, 151 evaluations, 994 s) also exit 0 with their planted controls found.

Queue Q (`ghost_dd_polish2.sh Q`, written before its start, in the slot beside queue H): Newton from each of these three zeros at layout 2
(D = 4, l = 2: M 48; D = 5, l = 2: M 64; D = 10, l = 1: M 32) and at kt = 60 on layout 1 (C5b, C6), at M 80 for the D = 4 zero, then the floor test
(C8) at two neighbours of each zero, offset by 1e-4 in Re and in Im. Same pass rules as queue P. Order: the D = 4 layout-2 and kt = 60 polishes, the
layout-2 polishes at D = 5 and 10, the kt = 60 polishes at D = 5 and 10, M 80, the floor tests. Two processes at most: queue H is the other chain.

Result of queue Q (all ten jobs exit 0, 12 minutes in all): see `logs/pol_*` and `logs/floor_*`; the table reads them. At D = 5 and 10 the layouts agree
with layout 1 to the 12 digits the start was given in (5.5e-12 and 3.9e-13: the polish converged in one step from a start rounded to 12 digits), at D = 4
M 48 differs by 1.55e-7, M 80 by 1.0e-9.

Queue R (`ghost_dd_split.sh R`, written before its start, in the slot queue Q left free): the last four jobs of queue H (U0 at D = 10 l = 2, l = 1 and
D = 6 l = 2, l = 1, M 48, aLL = mu_0 - 0.08), in reverse order, so that H (going forward) and R (going back) meet. The tags are H's; `done_` in
the shared prelude makes the second queue skip a finished job. If H reaches a job R is running, I stop H's copy by PID (cache shared).

Result of queues H and R (all jobs exit 0): the U0 counts (layout 1, aLL = mu_0 - 0.08) are 0 at l = 1 and 2 at D = 5, 6, 10, as at D = 4 for l = 2; the
wide U0 count at D = 4, l = 2 (aLL = -2.5; `cnt_D4_M64_U0wide_l2`, 143 determinants) is **1**, not 0. A single zero in U0 is a zero on the symmetry line
Im lambda = omega (the map lambda -> conj(lambda) + 2 i omega fixes the line and maps U0 to itself), or an artifact of a candidate pole there that is no
pole: four candidates lie inside, at Re = -2.0693, -1.4554, -0.8416 (new in the wide box) and -0.2277 (in the narrow box too, which counts 0 at l = 2,
so it is a pole), all at Im = omega.

Queue S (`ghost_dd_probe.sh S`, `ghost_dd_poleprobe.py`, written before its start): at each candidate pole p on that line, ln|det| at p +- 1e-2 and
p +- 1e-3 (D = 4, M 64, l = 2, then l = 1); S = d(sum of the two / 2) / d ln delta is -1 at a pole and 0 where the determinant is regular. Controls:
the pole -0.2277 must read -1 and the midpoint of two poles 0, or the probe fails (exit 1). Declared reading: S in (-1.15, -0.85) a pole, S in
(-0.15, 0.15) regular, else unresolved. If a candidate reads regular, the count of 1 is that candidate's spurious zero (the count then needs that
candidate not multiplied out: reported, the wide U0 count withdrawn); if all four are poles the zero is real and is located next (Delves-Lyness in
the wide U0 box, planted control, then the layout-2 and kt = 60 polishes).

Queue W (`ghost_dd_wide2.sh W`, written before its start, in the slot beside queue S): the same wide U0 count at l = 2, D = 4 at layout 2 (M 48,
`cnt_D4_M48_U0wide_l2`); it must equal layout 1's 1 or the count is withdrawn.

Result of queue S (`probe_D4_M64_l2`, `probe_D4_M64_l1`, both exit 0, 8 and 7 minutes): all four candidates on Im = omega (Re -2.0693, -1.4554, -0.8416,
-0.2277) read S = -1.0 to 3 digits (-1.0102 at the worst) at l = 2 and at l = 1, the midpoint of two of them +0.0003 and -0.0006, controls ok. They are poles,
so the wide U0 count of 1 at l = 2 is not a candidate's spurious zero; it waits for the layout-2 count (queue W).

Queue L (`ghost_dd_line.sh L`, `ghost_dd_line.py`, written before its start, beside queue W): the zero of the wide U0 box at l = 2, D = 4, looked for on the
symmetry line Im lambda = omega: ln|g| and arg g at Re = -2.5 .. -0.4451 in steps of 0.1 (g = det with the candidate poles multiplied out), the phase
must stay constant mod pi (else the premise fails: exit 1 and the zero is looked for off the line by Delves-Lyness), sign changes of Re(g e^{-i theta})
refined by Illinois to 1e-12. A single sign change is the zero; none, or more than one, contradicts the count and is reported as such.

Queues A2 and B2 (`ghost_dd_wide3.sh A2|B2`, written before their start; A2 waits for queue W, B2 for queue L, so two processes at most): the wide U0 counts
(aLL = -2.5, layout 1, M 48) at l = 1, 2 and D = 5, 6, 10. A claim that the half-box zero of a (D, l) is its least-damped one needs the strip
Im in (omega/2, 3 omega/2) as far left as the zero; the D = 4 finding (a zero on the line Im = omega at l = 2) is why. A count of 0 stands alone (a
non-pole candidate can only add a zero); a nonzero count gets the pole probe, a second layout and a located zero as at D = 4. Order: A2: D = 5 l = 2, l = 1,
D = 6 l = 1; B2: D = 10 l = 1, D = 6 l = 2, D = 10 l = 2.

Events: `line_D4_M64_l2` exit 1 at the first grid point (OverflowError in `ghost_dd_line.py`, which formed exp(ln g) with ln|g| near 1e3: my code, not the
determinant); the script now works with (ln|g|, arg g) and rescales; the queue is rerun (the log appends). Queue B2 had started when queue L failed
(chain waiting on L's absence); I stopped it by PID after one minute inside `cnt_D10_M48_U0wide_l1` (log noted, cache kept) to give L the slot, and it
restarts after L.

Incident found at the end (2026-11-29, from the doubled header and result lines in `pol_*`, `floor_*`, `zer_D4_M64_l1`, `zer_D4_M64_l2`, `zer_D4_M64_l2_plant`):
from 08:23 UTC two chains (`queue_G_E.out` and `queue_P_E.out`) each ran queue P and then queue E, in lock-step, so every job of P and of E from `pol_D4_M48_l1_U`
on ran in two identical copies (same command, same cache files, same minute) until 10:35 UTC. With queue H beside them that was up to three processes of 2
threads each (6 threads) instead of the two allowed, for about 2 h 10 min. The determinants are deterministic and the copies appended the same
evaluations to the same caches, so the results are the same as one copy's (the zeros agree to every digit printed); the cost was load, which also
lengthens the times of those jobs and of queue H's. `counts/*_raw.jsonl` of those tags may hold an evaluation twice (the readers key on the point),
`counts/zeros.jsonl` and `counts/polish.jsonl` hold their records twice (the table drops exact duplicates). Not repeated: queue H, Q, R, S, W, L ran once each.

Queue L revised (written before its rerun; the two earlier attempts stay in `line_D4_M64_l2.log`: exit 1 by my overflow, then killed by me after five grid
points): the phase of g (candidate poles multiplied out) drifts along the line, because the poles inside |Im| < 4 omega are not a symmetric set under
the map, so the premise is tested on the raw determinant. Its phase along Re = -2.5 .. -2.2 steps by +0.020 rad per 0.1 and jumps by pi between -2.2 and -2.1,
where no candidate pole lies (the nearest is -2.0693): a zero or an unlisted pole in (-2.2, -2.1) is what the count of 1 should be. `ghost_dd_line.py`
now: raw ln|det| and arg det on the grid; drift s = median step mod pi; every step within 0.2 rad of s (else exit 1); steps with a jump of pi are
assigned to the candidate pole inside them or refined by Illinois (1e-12) as zeros; exit 1 also if a candidate pole shows no jump. Expected for the count
of 1 with the four poles inside: five jumps, one of them a zero. Evaluations of the earlier attempts are cached and reused.

Result of queue L (`line_D4_M64_l2`, exit 0, 51 min incl. the cached points) and of the layout-2 count (`cnt_D4_M48_U0wide_l2`, exit 0, 1398 s: **1**, as layout 1):
the raw determinant's phase on Im = omega drifts by +0.171 rad per unit Re and every step stays within 0.004 rad of that; four jumps of pi in
Re in (-2.5, -0.4451): three at the candidate poles (-2.0693, -1.4554, -0.8416) and one at -2.1159374776091 (+ i omega), a zero. That is the wide U0
count's one zero at l = 2, D = 4, 0.5 left of the B0 zero (-0.6407): it is the more damped. The pole -0.2277 is outside the scanned range (the narrow U0 has no zero).
Wide U0 counts of queue A2 (layout 1, M 48, aLL = -2.5; exit 0): D = 5, l = 2: **1** (619 s), l = 1: **4** (814 s); D = 6, l = 1: **6** (1029 s). Not zero.
A count of 0 stands alone; these need locating before any "least damped" claim at those (D, l). B2 (D = 10 l = 1, D = 6 l = 2, D = 10 l = 2) runs on.

Queue T (`ghost_dd_line2.sh T`, written before its start, beside B2): (1) the line scan at l = 0 at D = 4 as a control with known truth: with `--qy` the (q, y)
determinant has the zero of det T at lambda = i omega (Re = 0 to 1e-9) and the candidate pole -0.2277, two jumps; CLD's (p, m) form (no `--qy`) has the
pole only, one jump and no zero (a scan that invents a zero there fails); (2) the l = 2 zero on the line at layout 2 (M 48), at M 80 and kt = 60 by 2-D
Newton from (-2.1159374776091, omega) and under the floor test at neighbours offset 1e-4; (3) the line scan at layout 2 (same jumps expected: three poles
and one zero); (4) the line scans of the nonzero wide U0 counts: D = 5 l = 2, l = 1 and D = 6 l = 1 (Re -2.5 .. 0.1 / 0.3, step 0.1). Zeros on the line count
once, an off-line zero counts together with its image conj(lambda) + 2 i omega, so count - (zeros on the line) must be even; what is left is located by
Delves-Lyness in the wide box (queue to be declared).

Result of the first two jobs of queue T: `line_D4_M64_l0_pm` (CLD's form): one jump of pi, at the pole -0.2277, no zero, exit 0 (as declared). `line_D4_M64_l0_qy`
((q, y) form): exit 1, inconclusive, not a pass: the grid point Re = 0 is exactly the zero of det T, where ln|det| = -332.6 against -298 on the trend (a
dip of e^-34, the exact zero in double-double) and arg det is a random -2.05, so both steps around it measure 1.57 rad (the step test's 0.2 limit
fails, the jump test's pi/2 threshold is not exceeded) and the pole's jump is found alone. The control is rerun with the grid shifted by 0.05
(queue T2, `ghost_dd_line3.sh`, written before its start: `line_D4_M64_l0_qy_shift`, Re -0.45 .. 0.25): declared expectation two jumps, the pole -0.2277 and a
zero at Re = 0 to 1e-9 (Illinois), exit 0. If it finds no zero at 0, the line scan is not trusted and the l = 2 line zero is reported as a finding that
only the wide U0 count supports.

Results of T2 and of the rest of queue T (all exit 0): `line_D4_M64_l0_qy_shift` finds two jumps of pi, the pole -0.2277105494 and a zero at Re = -0.0000000000000
(bracket 9e-22) + i omega: the control has its known truth, so the line scan finds a zero and a pole where they are. Line scans at layout 2 and the polishes of
the l = 2 line zero (layouts M 48, M 80, kt = 60, floor) are in the table; D = 4 M 48 l = 2: -2.1159374828035 (jumps: that zero and the poles -2.0693, -1.4554,
-0.8416); D = 5 l = 2: zero -2.0281069587249 and four poles; D = 5 l = 1: zeros -1.9283364989936, -1.0095223058198 and four poles; D = 6 l = 1: zeros
-1.9541094600971, -1.0023984723947 and five poles. Wide U0 counts of B2 (layout 1): D = 10 l = 1: **3**, D = 6 l = 2: **5**, D = 10 l = 2: **4**.

Accounting of the wide U0 counts so far (count minus zeros on the line must be even and >= 0):

| D | l | count | line zeros | left | status |
|---|---|-------|------------|------|--------|
| 4 | 2 | 1 | 1 | 0 | accounted |
| 5 | 2 | 1 | 1 | 0 | accounted |
| 5 | 1 | 4 | 2 | 2 (one pair off the line) | open |
| 6 | 1 | 6 | 2 | 4 (two pairs) | open |
| 6 | 2 | 5 | not scanned | odd: >= 1 on the line | scan |
| 10 | 1 | 3 | not scanned | odd: >= 1 on the line | scan |
| 10 | 2 | 4 | not scanned | even | scan |

Queue V (`ghost_dd_line4.sh V1 | V2`, written before its start; two processes): the three line scans still missing, layout 1 (M 48), step 0.1, Re from -2.5
to the box's aL (D = 6: 0.3, D = 10: 0.25): V1 = D = 6 l = 2 then D = 10 l = 2, V2 = D = 10 l = 1. Declared expectations from the parity rule: D = 6 l = 2 and
D = 10 l = 1 show an odd number of zero jumps (1, 3 or 5 / 1 or 3), D = 10 l = 2 an even number (0, 2 or 4), none more than the count; each candidate pole shows its
jump. A result outside that (a parity violation or more line zeros than the count) is reported as a disagreement between count and scan, not adjusted. Zeros
off the line (the "left" column) are not located in this run: a Delves-Lyness run in a wide U0 box was 1.7 h at D = 4 (narrow U0 at M 64) and is left as a
recommended task; the least-damped claim at D = 5 l = 1, D = 6 and D = 10 stays open to the extent of the "left" column and is worded so.


Queue Y (`ghost_dd_line5.sh Y1`, written before its start, in the slot queue V2 leaves free): the mutation of the line scan (C9 for ghost_dd_line.py). The scan's
checks are the step test (every step of the raw phase within 0.2 rad of the drift), the jump assignment (a candidate pole needs its jump) and the zero
search; the planted-truth controls are `line_D4_M64_l0_pm` (a pole, no zero) and `line_D4_M64_l0_qy_shift` (a pole and a zero at 0). Mutation: the second control
with `--mutate=signT` (T -> -T in the map from (q, y); at l = 0 it loses the zero of mu_0, C1) on the same shifted grid. Its effect is not known before a run:
`dev_line_D4_M64_l0_qy_signT` computes it (8 grid points at M 64, the same grid as the control). Then the recorded job `line_D4_M64_l0_qy_signT` replays
those evaluations with the effect written here. If the mutated scan still exits 0 with one pole and a zero at Re = 0, the line scan is blind to signT and C9 is
reported unmet for it.

Result of queue V (layout 1, M 48, step 0.1; all exit 0, `line_D6_M48_l2`, `line_D10_M48_l1`, `line_D10_M48_l2`): D = 6, l = 2: five candidate poles each with a
jump, one zero at -2.0091659889236 (count 5 = 1 + 4, two image pairs off the line: parity ok, open). **D = 10, l = 1: two zeros on the line, -1.9935644961723
and -0.9997960374704, four poles; count 3 = 2 + 1: parity violated. D = 10, l = 2: one zero, -1.9999913964834, four poles; count 4 = 1 + 3: parity violated.**
Off-line zeros come in image pairs, so count - (zeros on the line) must be even; the count and the scan disagree at D = 10 (in both l). Reported as such, not adjusted. The
phase of the scan at D = 10 is the least smooth of all (largest step deviation from the drift 0.161 and 0.168 rad against the 0.2 limit; 0.003 at D = 5, 0.078 at D = 6;
the drift is -0.72 rad per unit Re). A zero pair closer than the step is invisible to the scan; a single hidden zero would need an unlisted pole in the same step; or the
count is off by one.

Queue Z (`ghost_dd_line6.sh Z1 | Z2`, written after that result, before its start; two processes): (a) the line zeros at D = 5, 6 (Z1) and D = 10 (Z2) polished by 2-D
Newton at kt = 60 from the scan's values (a Newton iteration reaches a zero, not a pole; C6: shift below 1e-9; the start's Im is omega to 10 digits, so the shift
includes up to 1e-10 from that); (b) the wide U0 counts at D = 10 at layout 2 (M 32), l = 1 and 2 (3 and 4 if layout 1's counts hold; a different count withdraws
them); (c) the line scans of D = 10 at step 0.025 (l = 1 in Z1, l = 2 in Z2). Declared reading of (c): if the finer scan finds more zeros on the line than the
step 0.1 did, the coarse scan hid them (pairs closer than 0.1 and so on) and the accounting is redone with them; if it finds the same, the disagreement stays open and
is reported with its candidate causes. Queue Y's dev run is the other process meanwhile; Z2 starts when it ends.

Result of queue Z (all jobs exit 0): the kt = 60 Newton polishes of the nine line zeros of D = 5, 6, 10 converge in 2 iterations each (a pole would not), shifts 7e-11
(D = 5), 4e-10 (D = 6), 2.3e-10 (D = 10): the Im of the start was omega to 10 digits, so these are that rounding, below the 1e-9 limit. **The wide U0 counts at D = 10 at
layout 2 (M 32) are 2 (l = 1) and 3 (l = 2), layout 1 (M 48) gave 3 and 4: the layouts disagree.** (Both are consistent with parity against the line scan: 2 = 2 + 0, 3 = 1 + 2 at M 32;
the M 48 counts leave an odd remainder.) The finer line scans (step 0.025, D = 10) find the same zeros as step 0.1 (2 at l = 1, 1 at l = 2; step deviation from the drift
0.04 rad), so the coarse scan hid nothing. By the resolution rule a count that differs between layouts is not a count at that D.

Queue M (`ghost_dd_wide4.sh M1 | M2`, written after that result, before its start; two processes): a third D = 10 layout to decide which of the two disagreeing counts
the determinant supports, M 64 (made from `up_D10.0000` by `setup(M=64)` in the extract after `ghost_dd.boot()`: |F| 6.6e-31, series truncation 7.8e-63 and 7.3e-43; M 40
was refused by the kernel, "M must be one of 8, 16, 32, 48, 64, ..."; the first M 64 attempt imported the wrong `modecount_cx`, both in `logs/state_D10_M40.log`,
`state_D10_M64.log`): the wide U0 counts l = 1 (M1) and l = 2 (M2). Then the second layout (M 64) of the wide U0 counts at D = 5 and 6 (they have one layout so far): D = 5 l = 2, l = 1
(M1), D = 6 l = 2, l = 1 (M2). Declared reading: D = 10: M 64 equal to M 32 (2, 3) supports the parity-consistent counts and M 48's extra zero is its own; equal to M 48 (3, 4) means
M 32 lost a zero; neither: the D = 10 wide U0 counts are unresolved. D = 5, 6: a layout-2 count that differs from layout 1's (1, 4, 6, 5) withdraws that count. Any job over 2 h is
stopped and reported; if the queue is not done when the note is written, the missing jobs are reported as not done.

Result of the dev run of queue Y (`dev_line_D4_M64_l0_qy_signT`, exit 0, 8 grid points): the line scan **does not see** `--mutate=signT`: the mutated (q, y) determinant at l = 0 has
the same pole (-0.2277105494) and the same zero at Re = 0 (bracket 1.6e-13), exit 0, with ln|det| = +630 at the zero against -332.6 unmutated and a different drift (+0.221 against
+0.096 rad per unit Re). The scan reads positions of jumps, which T -> -T leaves where they are (det T is even in T). So signT is not a mutation the line scan's checks fire on:
C9 for the scan is not met by it, and the scan is blind to the operator in the way C0d is (it tests the phase structure and the pole bookkeeping, not the determinant's
content; the located line zeros are therefore confirmed by the Newton polishes (a zero of det, shifts below 1e-9 at kt = 60) and by the counts). The scan's own premise
is mutated instead (queue Y2, `ghost_dd_line7.sh Y2`, written before its start, to run when a slot is free): the control `line_D4_M64_l0_pm` (no zero, one pole) with the candidate list
moved by +0.3 (`--poleshift=0.3`, a new option of `ghost_dd_line.py`, default off; the other runs do not use it; the script was edited while no queue was running it) and `--tol=1e-3`
(few new evaluations for the Illinois refinement of the jump that is no longer at a listed pole). Expected from the code: that jump is refined as an invented zero near -0.2277, the shifted
candidate (+0.0723) has no jump in its step: "poles without a jump" and exit 1.

Result of queue M (finished 2026-11-29 16:19 UTC, every job exit 0, 1616-2060 s): the wide U0 counts at the other layouts.

| D | l | M 32 | M 48 | M 64 | reading |
|---|---|---|---|---|---|
| 10 | 1 | 2 | 3 | 2 | M 64 = M 32: the declared reading holds, M 48's extra zero is its own |
| 10 | 2 | 3 | 4 | 3 | same |
| 5 | 1 | | 4 | 4 | the two layouts agree |
| 5 | 2 | | 1 | 1 | the two layouts agree |
| 6 | 1 | | 6 | 4 | DISAGREE: layout 1's count is withdrawn, layout 2's stands alone; not a count at D = 6 |
| 6 | 2 | | 5 | 3 | DISAGREE: same |

The table keeps C4 failed at D = 6 and D = 10 (a count is not the same at every layout), and the parity rows at D = 10 for M 48 stay failed. Nothing is dropped from the table. D = 6 has two
layouts that differ and so no majority: a third layout, queue W1 (`ghost_dd_wide5.sh W1`, declared here before its start; the state is CLD's resampling to M 32,
`setup('states/down_D6.0000.npz', M=32)` after `ghost_dd.boot()`, as the D = 10 M 32 and M 64 states were made, `logs/state_D6_M32.log`): the wide U0 counts at D = 6 l = 1, then l = 2, one process beside Y2. Reading, declared:
M 32 equal to (6, 5) means M 64 lost two zeros in each; equal to (4, 3) means M 48 has two extra in each (as at D = 10); anything else: the D = 6 wide U0 counts are unresolved. The line
zeros at D = 6 (2 for l = 1, 1 for l = 2, from the M 48 scan) are unaffected by the reading except that the off-line remainder is 2 pairs (M 48) or 1 pair (M 64) for each l.

Result of queue W1 (2026-11-29 16:24 and 16:27 UTC, exit 0 both, 187 and 176 s; state `modecount_state_D6.0000_M32`, `logs/state_D6_M32.log`: |F| 2.0e-31, series gates passed): the wide U0 counts at D = 6
are **4 (l = 1) and 3 (l = 2)**, equal to M 64's and not to M 48's (6, 5). By the declared reading, M 48 has two extra zeros in each box; D = 6 and D = 10 now have the same pattern: M 32 and M 64 agree, M 48
(CLD's production layout `down_D6` / `up_D10`) holds extra zeros whose cause is not found (not tested). C4 stays failed at D = 6 and D = 10 in the table (three layouts, two agree), as it should: a count is not
the same at every layout. At D = 5 the two layouts agree (4, 1). The accounting at the agreeing layouts: D = 6 l = 1: 4 = 2 on the line + 1 image pair; l = 2: 3 = 1 + 1 pair; D = 10 l = 1: 2 = 2 + none (accounted);
l = 2: 3 = 1 + 1 pair. The M 48 counts at D = 10 violate the parity rule; those at D = 6 (6, 5) satisfy it, so the parity rule did not catch M 48's extra zeros at D = 6.

Result of queue Y2 (`line_D4_M64_l0_pm_poleshift`, exit 1 as expected, 2026-11-29 16:51 UTC): with the candidate list moved by +0.3 the scan reports the real jump (the pole at -0.2277105) as "a zero on the line at -0.2278270012492 + i omega
(bracket 6.1e-04)" and "poles without a jump: [0.07228945061818404]", exit 1. The check fires; the effect is the one computed before the run. The unmutated control (`line_D4_M64_l0_pm`) finds the pole and no zero, exit 0.

Final table: `results/table_final_2026-11-29.txt` (exit 1, 7 FAIL: C1 D = 4 M 48; C4 wide U0 at D = 6 (l = 1, 2) and D = 10 (l = 1, 2); wide U0 accounting D = 10 M 48 (l = 1, 2)).

### Amendments

- **A1 (2026-11-28 22:22 UTC, after the first record `ctl0_D4_M64`).** That job exits 1, not 0: `--control0` also exits 1 when the (q, y) / (p, m) /
  det T spread exceeds 1e-9, and at CLD's kt = 36 it is 4.5e-4 (section 8: the truncation of the high harmonics). The criterion C0a is the four
  bit-for-bit equalities, all four hold (`EQUAL` x 4 in the log); the spread at kt = 36 is reported, not a criterion (C0b is at kt = 60, M 48).
  `ghost_dd_table.py` reads C0a from the `EQUAL` lines. No bar was changed. The queue's other jobs are unaffected; `ctl0_D4_M64` is not rerun (a
  rerun would repeat the same exit status).
