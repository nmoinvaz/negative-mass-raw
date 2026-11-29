# I483-rpi5: resid13's rank test at 20 random points and symbolically, run of record, logs and development runs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/483
Branch: `wip/i483-rank13` of nmoinvaz/negative-mass (worktree `~/Source/negative-mass-i483`, off eb98cf7), script
`notes/warp/conical_closure_ind_k13_rank.py`. It imports `conical_closure_ind_k13.py` (#433) unchanged, and through it
`conical_closure_ind.py` (#347), `conical_actual_ind.py` (#372), `conical_limit.py` (#159). Python 3.14
(`~/Source/negative-mass-venv314`), sympy, mpmath. At most 2 processes, nice 10.

Question. #433's `resid13` shows that det R_3 of the typed K = 13 series has no nonzero coefficient below nu^20 and that
the response of det R_3 to a_{n,j} + 1 first shows at nu^(n+6). At nu^(n+6) the responses p_{n,j}(T), j = 0..J_n,
J_n = n/2 - 1 (the typed T-degrees), are the rows of a matrix M_n (columns T^0..T^5). Linear independence of the rows
(rank 5 of 5 at n = 10, 6 of 6 at n = 12) says det R_3 = 0 fixes a_{n,*} order by order. #433 ran that at one point,
(F, C) = (3/2, -5/7). Acceptance of #483: full rank at 20 random rational (F, C) points, a determinant not identically
zero as a polynomial in F, C, and `rank-dup` still firing.

## Declared before any point was drawn

Seed and scheme of the 20 points (written before the script drew them, before any run of it):
`rng = random.Random(483)`; for each of 20 points in order: `F = s * p / q` with `s = rng.choice([-1, 1])`,
`p = rng.randint(1, 20)`, `q = rng.randint(1, 12)`; then `C = r / w` with `r = rng.randint(-20, 20)`, `w = rng.randint(1, 12)`
(exact `Fraction`). F = 0 is excluded by construction (the typed series has 1/F terms). The point of #433,
(3/2, -5/7), is run in addition as a regression, so 21 points. The planted matrices use `random.Random(4830)`, same scheme.
No point is replaced, added or removed after the first draw; a point at which a check fails stays in the record.

## What was seen before this file was written

A structure-only exploration (scratchpad, not kept): the first-order coefficient of det R_3 after a_{n,j} + 1, for
(10,0), (10,4), (12,0), (12,5), computed symbolically in 1 to 2 s each, contains F and T only (no C) and has T-degree j.
Nothing else of the matrices (entries, determinant, ranks away from #433's point) had been read.

## Predicted before the first run (each can fail)

1. The matrices do not contain C. The rank at a point (F, C) depends on F only; the 21 points then give 21 values of F, and
   route B (below) tests the absence of C by running the whole pipeline at the point.
2. Closed form. L = the linearization of det R_3 about the leading background u = F + a_{2,0} nu^2 (a_{2,0} = -2F,
   #159), evaluated at rho = 1, x = eta. For the formal mode nu^n, L[nu^n] = lambda_0(n, F) nu^(n+6) + O(nu^(n+8)),
   and since L has n-independent coefficients and nu^n T^j = (-d/dn)^j nu^n,
   p_{n,j}(T) = sum_{i=0..j} C(j, i) (-1)^i lambda_0^(i)(n, F) T^(j-i)
   (the T^j coefficient of row j is lambda_0(n, F), rows are lower triangular).
   So M_n (columns T^0..T^J_n) has det M_n = lambda_0(n, F)^(J_n + 1), and rank full iff lambda_0(n, F) != 0, for any T-degree
   of the ansatz. #159's free parameter C = a_{4,0} predicts lambda_0(4, F) = 0 and M_4 of rank 1 of 2 (the row of a_{4,0}
   is zero); n = 2, 6, 8, 10, 12 full rank (1 of 1, 3 of 3, 4 of 4, 5 of 5, 6 of 6).
3. Rank drops, if any, happen only at the real roots in F of lambda_0(n, F); a random point hits one with probability 0.

## Checks (a failed check is a result; no bar is changed after seeing data)

Status words as in AGENTS.md. "Route A" = #433's own `perturbed_det` on the symbolic series in Q(F, C) (the code of
`resid13`), "route B" = the same function on the series with (F, C) replaced by the point before the arithmetic,
"route C" = a derivation of lambda_0 by sympy differentiation of an explicit function in (x, rho), sharing none of the
Ser/Q(F,C,B)-field/chain-rule-jets code (it shares the Ricci block `ci.block3()` of #347 and the typed value
a_{2,0} = -2F of #159).

| name | what it asserts | bar |
|---|---|---|
| planted_rank | the functions that do the rank and determinant (`rank_at`, `sym_det`) on planted matrices of known rank through the same code path: P1 6x6 over Q[F, C] with det = (F - C)(2F + C - 1) (exactly, expanded); rank 5 at three planted points on its zero set, 6 at 20 points drawn from `Random(4830)`; P2 6x6 with the last row a combination of two others: det = 0 identically, rank 5 at the 20 points; P3 5x6 with a zero last column and a planted 5x5 minor: minor equal, rank 5; P3d the same with a dependent row: minor 0, rank 4. [checked symbolically] | every one of these exact |
| matrices_A | route A at n = 2, 4, 6, 8, 10, 12: first order of det R_3 after a_{n,j} + 1 is nu^(n+6) for every entry except (4,0) (whose response at nu^10 is 0); entries contain F and T only, T-degree <= j [checked symbolically] | exact |
| known_ranks | M_n at the 21 points by route B has rank 1 of 1, 1 of 2, 3 of 3, 4 of 4 at n = 2, 4, 6, 8: the real code path with a known rank drop (n = 4, the free C of #159) and known full ranks [numerical evidence is not used: exact rationals; checked symbolically at the points] | rank equals the prediction at every point |
| rank20 | M_10 and M_12 by route B at the 21 points: rank 5 of 5 and 6 of 6 (columns T^0..T^5; the T^5 column of M_10 is zero) [checked symbolically at the points] | rank = number of rows at every point |
| routes_AB | route A evaluated at each point equals route B entry by entry, n = 2..12, exact [checked symbolically] | equal at 21 of 21 points, all n |
| sym_det | det M_n over Q(F, C) for n = 10, 12 (and 2..8) is not identically zero; reported with its factorization and real roots in F; for n = 4 the 2x2 determinant is 0 and the rank over Q(F, C) is 1 [checked symbolically] | det_10 != 0, det_12 != 0 as polynomials (numerator); equals the product of the diagonal entries |
| route_C | lambda_0(n, F) by route C as a closed form in n and F; p_{n,j} from the formula of prediction 2 equal route A's entries exactly for every (n, j), n = 2..12; lambda_0(4, F) = 0; det M_n = lambda_0^(J_n + 1) [checked symbolically] | exact equality of all 2 + ... + 6 + ... entries (21 rows) |
| rank_dup_fires | #433's own `resid13`: `conical_closure_ind_k13.py --only=resid13` exits 0, and `--only=resid13 --mutate=rank-dup` exits 1 with failed set exactly {resid13} | as stated |
| deps | `conical_closure_ind_k13.py`, `conical_closure_ind.py`, `conical_actual_ind.py`, `conical_limit.py` have no diff against HEAD | clean |

What is shared. Route A and route B share the Ser class, the field Q(F, C, B), the Ricci block, the chain-rule jets and
the typed table (they differ in specializing before or after the arithmetic, and in route B's C being a number). Route C
shares only the Ricci block and a_{2,0}. `rank_at` and `sym_det` are shared by every rank statement, and are the
functions the planted matrices test.

Error bars. Everything is exact rational or exact polynomial arithmetic; no float, no estimator.

### Controls to be written before the first reading of real data (`--mutate=NAME`)

Each is a subprocess of the record run; FIRED needs exactly the declared checks to fail. The set of checks each mutation
is *intended* to hit is given here; the declared sets are fixed from the development pass (every mutation run once) and
written into `MUTATIONS` of the script and into the table below before the record run.

| mutation | what it does | intended target |
|---|---|---|
| plant-wrong | planted_rank expects the P1 determinant 2(F-C)(2F+C+1) | planted_rank alone |
| det-bug | `sym_det` with the matrix entry (0,0) set to 0 | planted_rank, sym_det (the function is shared) |
| dup-row | the n = 12 row 1 made equal to row 0, in route A's and route B's rank and determinant readers | rank20, sym_det |
| dup-row-pt | the same in route B's rank reader only | rank20 alone |
| n4-fill | the n = 4 row of a_{4,0} replaced by (1, 0, ...) in route B's rank reader | known_ranks alone |
| pt-shift | route B evaluated at F + 1/1000 | routes_AB alone |
| c-jets | route C with the sign of u_rho,rho flipped | route_C alone |
| ser-a2 | #347's own: a_{2,0} = -F in the series input of routes A and B | route_C at least (routes A, B change together; route C types -2F) |
| jets-urr | #347's own: u_rho,rho = (2 eta F' - eta^2 F'')/rho^2 in the chain-rule jets of routes A and B | route_C at least |
| dup-expect | `rank_dup_fires` expects #433's `--mutate=rank-dup` run to pass | rank_dup_fires alone |
| deps-ref | `deps` compares against the commit before `conical_closure_ind_k13.py` was added | deps alone |

Not mutated, and why: the Ricci block (shared by routes A, B, C; #347's `ricci` check covers it) and the typed a_{n,j}
(the rank test does not read them: the response at nu^(n+6) depends only on the leading background, and `transcription`
and `resid13` of #433 test the typed values).

## Development runs, controls, record

(see the sections below; the record is at the end)

### Development run d03 (first baseline of all nine checks, `dev/d03_baseline.log`; read before any record run)

Seen: `planted_rank`, `rank20` (rank 5 of 5 at n = 10 and 6 of 6 at n = 12 at all 21 points), `routes_AB` (126 matrices
equal), `sym_det`, `rank_dup_fires`, `deps` passed. Three checks failed, none from the acceptance criteria. The controls
loop crashed on the undeclared sets (expected; the sets are filled in below after the development pass).

1. `matrices_A`: my code asserted "diagonal nonzero" at n = 4. That contradicts prediction 3 (λ₀(4, F) = 0, so the
   diagonal of M_4 is zero and its rank is 1 through the sub-diagonal). A coding slip against the declared prediction.
   Change: for n = 4 the code asserts row (4,1) = (nonzero, 0, ...) and the diagonal zero; n != 4 unchanged.
2. `known_ranks` and `route_C` both disagree with the declared text at n = 2 only. At the random point F = 1/2 route B
   gives rank 0 of 1 at n = 2 (the declared text said 1 of 1), and route C's linearization differs from route A in the
   single entry (n, j, T-power) = (2, 0, 0). Cause (derived, then confirmed by `explore_n2`, a scratch script that
   builds det R_3 of u = F + a nu^2 exactly): at n = 2 the perturbed mode is the background itself, det R_3 at nu^8
   is the cubic D(a) = -8 a^3 (2F + a), and #433's `perturbed_det` adds 1 to a_{2,0}, a finite step. Its response
   D(-2F + 1) - D(-2F) = 8 (2F - 1)^3 is route A's entry; the derivative (route C) is 64 F^3. The rank drop at F = 1/2
   is where a_{2,0} + 1 = 0, a property of the finite step and not of the linearization. The quadratic terms of the
   response are at nu^(2n+6) for n >= 4 (the formula rows equal route A at every other entry, n = 4..12).
   Change, disclosed: n = 2 is taken out of the "formula equals route A" comparison and out of the "rank 1 of 1"
   expectation; `known_ranks` expects rank 0 at n = 2 where det M_2 = 0 and 1 elsewhere, with the exact cubic as the
   source of the expectation, and `route_C` asserts that route A's n = 2 entry equals D(-2F + 1) - D(-2F) (from an
   explicit function of (x, rho)) and prints the derivative beside it. The declared n = 2 prediction ("rank 1 of 1 at
   n = 2") was wrong at F = 1/2. n = 2 is not an acceptance criterion; the discrepancy goes in the report as it
   stands. New mutations `n2-zero` (known_ranks alone) and `n2-lin` (route_C alone) test the new n = 2 lines.
3. The closed form first read in d03: λ₀(n, F) = -16 F^3 n (n - 4), hence det M_n = (-16 n (n - 4))^(n/2) F^(3n/2), a
   nonzero constant times a power of F, independent of C. Not asserted as a literal in code; printed by `route_C` and
   compared with route A's determinants by `sym_det`.
4. Added mutations `dup-row-sym` (sym_det alone) so every check has a sole-target mutation.

### Development passes over the mutations (`dev/m_*.log`, `dev/m2_*.log`; launchers `dev/run_dev_muts.sh`, `dev/run_dev_muts2.sh`)

Pass 1 (`run_dev_muts.sh`, 14 mutations, each a full run without the subprocess checks it does not target) and pass 2
(`run_dev_muts2.sh`, four re-runs and `ma-order`, after the script fixes below). Slips found, all in the new script
(none changes an acceptance check or a bar):

1. `n4-fill` was SILENT in pass 1 (exit 0, nothing failed): the filled row (1, 0, ...) is proportional to row (4,1) =
   (x, 0, ...), so the rank stays 1. The mutation text changed to (0, 1, 0, ...), which is independent of it; in pass 2
   it fails `known_ranks` alone.
2. `pt-shift` also failed `known_ranks` in pass 1: the shift (F + 1/1000) moved the point away from F = 1/2 where the
   n = 2 rank is 0. The shift now applies inside `routes_AB` only (comparison against route B at the shifted point);
   pass 2: `routes_AB` alone.
3. `ser-a2` and `jets-urr` of pass 1 are void: `G_sym()` opens a `ci_ctx()` inside the one of `rows_A`, and the inner
   `finally` reset `ci.MUT = None` while the outer context was still open, so the first evaluation of a process ran
   unmutated (seen as route A's n = 2 entry equal to 8(2F - 1)^3 under `jets-urr` while route B had -896, and
   `routes_AB` failing). `ci_ctx` now restores the previous value. The baseline has no mutation and is not affected.
   Pass 2 gives {matrices_A, known_ranks, sym_det, route_C} for both.
4. `det-bug` fails {planted_rank, sym_det, route_C}: `route_C` also reads determinants through `sym_det`. The intended
   target text above said {planted_rank, sym_det}.
5. `ma-order` was added after pass 1 because `matrices_A` had no sole-target mutation (it expects the first order n + 7);
   pass 2: `matrices_A` alone.

Declared failing sets (fixed here, before the record run; every check has at least one mutation that fails it alone):

| mutation | declared failing checks | sole target of |
|---|---|---|
| plant-wrong | planted_rank | planted_rank |
| det-bug | planted_rank, sym_det, route_C | |
| dup-row | rank20, sym_det | |
| dup-row-pt | rank20 | rank20 |
| dup-row-sym | sym_det | sym_det |
| ma-order | matrices_A | matrices_A |
| n2-zero | known_ranks | known_ranks |
| n4-fill | known_ranks | known_ranks |
| n2-lin | route_C | route_C |
| c-jets | route_C | route_C |
| pt-shift | routes_AB | routes_AB |
| ser-a2 | matrices_A, known_ranks, sym_det, route_C | |
| jets-urr | matrices_A, known_ranks, sym_det, route_C | |
| dup-expect | rank_dup_fires | rank_dup_fires |
| deps-ref | deps | deps |

`ser-a2` and `jets-urr` leave `rank20` and `routes_AB` passing: both routes carry the mutation, so they agree, and the
rank stays full; `route_C` (which types a_{2,0} = -2F and its own jets) and `matrices_A`'s structure are what see them.
`deps` and `rank_dup_fires` run only in the baseline and in their own mutations (each mutation run skips them, as the
declared sets assume).

## Record (run of record: script commit 50fc730, `logs/record_commit.txt`; output and note committed at ee1aff8 and 2b3963f)

Launcher `logs/run_record.sh`, started 12:45 PST on rpi5 (nice 10, one process, detached), exit 0 (`logs/record.rc`),
stdout in `logs/record_output.txt` (= `notes/warp/conical_closure_ind_k13_rank_output.txt`), stderr empty
(`logs/record_stderr.log`), one log and one `.rc` per control (`logs/ctl_*.log`). Baseline 220 s, the 15 controls about
55 min in all.

| check | verdict | numbers |
|---|---|---|
| planted_rank | pass | P1/P2/P3/P3d: det, rank at the zero set, rank = #nonzero diagonal at 20 of 20 points each |
| matrices_A | pass | n = 2..12: first order nu^(n+6) (a_{4,0} excepted), F and T only, lower triangular, C absent |
| known_ranks | pass | ranks 1 of 2 (n = 4), 3 of 3, 4 of 4 at all 21 points; n = 2: 1, and 0 at F = 1/2 |
| rank20 | pass | n = 10 rank 5 of 5, n = 12 rank 6 of 6, at all 21 points |
| routes_AB | pass | 126 matrices, route A at the point = route B entry by entry |
| sym_det | pass | det M_6, M_8, M_10, M_12 = -7077888 F^9, 68719476736 F^12, -815372697600000 F^15, 13132496513412366336 F^18; n = 4 det 0, rank 1 over Q(F, C) |
| route_C | pass | lambda_0 = -16 F^3 n (n - 4), order nu^6; formula rows = route A for n = 4..12; n = 2 cubic reconciled |
| rank_dup_fires | pass | `--only=resid13` exit 0; `--mutate=rank-dup` exit 1, failed exactly resid13 |
| deps | pass | the four imported scripts have no diff against HEAD |

Controls: 15 of 15 FIRED on exactly the declared sets (`logs/ctl_*.log`). The acceptance criteria: full rank at every
point (yes: 21 of 21 at n = 10 and 12), a determinant not identically zero as a polynomial in F, C (yes: a nonzero
constant times a power of F; no C), `rank-dup` still firing (yes).

Reported disagreements and limits:

1. The declared n = 2 prediction ("rank 1 of 1") was wrong at F = 1/2 (d03/d04): the finite step of #433's
   `perturbed_det` at n = 2 is not the derivative. n = 2 is outside the acceptance and outside #433's statements.
2. The statement that the quadratic terms of the response start at nu^(2n+6) was a derived expectation, not checked
   directly; what was checked is that route A equals route C's linearization at n = 4..12.
3. The closed form for general n is route C's; it was compared with route A at n = 4..12 only.
4. The commit `50fc730` title is 84 characters (limit 72); it is pushed and not amended.
5. `deps` and `rank_dup_fires` run in the baseline and in their own controls only.
