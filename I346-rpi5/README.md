# I346-rpi5: orbits of #185's branch II in the algebraic class at F(0) = 0 and the F ~ η^(−2/5) class

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, aarch64), at most 3 processes at nice 10, one thread each.
Issue: https://github.com/nmoinvaz/negative-mass/issues/346 (source: #185, `notes/warp/conical_eta0.md` §2, §4, §7; #167 §2).
Code: worktree `~/Source/negative-mass-i346`, branch `wip/i346-conical-classes`, script `notes/warp/conical_classes.py`
(imports `conical_eta0.py` unchanged). Python `~/Source/negative-mass-venv314/bin/python` (numpy 2.5.4, scipy 1.18.1, sympy 1.14.0).

This README is written before the runs of record. Part 1 (everything but the table "effects of the mutations") was written before
any run. The effects are added after the development runs and before the runs of record; any later edit is an amendment, dated and
listed at the end.

## 1. What is integrated

t = ln η, T = −t, P = F_t, Q = F_tt. #185 §1: η⁴N = N₀ + η²N₂ + η⁴N₄ with N₀ = −2AB. Branch II is B = 0,

    B = (F² − 1) Q² + 2 F P² Q + 2 F P³ + 2 P⁴ = 0,   Q = (F P² + sr √D)/(1 − F²),   D = P³ (F² P + 2 (1 − F²)(F + P)),

a second-order autonomous system F_t = P, P_t = Q(F, P) with the root sr = ±1. The terms η²N₂ + η⁴N₄ are dropped; their size is
evaluated along every orbit (check `dropped`). The system is invariant under (F, P, Q) → −(F, P, Q), which flips sr.

Class 1 (algebraic, f = 0). Balance of #185 §2: F = c T^(−γ) with γ = 1/2 and c = ±3/2 (tie of Q² and 2FP³: 9c²/16 = c⁴/4).
Then P = (c/2) T^(−3/2) and Q = (3c/4) T^(−5/2). Root sr = +1 for c > 0 (Q > 0), sr = −1 for c < 0.
With F = φ T^(−1/2), P = π T^(−3/2) and σ = ln T the leading system is φ_σ = φ/2 − π, π_σ = (3/2)π − √(2φπ³). Its fixed point is
(3/2, 3/4); the Jacobian [[1/2, −1], [−3/8, −3/4]] has eigenvalues 3/4 and −1 (derived by hand, re-derived in check `symbolic`).
So the class is a saddle: one orbit per sign (the stable manifold). Generic orbits leave it (F → f_∞ > 0 or the fold D = 0). The orbit is
found by shooting on P₀ at a fixed F₀ and t₀, never by starting from the balance.

Class 2 (F → ∞). Balance: F = c η^(−p), p = 2/5 (root of g(p) = 2p⁴(2p + 1)(5p − 2)). The balance fixes p only: c is the constant of
translation in t of the autonomous system, so it is free. With L = ln F, u = P/F, v = Q/F, ε = F^(−2) the branch is
(1 − ε) v² + 2u² v + 2u³ + 2u⁴ = 0, L_t = u, u_t = v − u², ε_t = −2uε. Root sr = −1 (the root continuous through F = 1).
At ε = 0 the point u* = −2/5 (v = 4/25) is fixed; u_t has slope +1/2 there and ε_t = (4/5) ε, so as t → −∞ it attracts an open set of
orbits at the rate η^(1/2). F reaches e^(2T/5): at T = 10⁵ it does not fit a double, so L = ln F is integrated and F is never formed.

Depth. "T = 10⁵" is η = e^(−10⁵) for both classes. For class 2 the ratio to the balance is formed in logs.

## 2. Integrators

- `walk_t`: DOP853 in t for (F, P) (class 1, planted P1, P2), rtol 1e-12, atol 1e-40, as in #185 `iia_exists`. Class 2: DOP853 in t for (L, u).
- `walk_sigma`: Radau in σ = ln T for X = F T^a, Y = P T^b (X_σ = aX − Y T^(a+1−b), Y_σ = bY − Q T^(b+1)), rtol 1e-12. It shares with
  `walk_t` only the root formula for Q. Used as the independent integrator for P1 and class 1.
- Shooting (class 1): bisection on P₀ at fixed (F₀, t₀ = −13.8). A shot ends at the first of: fold D = 0 ("fold"), φ = F T^(1/2) leaving
  (0.75, 3) for F₀ > 0 ("low", "high"), or T = 10¹². The bracket is bisected to adjacent doubles. Both ends must be classified differently
  and survive past T = 10⁶ before the bracket's midpoint orbit is read at T = 10⁵.

## 3. Checks, criteria, controls

Written first; the thresholds are fixed here and are not changed after data. "1 %" is the issue's.

| check | what | pass criterion |
|---|---|---|
| `symbolic` | the leading system from B by sympy (F = φT^(−1/2), P = πT^(−3/2), Q = qT^(−5/2); and the (u, ε) system); fixed point, Jacobian eigenvalues | fixed point (φ, π) = (±3/2, ±3/4) and c equals `conical_eta0.regime_alg(E, 0)`'s c; eigenvalues {3/4, −1}; class 2: p equals the positive root of `regime_big`'s g, slope of u_t at u* = 1/2, ε_t rate 4/5 |
| `planted_iia` (P1) | #185's class F − f ~ c/\|ln η\| through `walk_t` and `walk_sigma`: three orbits, t₀ = −13.8, (F, P) = (0.5, 1e-3), (0.25, 1e-4), (0.75, 1e-3), sr = +1, to T = 4·10⁵ | the nine printed ratios of `conical_eta0_output.txt` (P T²κ/4: 0.9995, 0.9979, 0.9997; slope: 1.0000 ×3; c: 0.9992, 0.9969, 0.9996) each within 1e-4, f_∞ (0.44312, 0.22177, 0.71496) within 2e-5, worst deviation 0.0031 within 2e-4; the two integrators agree on F and P at T = 4·10⁵ to 1e-7 relative |
| `planted_selfsim` (P2) | the shooter on F_tt = √(2 F P³), whose exact orbits are F = (3/2)(T + T₀)^(−1/2): F₀ = 0.25, 0.5, t₀ = −13.8 | the bisected P₀ equals the exact (2/9)F₀³ to 1e-9 relative; F equals the exact F_ex = (3/2)(T + T₀)^(−1/2), T₀ = (9/4)/F₀² − 13.8, at T = 10⁵ to 1e-6 relative |
| `planted_big` (P3) | the class-2 fit code (p from the slope of L, c from L + (2/5)t) on L_t = u, u_t = (u + 2/5)/2 (exact: u = −2/5 + a e^(t/2)), a = 0.3, t₀ = −13.8 | fitted p = 2/5 within 1e-9, fitted c equals the exact exp(L₀ + (2/5)t₀ − 2a e^(t₀/2)) within 1e-9 relative; u + 2/5 decays at e^(t/2) within 1e-6 |
| `alg_class` (class 1) | shoot F₀ = 0.5, 0.25, 0.1 (sr = +1) and F₀ = −0.25 (sr = −1), t₀ = −13.8; read the midpoint orbit at T = 10⁵ | for each: F T^(1/2) / (c) , P T^(3/2) / (c/2), Q T^(5/2) / (3c/4) with c = ±3/2 each within 1 % of 1; the bracket ends are classified differently and survive past T = 10⁶; `walk_sigma` from the same P₀ agrees with `walk_t` on F at T = 10⁵ to 1e-6 relative; the mirror (F₀ = 0.25 against −0.25) agrees in \|F\| to 1e-9 |
| `big_class` (class 2) | `walk_t` in (L, u) from t₀ = −13.8, starts (F₀, u₀) = (3, −0.4), (3, −0.2), (10, −0.6), (1.5, −0.4), (5, −0.1), sr = −1, to T = 10⁵; c := F η^(2/5) at T_ref = 40 | every start that reaches T = 10⁵ (at least 3 of the 5 must) has: F/(c η^(−2/5)) within 1 % of 1 at T = 10⁵ (in logs), \|u/(−2/5) − 1\| < 1 %, \|v/(4/25) − 1\| < 1 % and c(T) = F η^(2/5) constant to 1 % at T = 100, 10³, 10⁴, 10⁵; the (L, u) orbit equals the (F, P) orbit by `walk_t` at T = 30 to 1e-8 relative. Starts that end at a fold are reported with their end state and do not count |
| `dropped` | η²N₂ + η⁴N₄ against N₀ on the orbits: the full E(F, P, Q; s = e^(2t)) of #185 at T = 13.8, 20, 40 on the class-1 and class-2 orbits | \|E(s)\| / (sum of the \|monomials\|) ≤ 1e-9 at every sampled point |

Controls (`--mutate=NAME`, each runs only its target check; the check must fail and no other):

| control | change | target |
|---|---|---|
| `sym-b` | B with 3 F P³ in place of 2 F P³ | `symbolic` |
| `pl-root` | sr = −1 in P1 | `planted_iia` |
| `pl-coef` | F_tt = √(3 F P³) in P2 | `planted_selfsim` |
| `pl-exp` | the fit uses p = 1/3 in P3 | `planted_big` |
| `alg-exp` | the class-1 balance is c T^(−1/3) (P, Q consistent) in place of c T^(−1/2) | `alg_class` |
| `alg-coef` | c = 1 in place of 3/2 | `alg_class` |
| `alg-root` | the shot uses sr = −1 for F₀ > 0 | `alg_class` |
| `big-exp` | the class-2 balance is c η^(−1/3) in place of c η^(−2/5) | `big_class` |
| `big-root` | sr = +1 in class 2 | `big_class` |
| `drop-s` | s = e^t (η) in place of e^(2t) in the dropped-terms check | `dropped` |

The effect of each mutation is computed in a development run (below) before the runs of record.

## 4. Independence

`walk_t` and `walk_sigma` share the root formula for Q (`branch_Q`, my own algebra), checked against `conical_eta0.branch2_rate` and against B = 0
(residual) at sampled states. The `dropped` check uses #185's E (from `det_classify.conical_N`), which is independent of B. The balances
come from `conical_eta0.regime_alg` and `regime_big` (shared N). Shared by every check: N from #65 as in #159.

## 5. Status words

Balances: checked symbolically (#185). Orbits: numerical evidence. Existence of the class-1 orbit is **numerical evidence** of a
stable-manifold orbit (the bracket shows it to the double-precision limit); not certified.

## Effects of the mutations (development run dev_05_full: all 7 checks pass, 10 of 10 controls fire on their target only)

Computed in `dev/dev_05_full/` (`output.txt`, `control_<name>.log`, `rc`), before the runs of record.

| control | effect in the development run | target |
|---|---|---|
| `sym-b` | x⁰ part of B x¹⁰ is 3φπ³ − q²; fixed point (φ, π) = (√6/2, √6/4) against c = 3/2 of `regime_alg`; the class-2 form of B/F⁴ differs | `symbolic` FAIL |
| `pl-root` | all three planted orbits stop (status −1) at T = 87.0, 443.2, 57.5 with F = −1 (the pole of 1/(1 − F²)), P ~ 5e4, 5e3, 2e5 | `planted_iia` FAIL |
| `pl-coef` | P₀ off by 5.0e-1 (threshold 1e-9), F at T = 10⁵ off by 1.8e-1 (threshold 1e-6) | `planted_selfsim` FAIL |
| `pl-exp` | fitted ln c off by 6.67e3 (threshold 1e-9) | `planted_big` FAIL |
| `alg-exp` | F, P, Q over the T^(−1/3) balance at T = 10⁵: 0.1468, 0.2201, 0.2476 (F0 = 0.5); 0.0681, 0.1022, 0.1150 at T = 10⁷ | `alg_class` FAIL |
| `alg-coef` | ratios at T = 10⁵: 1.4999, 1.4998, 1.4996 (F0 = 0.5), the 3/2 over 1 | `alg_class` FAIL |
| `alg-root` | both bracket ends fold-side ("low") for all four F₀: no separatrix is found | `alg_class` FAIL |
| `big-exp` | F/(c η^(−1/3)) − 1 at T = 10², 10³, 10⁴: 5.4e1, 6.2e27, 2.4e288, then inf at 10⁵ (ln ratio (2/5 − 1/3)(T − 40) = 6.7e3) | `big_class` FAIL |
| `big-root` | orbits go to u → 0, v → 0 (exponent ~2e-9): ratio to the balance −1.000 at T = 10⁵ | `big_class` FAIL |
| `drop-s` | worst relative residual 2.9e-7 (threshold 1e-9) | `dropped` FAIL |

Kinds of failure: a threshold crossed by a large factor (`sym-b`, `pl-coef`, `pl-exp`, `alg-exp`, `alg-coef`, `big-exp`, `drop-s`); orbits
that do not reach T = 4·10⁵ or have no separatrix to bracket (`pl-root`, `alg-root`); a different limit (`big-root`). In dev_05 the
unmutated run showed class-1 ratios of 0.9945 to 0.9999 at T = 10⁵, class 2 within 1e-5 of 1, and dropped terms ≤ 3e-13. The criteria
above were written before these numbers and are unchanged.

## Log numbering

`dev/dev_NN_<what>.log` development runs; `record/run_NN/` runs of record (output, `control_*.log`, `*.rc`). No log is overwritten.

## Amendments (method only; no threshold changed; all before the runs of record)

- A1 (2026-11-28, before any run). Class 2 is integrated in (λ, δ) = (L + (2/5)t, u + 2/5) in place of (L, u): L = ln F reaches 4·10⁴ at
  T = 10⁵, and a relative tolerance on it leaves an absolute error of 1e-8. The balance exponent enters only the coordinate; the check reads
  δ → 0 and the ratio F/(c η^(−2/5)) = exp(λ(T) − λ(T_ref)). The comparison with a mutated exponent p′ uses λ + (2/5 − p′)T, so `big-exp`
  does not change the coordinates. The (F, P) orbit to T = 30 is the formulation-independent check.
- A2 (after dev_01, P2 failed). The shooter stopped when the midpoint orbit survived T = 10¹²; P₀ was then resolved only to ~1e-8
  (saddle: error × (T/T₀)^(3/4)), so P2 failed its declared 1e-9 and 1e-6 (dev_01_planted.log: P₀ error 1.5e-8, F error 1.6e-6). The shooter
  now runs to T_max = 10²⁰ with atol 1e-50 (P ~ T^(−3/2) stays resolved) and bisects until the midpoint survives T_max. P2 then passes
  (dev_02_selfsim.log: 2.0e-14, 1.8e-12). The README's "bisected to adjacent doubles, T = 10¹²" is replaced by this.
- A3 (after dev_03 hung in `big_class`). The class-2 right-hand side computed δ_t = v − u² with a cancellation floor of ~1e-17, which
  against the relative tolerance on δ ~ 1e-8 collapsed the step size (past T ≈ 40; the run reached 1.9 GB before I stopped it by PID, 14 min;
  the stop was for the diagnosed bug, not for memory). δ_t is now evaluated as (−u³(5δ − 2ε(1 + u))/(w + 2u²) + εu²)/(1 − ε), which is the
  same expression without the cancellation (equal to the plain form to 1e-14 at three test states). dev_03_rest.log holds the class-1 numbers
  and the symbolic check from before the stop.

## Runs of record

`record/run_NN/` holds `conical_classes_output.txt` (stdout), `conical_classes_err.txt` (empty), `control_<name>.log`, `rc` (0), `series.json`
(the series the graph reads), `script_commit.txt` and `sha256.txt` (the script and `conical_eta0.py`). The Pi ran each as a transient systemd
unit (`nm-i346-record0N`, nice 10, one thread, OOMScoreAdjust 500).

| run | script commit | what differs | result |
|---|---|---|---|
| `run_01` | 356d4ca | first run of record (dump grid 60 log-spaced points) | 7 of 7 checks, 10 of 10 controls on target, exit 0 |
| `run_02` | 50d8a89 | the decades and T = 20, 30, 40 on the dump grid (so the graph reads T = 10⁵ exactly) | the same check lines as run_01, exit 0 |
| `run_03` | 9fd604c | one information line (`[INFO] sides of the saddle orbit`), not a check | the same check lines as run_02, exit 0; the run quoted in the note |

No criterion or threshold changed between the declaration and the runs of record. `graph/` holds `graph_classes.py` (reads `record/run_03/series.json`),
the vendored `data_graphs.py` of the arriba graph-data skill (unchanged), `conical_classes_convergence.svg` and `graph_table.txt` (the numbers it draws).
