# I378-mac: weight-8 reduction of #316's system with the Euler-sum closure, the free masters, PSLQ and the controls

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded; `~/Source/negative-mass/.venv`, Python 3.14.7, mpmath 1.3.0 pure-Python backend, sympy 1.14.0). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i378-me` (Claude Code, Sonnet 5.5, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/378 ("Extend the reduction to weight 8 and find where ζ(5,3) enters f₈"). Worktree `~/Source/negative-mass-i378`, branch `wip/i378-weight8` (from `wip/i377-euler-masters`, e0cbe61 = main + #316 + #377).
Scripts (not in this folder, `notes/wormhole_largeD/`): `order9_reduce.py` (driver, checks, `--mutate=NAME`), `order9_reduce_mv.py` (the exact system: generators, tables, Beta, mean value, IBP), `order9_reduce_es.py` (Euler-sum relations), `order9_reduce_mzv.py` (multiple zeta values to weight 8), `order9_reduce_num.py` (quadrature: nodes, masters, direct evaluators).
Reruns are numbered (`dev_*`, `run_NN`, `ctl_*`); no log is overwritten. `ctl_queue.sh` runs the mutations.

## What this folder holds

Logs (`*.log`, `*.err`, `*.rc`), saved outputs and the declared criteria of the weight-8 extension of #316's reduction (the exact system of the Beta function, mean values of holomorphic monomials and integrations by parts) with the closure of #377 (Euler sums), the list of masters it leaves free, their derivation, their identification by PSLQ, and the place where ζ(5,3) enters.
Notation: ⟨f⟩ = ∫₀^{π/2} f dθ; lt = ln(2 cos θ); f = ln(1 + z) = lt + iθ, z = e^{2iθ}; L_n = Li_n(−z); S_{n,p} the Nielsen polylogarithms of −z; a master has the weight of its integrand and a value π × (a weight-w constant).

## Rule of this task

**#315's identified f₈ (the term with ζ(5,3), coefficient −413696 = −2¹²·101) is the target, not an input.** It is read only by criterion F below (declared here, made last). Nothing of #315's `omega7.md` is used before.
The exact relations (Beta function, mean values, integrations by parts) and #377's Euler-sum route are inputs. No PSLQ result enters the derivation; PSLQ only identifies the quadrature values and is compared with the derivation.
No sentence in the note claims novelty. The prior work used: #263, #264, #316, #377 and the literature in the note.

## The reduction (what is computed)

1. **The ring.** #316's system (`order8_reduce_mv2.py`) is the exact relations among the masters ⟨lt^j θ^a (generators)⟩ of weight ≤ 7: the Beta function (⟨lt^j θ^a⟩), the mean value ⟨Re H⟩ = 0 of every holomorphic monomial H, and integrations by parts ⟨F′⟩ = F(π/2), over the generators lt, θ, C = Cl₂, D₃, G₄ … G₇, K₂, P₁₂, Q₁₃, P₁₃ (the *old ring*, 4 free masters at weight 7).
   `order9_reduce_mv.py` extends it to weight 8 (the *extended ring*): the generators G₈ (Li₈) and the Nielsen parts P₂₂, Q₂₂, P₁₄, Q₁₄, P₂₃, Q₂₃, P₃₂, Q₃₂, i.e. 21 generators and 5 constants (π, ζ(3), ζ(5), ζ(7), ζ(5,3)). The old ring is kept as `ring="old"`, so the weight-7 part can be reproduced unchanged.
2. **Free masters.** Solve the system without Euler sums, list the masters it leaves free (weights 7 and 8).
3. **Euler-sum closure** (#377's route, for every holomorphic monomial H of the ring): ⟨(2 cos θ)^b Re H(−z)⟩ = (π/2) G(b) Σ_n ã_n (−b/2)_n/(1 + b/2)_n, expanded in b; each coefficient is a Q-combination of Σ n^{−p} Π nested harmonic sums, converted by the stuffle product to multiple zeta values, and reduced to π, ζ(3), ζ(5), ζ(7) and **ζ(5,3)** (the one free value at weight 8: 64 unknowns, rank 63) by stuffle and shuffle products of admissible pairs, duality and Hoffman's relation (`order9_reduce_mzv.py`, `order9_reduce_es.py`). Each row is a relation ⟨lt^j Re H⟩ = closed form. Added to the system, they determine every master of weight ≤ 8 (FULL).
4. **Where ζ(5,3) enters** (ZW): a master of integrand weight w has the value π × (a constant of weight w). The constants of weight ≤ 7 contain no ζ(5,3) (weight 8); at w = 8 the basis is π⁸, π²ζ(3)², ζ(3)ζ(5), ζ(5,3). ZW lists the masters whose derived closed form contains ζ(5,3), by weight.
5. **PSLQ** of the six free masters of weight 8 (read from the run, not typed), each divided by π, in the basis (π⁸, π²ζ(3)², ζ(3)ζ(5), ζ(5,3)), on the quadrature values of the record grids. The identification is compared with the derivation.

**Taken from the literature (named in the note):** the Beta integral; stuffle and shuffle products, duality and Hoffman's relation for multiple zeta values; Cauchy's theorem (the exact system of #316). **Derived here:** the extended system, the Euler-sum rows, every MZV of weight ≤ 8 (exact linear algebra), every closed form. **Not used:** published closed forms of Euler sums; #315's f₈ (criterion F).

## The quadrature (numerical side)

`order9_reduce_num.py`: Gauss–Legendre panels in v = tan θ with a tail cutoff V, working precision `dps`, every generator evaluated at the nodes (Clausen functions by mpmath, K₂ by a cumulative panel integral, the Nielsen parts by cumulative panel integrals of the previous order, the sign conventions of the exact tables); the masters are weighted sums over the nodes. Two grids of record: **(80, 1/4, 34, 145)** (10880 nodes) and **(96, 1/3, 36, 150)** (10368 nodes), which differ in node count, panel width and tail cutoff; the control grid (30, 1/2, 14, 60) (840 nodes) is for the node mutations.
Digits budget of PSLQ: d = (the digits the masters on the two record grids agree to, check GRID) − 20, tolerance 10^−(d−10), height bound 10¹². A relation counts as found when (n + 1) log₁₀(2H + 1) + 1 + 30 < d (n = 4 basis elements), H its height. The budget is measured on the quadrature, not set from the derivation.

## Checks and bars

Each check can fail; each has a mutation below that fires it. Every bar is for the nominal run.

| id | check | bar |
|---|---|---|
| MZ1 | the MZV relation system through weight 8 is consistent; its solution is determined by ζ(2), ζ(3), ζ(5), ζ(7) except one free value at weight 8 (rank 63 of 64, ζ(5,3)) | exact |
| MZ2 | every admissible MZV of weight 2 … 8 (127 values) from the exact reduction against the numeric iterated-integral evaluator | ≥ 45 digits |
| TB1 | the exact tables A_n, B_n (n = 1 … 8) against clcos, clsin at three angles | ≤ 10⁻³⁰ |
| TB2 | the derivative law of every generator (the table `DER`) against mp.diff of the direct function at θ = 0.9 | ≤ 10⁻²⁰ |
| TB3 | the value of every generator at θ = π/2 (the table) against the direct evaluators | ≤ 10⁻³⁰ |
| TB4 | the holomorphic blocks f, L₂ … L₈ and six Nielsen functions (real and imaginary parts) against mpmath at three angles | ≤ 10⁻³⁰ |
| CONS | no relation is inconsistent (Beta, MV, IBP, ES) through weight 8 | exact |
| FULL | with the Euler-sum relations no master of weight ≤ 8 stays free | exact |
| RES0, RES1 | the solution substituted into every relation without (358) and with (550) the Euler sums: 0 nonzero residuals (sympy) | exact |
| PL8 | 74 weight-8 relations (every MV and ES row of a pure kind, one ES row per Nielsen function present) against mp.quad of the defining integrand (an independent code path from the nodes of the quadrature) | ≤ 10^−(NQ−15), NQ = 45 in the run of record |
| W7A | **planted:** the old ring without Euler sums leaves the same four free masters as #316 and its solution equals `order8_reduce_mv2.py`'s after substituting its free masters (105 + 4 masters of weight ≤ 7) | 0 differences |
| W7B | **planted:** the old ring with Euler sums determines every master of weight ≤ 7 and equals #316's identified closed forms (63 compared, 2 zero) | 0 differences |
| W7C | **planted:** #377's five derived weight-7 masters equal the closed forms of this code | 0 differences |
| W7D | the extended ring leaves the 109 masters of weight ≤ 7 of the old ring unchanged | 0 differences |
| W7E | the extended ring without Euler sums leaves two masters of weight 7 free (named from the run) and, with their Euler-sum values, reproduces #377's five masters | 0 differences |
| ND4 | four interior nodes: every generator at the node against the direct evaluator (clcos, clsin, mp.quad of the integral representation) at 40 digits | ≤ 10⁻³⁰ |
| ND6 | K₂ at the last node against π³/24; ⟨1⟩ against π/2; ⟨lt²⟩ against π³/24 | ≤ 10⁻⁵⁰ |
| BETA | 24 Beta moments (exact series) against the quadrature; seven planted weight-7 and 8 moments against mp.quad at 60 digits | ≤ 10⁻⁹⁰; ≤ 10⁻⁴⁰ |
| REL0, REL | every relation of the system (358 without, 550 with Euler sums) against the quadrature | ≥ 100 digits |
| SOL | the 270 closed forms of weight ≤ 8 (Euler-sum closure) against the quadrature | ≥ 100 digits |
| GRID | the masters on the two record grids agree | ≥ 60 digits |
| PC1 | **planted truth for PSLQ:** a weight-8 combination with arbitrary coefficients of height 6·10⁶ and divisor 2835·10⁴ (none taken from #315) is found in the basis, with the same function and budget as the masters | found and equal |
| PS:name | each free master of weight 8: found (budget rule); equal to the derived coefficients; fails in the perturbed basis (ζ(5,3) + √2·10⁻³); fails in the basis without ζ(5,3) when the derived coefficient of ζ(5,3) is nonzero | all four |
| PS | all six free masters pass | all |
| ZW | ζ(5,3) enters no master of weight ≤ 7 and some of weight 8 (the list) | exact |

### Mutations (`--mutate=NAME`); the set of checks that fire is declared here, before the controls of record

A mutation must make `SUMMARY FAIL` and exit status 1; the declared set is the checks of its own step that must fire (`declared_sets.json`, read by `ctl_summary.py`; for `pslq_*` it names PS, and the six PS:name fire with it). Other checks may fire too; they are reported, not declared. `base` is the unmutated run at the same settings (`--nq=20` for the exact mutations, which only lowers PL8's precision).

| name | what is broken | fires |
|---|---|---|
| `base` | nothing | no check |
| `der_P22` | dP₂₂/dθ doubled (wrong derivative law) | TB2 |
| `der_Q14` | dQ₁₄/dθ doubled | TB2 |
| `val_P22` | P₂₂(π/2) = π⁴/90 instead of π⁴/360 | TB3 |
| `val_P23` | P₂₃(π/2) without its −ζ(2)ζ(3) term | TB3 |
| `ab_B4` | the sign of 2η(3)θ in B₄ | TB1, TB4 |
| `ab_eta` | the sign of η(7) in A₇ | TB1, TB4 |
| `mean` | the real part of L₃ shifted by ζ(3)/8 in the mean-value relations | PL8 |
| `beta` | a ζ(3)/8 term added to the (0,3) coefficient of the Beta expansion | W7A |
| `ibp` | the boundary value of the third IBP row at each weight shifted by π²ζ(3)/5 | CONS |
| `es_f_sign` | the sign of f in the Euler-sum row (ã₁ of f) | W7B |
| `es_S22` | S₂,₂'s word with one 1 too many | PL8 |
| `es_rho_h5` | the β⁵H⁽⁵⁾ term of (−β)_n/(1 + β)_n dropped | W7B |
| `es_G` | the b³ coefficient of G(b) doubled | W7B |
| `no_hoffman` | Hoffman's relation not used | MZ1 |
| `shuffle_drop` | one term of one shuffle product dropped | MZ1 |
| `stuffle_diag` | the merge term of the stuffle product dropped | MZ1 |
| `hoffman_sign` | the sign of one term of Hoffman's relation flipped | MZ1 |
| `mid_split` | the evaluator's split at ½ replaced by 0.6 in one factor | MZ2 |
| `sol_perturb` | one solved weight-8 master perturbed in each system | RES0, RES1 |
| `nd_G6` | the sign of G₆ at the nodes | ND4, REL, SOL |
| `nd_S22` | the sign of S₂,₂ at the nodes | ND4, REL, SOL |
| `pslq_value` | the value of each free master shifted by 10^−d/2 before PSLQ | PS and the six PS:name |
| `pslq_noz53` | ζ(5,3) dropped from the basis of the identification | PS and the six PS:name |

Mutations of #377 that are not implemented here: `conv_stuffle` (the hook is in `order8_masters.py`, which this code does not import), `beta_sign`, `an_*`, `rho_h3`, `G_coef`, `mv_coef`, `xr_term`, `assemble_third`, `zeta_closed`.

## Criterion F (the comparison with #315, declared here, made last)

#315 identified f₈ (the term of Ω₇ with ζ(5,3), coefficient −413696 = −2¹²·101, 13 monomials in the ln 2-free basis, height 2.93·10¹⁰). **This task does not reduce G₉ (that is #379), so it computes no f₈ and compares no value with it.** The comparison is qualitative and made after every result above is final:

- F1: ζ(5,3) is first needed at integrand weight 8 (value weight 9), the weight of G₉'s masters; PSLQ without it fails there (PS:name, third column of its check).
- F2: the list (ZW) of the weight-8 masters that carry ζ(5,3) and their coefficients, with the prime factorization of numerators and denominators, laid beside #315's −2¹²·101. No claim that one follows from the other.

**Result of F (made 2026-11-29 after the controls of record, `omega7.md` of #315 at a04a7a3 read for the first time here):** F1 met: ζ(5,3) is first needed at integrand weight 8, the weight of the masters of G₉, where #315 finds it in f₈ (k = 8); both rest on PSLQ failing without it. F2: `f2_02.log` lists the 98 coefficients; denominators divide 2^a·3^b·5^c, the largest numerator is 117 = 3²·13, no numerator prime exceeds 41, none is divisible by 101, the 2-adic valuations run from −4 to 1 (f₈'s coefficient has 12). No claim that one follows from the other; no discrepancy with #315 was found. The note has the table.

## Amendments (A) to the declarations above, from the development runs

Development runs (not of record) were made with the mutations before this README was committed: `devA_*` (the logs of the jobs that crashed are kept), `devB_*` (the eight that crashed, rerun after the driver fix) and `devC_*` (see A8). Each change below was made after seeing a result, and is listed for that reason.

- **A1. The planted PSLQ control (PC1)** first used −413696 for the ζ(5,3) coefficient, the number in the task brief, which is #315's. It now uses an arbitrary −387331 and arbitrary other coefficients (none from #315), so that no #315 value enters a check before criterion F. PC1 passed with both.
- **A2. The PSLQ budget.** The first PSLQ dev runs set the budget to the working precision (125 digits) and compared GRID on a 46-digit development grid. The quadrature has about 118 digits (the tail cutoff V limits it), so at 125 digits three of the six masters (`lt^2*th*C*P12`, `lt^4*th*K2`, `lt^5*th*C`) were not found. The budget is now d = min(digits the masters on the two record grids agree to, working precision) − 20 = 97, measured on the data, and the second record grid was added so that GRID measures it. The acceptance rule (n + 1) log₁₀(2H + 1) + 1 + 30 < d is unchanged. At 97 digits all six are found; PC1 passes at both budgets.
- **A3. W7E** first expected that the extended ring without Euler sums determines some of #377's five weight-7 masters. It determines none by itself: it leaves two masters of weight 7 free (`lt^4*D3`, `lt^4*th*C`; the old ring leaves four) and the other three follow from them. The check now compares all five with the Euler-sum values of the free masters substituted. The expectation was mine and wrong; the structure was observed, not assumed.
- **A4. `conv_stuffle`** (a mutation of #377) is not implemented here (its hook is in `order8_masters.py`, which this code does not import). Dropped; it was never in `declared_sets.json`.
- **A5. Crashes under mutation.** In `devA`, `der_P22`, `der_Q14`, `val_P22`, `val_P23` and `mean` raised an uncaught `RuntimeError` (an inconsistent relation set without Euler sums), and `no_hoffman`, `shuffle_drop` and `stuffle_diag` an `IndexError` (masters left free in the weight-7 comparison), instead of failing a check. The driver now fails `CONS` for an inconsistent set and gives free masters symbols; the eight were rerun as `devB`. No declared set was changed.
- **A6. `--stats=FILE`** was added to the driver (digits of agreement per master, for the graph). No check changed.
- **A7.** The other devA jobs (`base`, `es_*`, `beta`, `ibp`, `ab_*`, `nd_*`, `pslq_*`, `hoffman_sign`) were on their declared sets in devA; all 23 mutations and `base` are rerun in the runs of record (`ctl_*`).
- **A8. `devC`** was started by mistake (a second queue for `sol_perturb`, which the first `devA` queue was already running). It was stopped after three seconds by its PIDs; `devC_sol_perturb.log` and `.err` are the stub. The dev run of `sol_perturb` is `devA_sol_perturb`. At the time of this commit it had fired RES0 and RES1 (its declared set) and was still running.
- **A9. `ctl_queue.sh` ran jobs I had emptied.** `NODE=""` and `PSLQ=""` fell back to their defaults under `${VAR:-default}`, so `devB` also ran `nd_G6`, `nd_S22`, `pslq_value` and `pslq_noz53`. The two node runs are a repeat of `devA`'s and fire the same checks; the two PSLQ runs had no masters file (`masters_145.json` did not exist yet) and ended in a traceback (stderr, rc 1), so they are not evidence and are not counted. The script now uses `${VAR-default}` (an empty list stays empty).
- **A10. A second `devA` queue** (launched earlier in the session with the default lists, so it ran `mid_split`, `sol_perturb`, then the node and PSLQ jobs) was still running when the runs of record started. It rewrote `devA_nd_G6_values.log` and `devA_nd_S22_values.log` (the node values of the same mutations, a rerun). I stopped it by its PIDs before it reached the PSLQ jobs and restored the two logs from the raw commit 1f475a03; the rerun's content is not kept. `devA_sol_perturb.log` and `.rc` are that queue's own (the job ended after 1f475a03).

- **A11. PC1's planted combination reused three coefficients of #315's f₈ (found while making criterion F, after the controls of record).** A1 says PC1 uses "arbitrary other coefficients (none from #315)". That is wrong. The planted combination was (13791394/2835)π⁸ − (226048/3)π²ζ(3)² + 6190080 ζ(3)ζ(5) − 387331 ζ(5,3): 13791394/2835, 226048 and 6190080 are #315's coefficients of π⁸, π²ζ(3)² and ζ(3)ζ(5) (the issue text quoted f₈ in full and I took them from it); only the ζ(5,3) coefficient had been replaced. **The rule "no #315 number enters a check before criterion F" was broken in the planted control of the PSLQ.** The control only tests that PSLQ at 97 digits finds a planted relation of this height in this basis; the derived masters, the 270 closed forms, the six identifications (PS) and every other check do not use the planted coefficients. Repair: commit f73d047 (a three-line diff) replaces them with (4818371/1575, −90419/7, 3517043, −387331)/10⁴, chosen by hand from no source. `run_03_num` and `ctl03_pslq_value`, `ctl03_pslq_noz53` repeat the numeric stage and the two PSLQ controls with it: run_03_num rc 0, 16 checks PASS, PC1 found at 97 digits ([15750000, −4818371, 20344275, −5539342725, 610046325]); `table_270_run03.json` and `stats_270_run03.json` equal `table_270.json` and `stats_270.json` byte for byte (`cmp`); ctl03 2 of 2 on target, PC1 passes in both. The logs of `run_02_num`, `ctl_pslq_*` and `devA_pslq_*` are kept as they were and show the old planted numbers; PC1's record is `run_03_num`. The other runs of record do not execute PC1.

## Runs of record (numbered; every log kept)

| file | what |
|---|---|
| `masters_145.log`, `.json`, `.rc` | quadrature values, grid (80, 1/4, 34, 145), 270 masters |
| `masters_150.log`, `.json`, `.rc` | quadrature values, grid (96, 1/3, 36, 150) |
| `run_01_exact.log` | `order9_reduce.py exact w7 --nq=45` |
| `run_02_num.log` | `order9_reduce.py num pslq table --masters=masters_145.json --masters2=masters_150.json --digits=100 --out=table_270.json` |
| `ctl_*.log` | the mutation runs (`ctl_queue.sh`), with `.err` and `.rc` |
| `table_270.json`, `stats_270.json` | the 270 derived masters with their closed forms; digits of agreement per master (`--stats`) |
| `factor_*.log` | `order9_reduce_factor.py table_270.json` (prime factors of the ζ(5,3) coefficients; reads no #315 data) |
| `digits_per_master.svg`, `graph_digits.py` | the graph of digits of agreement per master (`data_graphs.py` is the vendored arriba copy) |
| `devA_*`, `devB_*`, `devC_*` | development runs of the mutations (not of record; see the amendments) |

Commit of the scripts of the runs of record: **db6a12c** (`record_commit.txt`); `order9_reduce_zeta62.py` (02abb25) was added afterwards and takes no part in them. Started 2026-11-29T02:32:15Z by `run_record.sh` (two lanes, `nice -n 10`); phase 1 (quadratures, exact, numeric) ended 2026-11-29T02:56:50Z (`record_phase1.done`), then `ctl_queue.sh` ran the mutations.

| job | command (from `notes/wormhole_largeD`) | rc | result |
|---|---|---|---|
| `masters_145` | `order9_reduce_num.py values --grid=80,1,4,34,145 --out=masters_145.json` | 0 | 270 masters, 10880 nodes, 242 s |
| `masters_150` | `order9_reduce_num.py values --grid=96,1,3,36,150 --out=masters_150.json` | 0 | 270 masters, 10368 nodes, 239 s |
| `run_01_exact` | `order9_reduce.py exact w7 --nq=45` | 0 | 16 checks PASS; PL8 2.45e-37 (bar 1e-30, 1192 s); W7A … W7E 0 differences |
| `run_02_num` | `order9_reduce.py num pslq table --masters=masters_145.json --masters2=masters_150.json --digits=100 --out=table_270.json --stats=stats_270.json` | 0 | 16 checks PASS; SOL 117.3 digits, GRID 117.3, PC1 found, PS 6 of 6, ZW 98 of 124 |
| `run_03_num` | `order9_reduce.py num pslq table --masters=masters_145.json --masters2=masters_150.json --digits=100 --out=table_270_run03.json --stats=stats_270_run03.json` (script at f73d047 plus the f2 listing; `run_03.sh`, `record_commit_run03.txt`) | 0 | A11: PC1 with unrelated planted coefficients found at 97 digits; 16 checks PASS; table and stats equal run_02's byte for byte; 14 s |
| `ctl03_pslq_value`, `ctl03_pslq_noz53` | `ctl_queue.sh` with `PREFIX=ctl03 PSLQ="pslq_value pslq_noz53"` | 1, 1 | A11: 2 of 2 on target (`ctl_summary.py ctl03 declared_sets.json`), PC1 passes |
| `f2_01`, `f2_02` | `order9_reduce_f2.py table_270.json` | 0, 0 | criterion F2: the 98 zeta(5,3) coefficients with prime factors; f2_02 adds the range line (-81/10 … 81/5, 46 negative, 52 positive), same listing |
| `factor_01` | `order9_reduce_factor.py table_270.json` | 0 | the zeta(5,3) coefficients: prime factors 2 … 41 in numerators and denominators, none divisible by 101 |
| `zeta62_01` | `order9_reduce_zeta62.py` | 0 | zeta(6,2) = 2 z3 z5 - (42/125) z2^4 - (2/5) zeta(5,3); every double value of weight 8 to 1e-71 |
| `graph_01`, `graph_02` | `graph_digits.py stats_270.json digits_per_master.svg` | 0 | graph_01 drew a first version with an overlapping legend and a clipped line; `digits_per_master.svg` is graph_02's |

**Controls of record** (`ctl_*`, `ctl_queue.sh` with the record masters, `nice -n 10`, 2 at a time; ended 2026-11-29T03:07:09Z, `record_end.txt`): `ctl_summary.py ctl declared_sets.json` (`ctl_summary_01.txt`) reads **24 of 24 on target**: `base` fires nothing (exit status 0) and each of the 23 mutations exits 1 with an empty stderr and fires every check of its declared set. The sets were not changed after the first record run. Checks that fire besides the declared ones are listed in `ctl_summary_01.txt` (`also_fired`): CONS and PL8 under the table, derivative, Beta, mean-value, integration-by-parts and ES mutations (a wrong relation makes the set inconsistent or disagree with `mp.quad`) and PL8 under `mid_split`; W7A under `ab_*`, `ibp` and `mean`; W7C under `es_f_sign`, `es_G` and `es_rho_h5`; TB2 under `ab_*`, TB4 under `mean`; FULL, MZ2 and W7B … W7E under the four MZV mutations; REL0 under the node mutations.

Stop condition per run: 2 h. Memory is reported, never a stop condition.
