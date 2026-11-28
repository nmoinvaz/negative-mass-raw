# I349-mac: logs of notes/warp/conical_closure_eta0.py (closure at eta = 0 on the conical shifts regular there)

Machine: the coordinator's Mac (Apple M5, macOS, shared with other agents), Python 3.14 of `~/Source/negative-mass/.venv`
(sympy 1.14.0, mpmath 1.3.0), nice 10, at most 2 processes. Issue: https://github.com/nmoinvaz/negative-mass/issues/349.
Branch `wip/i349-closure-eta0` at origin/main 5900458, worktree `~/Source/negative-mass-i349`. Written 2026-11-28, before the
runs of record. Stop condition: a single run not finished after 1 h of wall time is stopped and reported. Memory is reported,
never a stop condition.

## Question

#172 (`conical_closure.md`): for the null pair k = u_rho (L2 + wL1), m = u_rho (L2 - wL1) of R = aa - bb on a conical shift
u = F(x/rho) with det R3 = 0, closure needs k ^ dk = 0 and m ^ dm = 0 (Frobenius coefficients O+ and O-). #172 expanded them
at large eta. Here: the shifts regular at eta = 0 (#167 section 2, #185 section 3 and table): the analytic two-parameter family
F(0) = f not in {0, +-1}, F'(0) = g != 0 (F''(0) = -g^2/f, the only C^1 solution, proved in #185); the one-parameter family
through F(0) = +-1 with F'(0) = g != 0 (F''(0) = +-(1/6 - g^2)); and the even solution F = 1 + 2/5 eta^2 - 22/125 eta^4 +
998/10625 eta^6 - ... Give O+ and O- as exact functions of (f, g) (and for the other two families of g, and as numbers), their
zero set in the (f, g) plane, and whether the zero set survives off eta = 0 (the next order). Say how many orders of F the
coefficients need, and check that one more order changes nothing.

## What was explored before this README (not of record)

1. By hand. h = u_rho^2/2 = eta^2 F'^2/(2 rho^2) vanishes at eta = 0, so L2 = Z/h and w = sqrt(-S11/h) have poles there, and
   the #172 normalization (both covectors carry u_rho in d rho) is singular at eta = 0: O+- are Laurent series in eta, not
   numbers. The covectors regular at eta = 0 and their obstruction in that normalization are an additional output
   (`normalization`).
2. A first prototype of the pipeline (a Laurent-series class `Ts` over Q(f, g), `pair` and `EB` unchanged from
   `conical_closure.py`, with the tracked first unknown order) was run on the analytic family BEFORE the planted Bessel test,
   to see the shape of the series (dev prototype, not kept in the repository; its logs are not of record). It showed O- with a
   pole eta^-1 and O+ vanishing through eta^2. Every criterion below was written after that scratch result, and after the
   corresponding scratch runs for the pm1 and even families (`dev/dev_baseline_01.log`): these are not blind predictions. They
   test that the final script, its exact arithmetic and the independent checks reproduce them, and that the planted cases
   pass.
3. The planted Bessel test (#162's family, #172 section 2's table) ran through `Ts` + `cc.pair` + `cc.EB` before any
   criterion was declared and passed at once: the 10 values equal #172's printed ones (posted on the issue).

## Method

`conical_closure_eta0.py` imports `conical_closure.py` (read-only, `sys.argv` shielded): `hats` (the hats of R3 from the own
Ricci tensor), `pair`, `EB` unchanged, `printed_block`, `O_closed`, `JETS_B`, `coord_O`. New code: `Ts`, a truncated Laurent
series in eta with exact coefficients in Q(f, g) (sympy `field`), whose first unknown exponent `prec` is carried through
sums, products, inverses, square roots and derivatives; the Taylor jets of F from N = 0 order by order; the families'
square-root sign (w = f/g eta^-2 (1 + ...), so that k is the covector regular at eta = 0); the checks. Everything is at
rho = 1 (d/dx = d/d eta, d/d rho = -eta d/d eta on degree-0 functions; ρ³O at ρ = 1).

Families (NMAX = orders of F computed):

| name | F(0), F'(0) | coefficient field | recursion | NMAX |
|---|---|---|---|---|
| generic | f not in {0, +-1}, g != 0 | Q(f, g) | order j of N solves a_{j+2}, coefficient 2 g^2 f (f^2 - 1)(j + 2)(j + 1) | 11 |
| pm1 | +1, g != 0 | Q(g) | order j solves a_{j+1}, coefficient 12 j (j + 1) g^3 | 11 |
| pm1m | -1, g != 0 | Q(g) | the same, w = -|1/g| eta^-2 | 11 |
| even | 1, 0 | Q | b1 = 2/5 from the order-4 cubic 64 b^3 (5b - 2), then order 2k + 2 solves a_{2k} | 14 |

The pm1 and even series are formal (existence and convergence of a solution are not shown here; #167 section 2).

## Checks and criteria (each can fail; written after the scratch results above)

| check | criterion (pass iff) |
|---|---|
| `hats_n` | 8 det of the own-Ricci hats = `det_classify.conical_N()`; N(eta = 0) = 2F'^2(F^2 - 1)(FF'' + F'^2); dN/dF''(0) = 2F'^2 F (F^2 - 1) |
| `planted_bessel` | u = c x + g(rho), #162's family, through `Ts` (coefficients in Q(x)), `cc.pair`, `cc.EB`, at the 5 exact jets of `cc.JETS_B` and eps = +-1: O+ + O- = 2g'(g'^2 + 4c^2), w^2 = (g'^2 + 2c^2)/g'^2, {O+, O-} = {O_k, O_m} of `cc.O_closed` exactly, x drops out |
| `planted_series` | for the polynomial shift a = (3, 2, -1/3, 5/7, 1/2, -1/5, 3/11, -2/9, 1/13) (off N = 0): S = 4hE and P = 4h^2(E^2 - w^2B^2) from `Ts` equal the exact rational functions (sympy `cc.printed_block`, `cc.pair`, `cc.EB`, Laurent series by series division in Q(x)) coefficient by coefficient through the tracked precision, for F truncated at degree 6 (at least 2 coefficients compared) and for the exact F (through eta^14); sqrt of a perfect square is exact and sqrt of a truncated series squares back |
| `taylor` | generic: order j linear in a_{j+2} with coefficient 2g^2 f (f^2-1)(j+2)(j+1) for j = 0..9, F''(0) = -g^2/f, N(F) = 0 exactly through eta^9 and first nonzero at eta^10; pm1, pm1m: the coefficient 12 j(j+1) g^3 for j = 1..10, F''(0) = +-(1/6 - g^2), N = 0 through eta^10, first nonzero at eta^11; even: a = 1, 0, 2/5, 0, -22/125, 0, 998/10625 as printed in #167, the order-4 coefficient 64b^3(5b - 2) at 5 values of b, N = 0 through eta^16, first nonzero at eta^18 |
| `taylor_num` | N = 0 integrated from eta = 0 by `mpmath.odefun` (30 digits, tolerance 1e-24, Newton on F'' from the series' guess) for (f, g) = (2, 1), (1/2, 1), (-3, 1/2): F and F' equal the exact a_0..a_11 series to 1e-11 relative at eta = 1/100, 1/50 |
| `obstruction` | per family the leading exponents and coefficients (EXPECT in the script): generic O+ = -2g^3(f^2+1)/(f^2-1) eta^3 + ... (zero through eta^2), O- = -8g(f^2-1) eta^-1 + ...; pm1 O+ = -g^2/3 eta^2, O- = -4(24g^2+1)/3; pm1m the negatives; even O+ = -288/3125 eta^6, O- = -3712/125 eta^2; both known past the leading term; h, S11, w^2 leading terms as declared (h > 0, S11 < 0, w^2 > 0, so the pair is real) |
| `normalization` | on generic, pm1, pm1m: k' = L2 + wL1 and m^ = -(g/2) eta^2 (L2 - wL1) have no negative exponents, m^(0) = (1, F(0), 0), and k^ ^ dk^ = E + wB, m^ ^ dm^ = (g^2/4) eta^4 (E - wB) start as declared: generic -2g(f^2+1)/(f^2-1) eta and -2g(f^2-1) eta (both vanish at eta = 0); pm1: -1/3 and -(24g^2+1)/3 eta^2; pm1m: +1/3 and +(24g^2+1)/3 eta^2 |
| `truncation` | F through a_m for m = 3..NMAX: every run agrees with the m = NMAX run on all common coefficients of O+ and O-; the table of the first m at which each declared leading coefficient is known and final |
| `symmetry` | generic: (f, g) -> (-f, -g) maps every one of the 16 coefficients of O+- to its negative; g -> -g maps the sum and the product of O+ and O- to their values at -eta; pm1m(g) = -pm1(-g) coefficientwise; even: only even exponents |
| `zero_set` | the leading coefficient of each of the 8 series factors (numerator by `factor_list`); every irreducible factor is an excluded locus of the family (f, f +- 1, g on generic; g on pm1, pm1m) or has no real root, so the zero set inside the family is empty |
| `coord_num` | k = u_rho(L2 +- wL1) built numerically at 40 digits from u(x, rho) = F(x/rho) (the exact Taylor polynomial), k ^ dk from `mpmath` numerical derivatives (`cc.coord_O`: no E, B), against the series times rho^-3 at 12 points (generic (2,1), (-3,1/2), (1/2,1/3); pm1 g = 1/2; pm1m g = -1/3; even; eta = 1/100, 1/200; rho = 1/2): relative 1e-8 |

## Amendments made in development, before this README (so the criteria above are the amended ones)

- `taylor_num`: the first draft compared at eta = 1/50, 1/20 with 1e-11; at (f, g) = (1/2, 1) the truncated series (a_11) misses
  by 7.9e-9 at eta = 1/20 (the series' truncation, ratio 2^12 to the 1/50 value). The points moved to eta = 1/100, 1/50.
- `coord_num`: the first draft used eta = 1/50, 1/100 with 1e-8; at (2, 1) and eta = 1/50 the O+ series (known below eta^9)
  differs from the exact-polynomial value by 1.1e-7 (truncation: scales as eta^6). The points moved to eta = 1/100, 1/200.
- `planted_series`: the first draft truncated the shift at degree 4 (P then had no compared coefficient) and demanded 3
  compared coefficients; it now truncates at degree 6 of a degree-8 shift and demands 2. The first form of `ser-prec`
  (the derivative and inverse over-claiming one order) did not fire, because the claimed orders stay inside the true ones;
  it was replaced by an over-claim of two orders on the input, and `ser-trunc` was added. The first exact comparison used
  `sympy.cancel` and did not finish in 10 min; the Laurent series are now taken in the field Q(x) (0.3 s).
- `normalization`: a first run had the exponent of the scaling lam reversed (a coding error, not a result).
- `trunc-over` (the run with F through a_{n-1} claims two more known orders) did not fire in its development run
  (`dev/ctl_dev/trunc-over.log`: truncation passed): the comparison range is capped by the longer run's precision, so an
  over-claim inside it is invisible. It was replaced by `trunc-drop` (the run with F through a_{n-1} has a_{n-2} set to 0),
  which fires at eta^7 of O- on the generic and pm1 families (probe `dev/scratch/dev4.py`).

## Controls and their computed effects

Each mutation is local to its check (a flag read only inside the target check; the other checks call the unmutated
functions). Effect computed in the development run `dev/ctl_dev/<name>.log` (the mutation with `--only=<target>`; exit 1,
the target FAIL, the detail below). The record runs every check under every mutation (`--controls=...`); a control must
fail its target and no other check (the runner prints FIRED, SILENT or EXTRA).

| control | target | change | computed effect (development run) |
|---|---|---|---|
| `n-ysign` | `hats_n` | hats built with Y of the opposite sign | 8 det of the hats no longer equals `conical_N` (False); the two eta = 0 identities stay True |
| `bes-sum` | `planted_bessel` | expects O+ + O- = 2g'(g'^2 + 2c^2) | the sum identity False; w^2, the pair and the x test stay True |
| `bes-ode` | `planted_bessel` | the jets of g from the ODE with -eps | the pair comparison False; the sum and w^2 (even in eps) stay True |
| `ser-dr` | `planted_series` | d/d rho of a function of eta as +eta f' | S and P differ from the exact rational functions on the truncated and on the exact F (4 of 4 comparisons False) |
| `ser-trunc` | `planted_series` | the truncated shift loses its second-highest coefficient | S on the truncated shift False (P stays True); the exact-F comparisons True |
| `ser-prec` | `planted_series` | the truncated shift claims two more known orders | S on the truncated shift False through eta^5 (P stays True) |
| `tay-a2` | `taylor` | a_2 = -g^2/f | F''(0) = -g^2/f False and N(F) first nonzero at eta^0; pm1, pm1m, even stay True |
| `tay-even` | `taylor` | even solution with b1 = 1/2 | the printed coefficients False and N first nonzero at eta^4; the cubic test and the other families True |
| `num-g` | `taylor_num` | integration starts from 1.001 g | worst relative difference 1e-3 against 1e-11 |
| `eb-cross` | `obstruction` | `cc.EB` with the L2 ^ d(w^2) ^ L1/(2w^2) term dropped from B | the declared leading terms of O+ and O- False on all four families; h, S11, w^2 stay True |
| `norm-scale` | `normalization` | m^ = -(g/2) eta m' | regularity and m^(0) = (1, F(0), 0) False on generic, pm1, pm1m (the pole of k' stays True) |
| `trunc-drop` | `truncation` | the m = n-1 run has a_{n-2} = 0 | the agreement False on generic, pm1, pm1m; even True |
| `sym-sign` | `symmetry` | expects O+- (-f, -g) = +O+- (f, g) | generic and pm1 sign tests False; the mirror and parity tests True |
| `zset-add` | `zero_set` | O-'s leading coefficient on the generic family times (g - 1) | the zero set inside the family is {g - 1 = 0}, not empty |
| `coord-u` | `coord_num` | k_t = alpha - beta u | worst relative difference 1.1e10 |

## Runs of record

From the worktree root, nice 10, detached:

    python3 notes/warp/conical_closure_eta0.py --no-controls                              # RAW/record/run_01 (the 11 checks, about 4 min)
    python3 notes/warp/conical_closure_eta0.py --controls=<list> --skip-baseline --logdir=RAW/record/ctl_A   # 8 controls
    python3 notes/warp/conical_closure_eta0.py --controls=<list> --skip-baseline --logdir=RAW/record/ctl_B   # 7 controls

(two processes at a time). The output file of the repository is the baseline log followed by the 15 control lines.
Stop condition: a single run not finished in 1 h is stopped and reported.

## Files

- `dev/`: `dev_baseline_01.{log,err,rc}` (the first full run of the 11 checks, 240 s, exit 0, peak 90 MB; not of record),
  `ctl_dev/` (the development runs of the controls), `scratch/` (the prototype `proto1.py`, `proto2.py`, the f = +-1 probe
  `explore_f1.py`, the timing probe `prof1.py` and the development drivers).
- `record/` (written after this README was committed at raw a38a4017; script commit 06c0c84, unchanged since): `run_record.sh` (the launcher),
  `run_01.{log,err,rc}` (the 11 checks: 11 of 11 pass, exit 0, 203 s, peak 89.7 MB under `/usr/bin/time -l`), `ctl_A/`, `ctl_B/` (the logs and exit codes
  of the 15 controls, each run with all 11 checks; every control exits 1, fails its target check and no other: `ctl_A.out`, `ctl_B.out` print FIRED 15 times),
  `conical_closure_eta0_output.txt` (= `run_01.log` followed by the 15 control lines; the copy in the repository).
  Nothing in the runs of record failed, was stopped, or disagrees with the criteria above.
