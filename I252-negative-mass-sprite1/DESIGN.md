## 0. Design (written before any run of record)

Everything in this section was fixed before the first run of record (section 0.9 lists what ran before it). Changes made
later are in "Amendments" at the end of the section, with the reason and the date.

### 0.1 Why this test

#206 tested `locate` on additive white noise, delta xi_k, with the signal's size m times that noise. A walker's rounding
noise is not that: it is a relative error on each coefficient it computes. #207 will hand `locate` such series. So the
series here are c_k (1 + delta xi_k): c_k the coefficients of a noise-free series in the lane's arithmetic, xi_k standard
normal, delta the relative size. Nothing here changes `locate`; #251 changes it on another machine.

### 0.2 The series

Lanes as in #206: f64 (K = 30 orders, c_0 ... c_K), double-double (K = 60), quad-double (K = 120); u = 2^-52, 2^-104,
2^-208 (`Real::UNIT`). For each lane, seed 1 ... 100 and each series type:

| id | c_k, before noise | truth |
|---|---|---|
| W1p, W1d | (1 - u/s)^alpha, alpha = -1, s = 1.25 | s = 1.25, alpha = -1 |
| W2p, W2d | alpha = -1/2, s = -0.8 | s = -0.8, alpha = -1/2 |
| W3p, W3d | alpha = 1/2, s = 1 | s = 1, alpha = 1/2 |
| E1, E2, E3 | exp(u), exp(-3u), sin(sqrt v) / sqrt v (series in v), as #206 | none |
| N0 | c_k = zeta_k, zeta_k standard normal from a second stream | none |

The `p` series are the pure singularities, formed by #206's recurrence c_k = c_(k-1) (k - 1 - alpha) / (k s) in the lane's
arithmetic. The `d` series are the same dressed as D1 to D6 of #191: multiplied by 1 / (1 + (u / tau)^2), tau = 4 |s|
(a pair of poles at +-i tau, whose algebraic effect on the coefficients is in 1/k), the product formed in the lane's
arithmetic. The entire functions are not dressed: a dressing adds poles, and then they have a singularity. N0 is the
null series: nothing to find, and every order is as noisy as the next.

Noise: c~_k = c_k (1 + delta xi_k) for k = 0 ... K, the product formed in the lane's arithmetic, delta and xi_k exact f64
values converted. xi_k from one generator G: xorshift64 (13, 7, 17), initial state `noise_state(seed, tag)` of #206's
`tests/locate.rs` (a fixed mix of the seed and a tag, 16 draws discarded), uniform w = ((state >> 11) + 1/2) / 2^53 in
(0, 1), and the normal z = sqrt(-2 ln w_1) cos(2 pi w_2) from two successive uniforms (Box-Muller, one normal per pair;
the f64 `ln` and `cos` of this machine's libm, so the last bit of a series may differ between platforms, and a cell
that depends on it would). The tag is 10000 (xi) or 20000 (zeta of N0) + 100 (index of the series type, 0 ... 9) + the lane's
index (0, 1, 2): every (series, lane, seed) has its own stream, and the same xi_k for every delta, so a cell's seeds
differ by the noise only through delta. #206's noise was uniform of unit variance; this one is normal as the issue says.

### 0.3 The amplitudes delta

delta is relative, so it is given in units of the lane's u. The grid, the same in u in the three lanes:

| column | delta | gated |
|---|---|---|
| j0, j2, j4, j6, j8 | u x 10^j, j = 0, 2, 4, 6, 8 | yes |
| a | the noise of #191's cases N1, N2, O8 and of #206: 1e-10 (f64), 1e-19 (double-double), 1e-38 (quad-double), that is 4.5e5 u, 2.0e12 u, 4.0e24 u | yes |
| s3, s2, s1 | 1e-6, 1e-4, 1e-2 in every lane (stress) | no, reported |
| z | 0: the planted baseline, one series per row, no seeds | see 0.6 |

Why this range. The lowest, u, is one rounding of a coefficient: no walker does better. A coefficient of order k comes out
of a recurrence or a Cauchy product of k terms, so the relative error accumulates to about K u (30 u, 60 u, 120 u): j2 is
that. A solve that cancels, as the implicit solves of the walkers do, loses digits in proportion to its condition number;
j6 and j8 stand for six and eight digits lost. I have **not measured** any walker's relative noise: #207 is where it is
measured, and the range is the plausible one, not a measured one. Column a is the noise #191 planted, which is larger than
u in every lane (in the lane's digits it is about 0.6 of u's exponent). The stress columns are far above any rounding:
they are there to show where the counts do change, so that the check of the gated cells is a check that can fail; they are
not part of the verdict. The grid is in decades because the noise-to-error amplification of the fits is a power law
(0.14 to 6.6 delta for a single singularity in #191), so a decade is the step at which a count can move from "all right" to
"all unresolved".

Rows: 10 series types x 3 lanes = 30 rows. Columns: 5 + 1 gated, 3 stress, 1 baseline. Gated cells: 180; stress cells: 90;
each 100 seeds.

### 0.4 Definitions (as #206's `Verdict`, `weak_counts` and `Out`)

`locate(c, &Opts::default())` (default grid 0.2 ... 0.8 K, `bar_factor` 2, `max_rel_bar` 0.05). Per result:

- **no location**: `locate` returns `None`. Counted apart, not resolved.
- **unresolved**: `Kind::Unresolved`.
- **resolved**: `Kind::Real` or `Kind::Pair`.
- **right**: `Kind::Real` and the distance of the located s from the true s at most the bar of s (alpha is not part of
  the verdict; the number whose error is within its bar is counted as `alpha covered`, as in #206).
- **confidently wrong**: resolved and not right: a `Pair`, or a `Real` whose error of s is above its bar (an error that
  is NaN is above). For a series with no singularity (E1 to E3, N0) there is no truth: the error is NaN, so **every
  resolved result is confidently wrong**, which is #206's criteria 4 and 5.

So per cell: unresolved + right + wrong + none = 100 and resolved = right + wrong.

### 0.5 Acceptance (each can fail)

- **A1 counts.** Each cell prints resolved, right, confidently wrong (and unresolved, none, and the seeds of the wrong
  ones) and the four counts sum to 100. Fails if a cell is missing or a sum is not 100 (checked by the assembling script).
- **A2 rate.** In every gated cell, 100 x wrong <= resolved (at most 1 confidently wrong per 100 resolved). Verdict:
  MET when no gated cell breaks it, NOT MET otherwise, with the cells listed. Also reported, not the verdict: the same rule
  pooled over the gated cells of a row, and over all gated cells, and for each row the largest column up to which the cell
  rule holds. (With 100 seeds, a cell with 99 or fewer resolved allows no wrong one, and one with 100 resolved allows
  one: the per-cell rule is the strict one, chosen so that a cell cannot hide a wrong result behind the resolved ones of
  another column.)
- **A3 wrong-location control.** The control of 0.7 fails the count check as designed.

### 0.6 Planted truth first, before any noisy cell

The planted cases are the six W series themselves, noise-free (column z), run first in the three lanes (18 cases), and
the same coefficients of a noise-free control series with a known answer. Pass criteria, written now:

- **P1.** Each of the 18 noise-free cases is **right** (resolved, error of s within the bar). A case that is not stops the
  work until the cause is known; no threshold is moved to make it pass. (If a dressed series is unresolved at delta = 0
  its cells have no baseline and the cause is looked for and reported; they are not quietly dropped.)
- **P2.** The closed form: the coefficients of W and of its dressing, summed at the point u_0 = 0.3 s (f64 lane), equal the
  closed form (1 - u_0 / s)^alpha / (1 + (u_0 / tau)^2) to 1e-13 relative (K = 30 truncation error 0.3^30 = 2e-16). This is
  independent of the recurrence and the Cauchy product that made the coefficients.
- **P3.** The generator: over 10^5 draws of G, the mean is within 4 / sqrt(n) of 0, the variance within 4 sqrt(2 / n) of 1,
  the excess kurtosis within 0.1 of 0; two (seed, tag) pairs give different streams.
- **P4.** The noise reaches the series: in f64 (K = 30) with delta = 1e-3, at least 29 of the 31 coefficients differ from
  the noise-free ones, and the relative differences have a root mean square within 30% of delta.
- **P5.** The count rule: the function that decides A2 returns ok on (wrong, resolved) = (0, 0), (0, 57), (1, 100) and
  fails on (1, 99), (2, 100), (1, 0).

### 0.7 Controls and their mutations

Each check above has a mutation, runnable as `LOCATE_ROUNDING_MUTATE=<name> cargo test --release --test locate_rounding
<test>`, and must make that test exit non-zero. The same mutations run inside the test `controls_fire`, which passes only
when each fires.

| mutation | what it does | must fail |
|---|---|---|
| `shift-s` | the planted singularity at 1.1 s, the truth left at s (a **wrong location**) | P1, P2, and the count check A2 on the planted cell: W1p, W2p, W3p in f64 at j2 (100 seeds): resolved at least 95 and wrong at least 95 of them |
| `flip-sign` | the planted singularity at -s | the same |
| `shrink-bar` | the bars times 1e-3 in the verdict | A2 on the same planted cells: wrong >= 50 in at least one of the three, where the unmutated planted cells have wrong = 0 |
| `loose-bar` | `max_rel_bar` = 1e300 | A2 on E1, E2, E3, N0 in f64 at j2: resolved = 100 of 100 in each |
| `xi-scaled` | xi times 1.1 | P3 |
| `drop-noise` | xi = 0 | P4 |
| `rate-loose` | the rule's 1 per 100 becomes 10 per 100 | P5 |

The planted cell of the control is chosen before the run: the f64 lane, column j2 (delta = 100 u), seeds 1 ... 100,
because noise there is far below the bars of a 10% shift and the unmutated counts should be right in all.
The wrong-location control is **A3**'s subject: `shift-s` and `flip-sign` must each make the count check fail
(wrong at least 95 of 100 at each of the three planted cells), with the unmutated check passing it (wrong 0).

### 0.8 Order and cost

1. Reproduce #206: `cargo test --release --test locate -- --nocapture`, then `weak_sweep` (ignored), against its section 6.
2. Write `tests/locate_rounding.rs`; run P1 to P5 and the mutations on the cheap tests.
3. One pilot cell, the most expensive one: quad-double, W1d, column j8, 100 seeds, timed; stop condition: a row of ten
   columns must project under 20 minutes per process; if it does not, the rows are split over more processes (at most 4
   at a time, `nice -n 10`, `OMP_NUM_THREADS=1`) by column, not by thinning seeds.
4. The sweep: the 30 rows in 4 shards, each cell printed as it finishes (`CELL` lines), logged in the raw folder.
5. `assemble.py` (raw folder) reads the `CELL` lines, checks A1, evaluates A2 with its own copy of the rule, writes
   `locate_rounding_output.txt`, and exits non-zero if A1 or A2 fails.

### 0.9 What ran before this section was saved

Reproduction of #206 (step 1): its tests passed as in its note (9 passed, 4 ignored; raw `run_01_*`); its `weak_sweep` was
started (raw `run_02_*`). Nothing of this design's series had run.

### Amendments

- **A1** (before any run of this design's series). P4's root mean square is pooled over the 100 seeds (3100 coefficients),
  not taken per seed: one seed's 31 draws have a root mean square that varies by 13%, so a 30% band on one seed would fail
  by chance about 1 time in 60. The per-seed part, at least 29 of 31 differ, stays per seed. The recurrence of the weak
  series is formed as c_(j-1) x ((j - 1 - alpha) / j) x (1 / s), one rounding order different from #206's `part_series`
  (which works with real and imaginary parts); the coefficients are the same to the lane's rounding. The columns and the
  rows are as in 0.3; the filters of the sweep (`LOCATE_ROUNDING_SHARD`, `_SERIES`, `_LANES`, `_COLS`) only select cells.
