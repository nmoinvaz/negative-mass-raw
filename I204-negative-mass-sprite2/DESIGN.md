### D. Design (before the runs of record)

**D0. What was seen before this design.** The crate was built, and a pilot of the options on the machine's own binary (logs not saved,
numbers not used below as a bar) showed: (a) the default path reproduces the stored #183 records of (1, 10⁴) up to the low words of
double-double states (≤ 4e-29 relative); (b) a walk of one point takes about 0.1 s in double-double and about 4 s in quad-double (octo-double: over 100 s), so cost is
not a constraint; (c) at F_∞ = 0.01 the walks end `F->0` down to c = 70 (η* = 3.9e-9) and `fold` at c = 80 (5.7e-10), as #205 §9.7 says
of the locator; (d) at (0.00125, c = 73.31) double-double ends `fold` at 2.0000e-9 and quad-double ends `F->0` at 1.0001e-9; (e) with the
locator off (`deep-rstop=1e-40`) the walk of (0.2, 30) passes the `fold` stop at x = 2.4548e-10 and then ends `TINYSTEP` at 1.2553e-10 with
h = 1e-26, below one unit in the last place of x (2.6e-26), so the walker's x (an f64 in the library's `Walker`, which is not edited
here) cannot resolve what is there; (f) of the 13 of the 27 points that reach 10⁻¹² as `FLOOR`, p is still rising by more than 10 % over the last two decades at (1, c) for
c ≥ 10⁶ (a factor 11 at 10⁶), at (0.15, 30), (0.2, 100) and (0.75, 10⁴). The pass rules below were written after (a) to (f) and before any run of record; what each of (c) to (f) means for them is said
in D3.

**D1. Points.** All from #183's stored records (`I183-rpi5/dump_run_04a`, the scan of record, default flags), selected by
`select27.py`'s rules (the grid of §1 rebuilt from its rules, the mirror points of the lines and bisections excluded):

| set | rule | count |
|---|---|---|
| S23 | `FLOOR` at 10⁻⁶ with p(10⁻⁶)/p(10⁻⁴) > 1.10 (§5) | 23 (F_∞ = ±1: 18; (0.1, 10), (0.15, 30), (0.2, 30), (0.2, 100), (0.75, 10⁴)) |
| S4 | `F->0` with η* < 10⁻⁴ | 4 ((0.02, 1) 1.127e-6, (0.15, 10) 1.655e-6, (0.07, 3) 2.42e-5, (0.2, 10) 7.50e-5) |
| S188 | every `FLOOR` point of the 818 (extension) | 188 |
| MAP | F_∞ ∈ {0.0025, 0.00125} × f ∈ {1e-8, 1e-9}, c = c_pred(f) + a₁(f) F_∞ (#205 §3), C = c F_∞ | 4 |

The script prints the counts it finds (818 / 188 / 23 / 4) and fails (`inputs`) if any differs.

**D2. The walk.** `offgrid scan --mutate=deep=E`: #183's start rule, series, equation, order and tolerance, then the same walker down to
η = E = 10⁻¹² through checkpoints at 10⁻², 10⁻⁴ and every decade from 10⁻⁶ (the walk to 10⁻⁶ is the stored walk's step for step; the
states at 10⁻², 10⁻⁴, 10⁻⁶ are checked against the stored ones, D4 `repro183`). The locator is #183's (five consecutive real estimates
ahead, last-10-of-30 or last-33-of-60 orders) with the bound **absolute 1e-18 = 10⁻⁶ E in x** instead of 1e-12·max(1, x), so that η* ≥ E is
found to ≤ 10⁻⁶ relative, and the tiny-step guard is 1e-18 (h < 1e-18 · 10⁻⁶) in place of 1e-15 (h < 1e-15 max(x, 10⁻⁶)). Bars: η* has the
spread of the last five estimates, required ≤ 10⁻⁶ η*.

**x and lanes.** The library's walker holds x as an f64. Every x it visits is an exact binary number, the Taylor shifts of N about it are
formed in the lane from that exact x, and the step of the state is the lane's Horner sum, so the state at each visited x is the lane's.
What the f64 x cannot do is take a step shorter than one unit in the last place of x (2.2e-16 relative); the walker then stops
`TINYSTEP` (D0 e). That bounds the structure a walk can resolve to 2e-16 x. Lane of record: **quad-double** (order 60, tolerance 1e-64,
fit window 33), for every walk, because the double-double fit (last 10 of 30 orders) read a `fold` at a place where quad-double passes
(D0 d). Double-double (order 30, 1e-32) is run on the same points as the cross-check (D4 `lanes`). On one point
(1, 10⁴: the cheapest start) the next lane, **octo-double** (order 120), is run and must give the same end (D4 `next_lane`).

**D3. The inner crossing (#205 §9.7).** Stated before the runs, as the end the walk reports, with the locator as it is:

1. A walk that ends `SINGULAR` with kind `F->0` ends at η* with that kind (the end of record).
2. A walk that ends `SINGULAR` with any other kind, with F/(xF′) in [0.4, 1.6] at the stop (the inner crossing has F/p ≈ 1), is
   reported as **`X:<kind>` at x_c**: the walk's end is the crossing, not an η*. For these #205's η* ≈ x_c/2 is a conjecture and is
   quoted as such, not counted as a measured η*. Whether the flow goes on past x_c is not decided by this pass.
3. A walk that ends `SINGULAR` with any other kind and F/(xF′) outside [0.4, 1.6] ends at η* with that kind (`S:<kind>`, the end of record).
4. A walk that ends `TINYSTEP`, `NONFINITE` or `STEPLIMIT` is reported with its class at its last x and counts as not ended.
5. A walk that reaches 10⁻¹² is `FLOOR`; it ends there **with p flat** when |p(10⁻¹²)/p(10⁻¹⁰) − 1| ≤ 0.10 (the 10 % over two decades
   of #183 §5 with the same two decades moved down), and is otherwise **undecided at 10⁻¹²** with its p ratio per decade printed.
6. For (2) and (4), the **ladder** (A1): the walk is repeated in quad-double from the first pass's stop b with the coordinate X = 2^M (x − b)
   (`xlane`, D6), the locator's bound lowered to 1e-24 and, while the end is again an `X:` stop, by a further 1e-6 to 1e-60 (the guard equal
   to the bound), each rung from the last stop. A near-real pair of singularities at distance d from the axis stops the locator while its
   bound exceeds d; a lower bound lets the walk through. The end of record of such a point is the first rung whose end is not `X:`; the first
   pass is listed beside it and is not replaced. At each rung the same walk with x as an f64 is run and listed where it differs.

**D4. Checks, each with a `--mutate=` and the effect declared here** (the script exits 1 if a gating check fails; `NOTE` lines are results
and do not gate).

| check (gating) | pass rule, fixed now | declared effect of the mutation |
|---|---|---|
| `inputs` | the selection reproduces 818 grid points, 188 floor, 23 rising, 4 small | not mutated |
| `repro183` | two stored points through the new mode, double-double: (1, 10⁴) (a rising floor point: its states at 10⁻², 10⁻⁴, 10⁻⁶ equal the stored ones to ≤ 1e-25 relative in each of F, F′, F″, and its stored class `FLOOR`/`log` is read from the stored record) and (0.02, 1) (`F->0`: η* within 1e-9 relative of the stored 1.126952068737363e-6, kind equal); and with the options off the whole record of both has class, kind, η*, bar, steps equal to the stored ones | `eq-coeff` and `locator-side` fire it |
| `plant_9` | the planted equations F″ = 2F³ (cube, kind `F->inf`, F = 1/(x − x*)) and FF″ + F′² = 0 (sqrt, kind `F->0`, α = ½, F² = 1.7(x − x*)) with x* = the double nearest 10⁻⁹, started at x₀ = 1 with the exact state in the lane, through the same `verdict_p` code path, in double- and quad-double: class `SINGULAR`, kind as named, \|x*_found − x*\| ≤ 1e-6 x*, spread ≤ 1e-6 x*; and the planted log end xF″ + F′ = 0 (F = 1/3 + 0.7 ln x) reaches 10⁻¹² as `FLOOR` with p = 0.7 to 1e-12 relative | `locator-side` fires it (cube and sqrt not located); `plant-shift` (the planted state is built for x*(1 + 10⁻³)) fires it (error 1e-3 > 1e-6) |
| `flat_test` | the p-flat test of D3.5 on the planted log end (flat) and on the cube plant at 10⁻⁷ … 10⁻¹¹ when x* = 10⁻¹⁵ (p ∝ −1/x: not flat) | `flat-side` (the test inverted) fires it |
| `lanes` | double- against quad-double on S23 ∪ S4: where both are `SINGULAR` `F->0`, η* equal to 1e-9 relative; both `FLOOR`, p(10⁻¹²) equal to 1e-9 relative; a double-double end that is not `F->0` while quad-double is `F->0` is allowed only with x_c/η*_qd in [1.9, 2.1] (the inner crossing) and is listed; two walks that end in the same class other than `SINGULAR` and `FLOOR` (`TINYSTEP`, …) agree; anything else fails | `eq-coeff` and `locator-side` leave it silent (both lanes see the same change) |
| `next_lane` | octo-double on (1, 10⁴): same class, kind, η* within 1e-9 relative of quad-double | not mutated (its failure would be reported) |
| `halving` | quad-double with every step halved (`--hscale 0.5`) on S4 ∪ the F->0 ends of S23: η* equal to 1e-9 relative | `locator-side` fires it (the walks no longer end `SINGULAR`) |
| `xlane` | the planted pair of D6 | `xlane-off` fires it, and no other check |
| `map1pct` | MAP: the quad-double walks end `SINGULAR` `F->0` and \|η*/η_map − 1\| ≤ 1 %, η_map = η_pred(c)(1 + A(c) F_∞) of #205 §2 (`conical_cstar.py`, imported read-only; the zeroth-order η_pred(c) is printed beside it) | `locator-side`, `eq-coeff` and `map-scale` (η* × 1.02 before the comparison) fire it |

The mutations not listed against a check (`plant-shift`: `plant_9` only; `flat-side`: `flat_test` only; `map-scale`: `map1pct` only) must fail
no other check. A mutation that fires a check not declared, or fails to fire a declared one, is reported as such and not fixed in the table.

**D5. Results that gate nothing (`NOTE`).** The acceptance table: for S23 and S4 the count of ends by D3 (1: `F->0` at η*; 2: `X:` at x_c;
3: `S:` other kinds; 4: not ended; 5: `FLOOR` flat; 5: undecided), and the same for S188. For the undecided floor points, a run to E = 10⁻³⁰ (locator bound
10⁻⁶ E) and the end it gives, labeled an extension beyond the issue's 10⁻¹². A scan at F_∞ = 0.01 and 0.0025 over c = 60, 70, 80, 90,
100, 120 and the ends. The map at f = 10⁻¹⁰, 10⁻¹¹ (no bar). Quoted numbers are in the output file or the raw folder.

**D6. `xlane`.** The coordinate X = 2^M (x − b) with b the stop point rounded to
50 bits and M a power-of-two scale, so that X is about 1 at the restart; the walker is restarted at a checkpoint x_m = 2^−j in 2b … 8b
(x_m − b is then an exact f64), N's shifted coefficients are formed in the lane from x = b + 2^−M X, and the state is rescaled by
powers of two (exact). The planted truth: F = 1/((x − a)² + δ²), which solves F″ = 6F² − 8δ²F³, with a = 2³⁴ and δ = 10⁻⁷ (see A1 for the first choice), so that the
pair a ± iδ is narrower than one unit in the last place of a (3.8e-6). Pass (check `xlane`): the quad-double walk with x as an f64 does not
reach a − 1, and the `xlane` walk (b = a) goes from a + 1 to a − 1 with F, F′, F″ at a − 1 equal to the exact ones to 1e-18 relative in
quad-double (the lane's epsilon times (peak/edge)³ = 1e-64 · 1e42 is the conditioning of this plant). Control `xlane-off` (the same code with
b = 0) must fail it, and no other check.

**D7. Limits stated now.** The first comment on #204 (#185's `floor15` flow on the 188 floor points, and the outward orbits of `iia_exists`
to η = 200) is not part of this run's brief and is not done; S188 here is the same 188 points walked with #183's flow to 10⁻¹². Machine
cost is not a constraint (D0 b), so no subset is run. The map's η_pred and A come from `conical_cstar.py`, which is a conjecture
(#205 §9.8); `map1pct` tests the walker against it and does not prove it.

**A1. Amendments before the run of record** (written after the development runs of `xlane` and of the ladder, before any run of record; the
text above was saved first as `DESIGN_first.md` at 17:48 and these amendments as `DESIGN.md`).
1. D6's first plant (a = 2³⁰, δ = 10⁻⁹, bar 1e-20) lost 7e-12 in quad-double: the energy F′² − 4F³ + 4δ²F⁴ is a difference of terms of 1e54 at the
   peak. The plant is a = 2³⁴, δ = 10⁻⁷ (peak 1e14), bar 1e-18. The bar was derived from that conditioning, not from the result.
2. D6's expectation "the f64 walk ends `TINYSTEP` near a" was wrong for this plant: the walker's first step has the scale 2³⁴ of |x₀|, so the
   walk is `NONFINITE` at its first step. The check requires only that the f64 walk does not reach a − 1.
3. D3.6 (the ladder) replaces "the second pass is run as far as it is built". It follows development runs at (0.2, 30) and (1, 10⁵): with the
   bound 1e-18 the locator stops at x_c = 2.4548e-10 and 2.9322e-10 (`X:fold`); with the bound lowered the walk passes x_c, and ends `F->0`.
   What a rung ends with is not decided by the design; the results are in R.

