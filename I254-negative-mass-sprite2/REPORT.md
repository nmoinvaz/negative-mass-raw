# Report for #254: the asymmetric static Ellis member as data, and its e-fold on the throat locus

## Answer

**Met on all three acceptance lines.** The planted asymmetric member (D = 4, γ₁ = 0.5 and 0.048; D = 5, s_th = 0.15, r_th = 1.1) stays static at second order, and tuned
with a one-sided pulse its growth rate on the locus gives 1/λ in τ equal to T(γ₁) r_th to 0.05 % at D = 4. At D = 5 the two finest h agree to 3e-5. All 13 `analyze` checks and 12 `checks` checks pass
(exit 0); every mutation fires exactly its declared set (exit 1). Status: *numerical evidence* (the closed form's field equations are *checked symbolically*).

Measured: T(s_th = 0.15) at D = 5 is 0.57391 (1/λ = 0.631305 at r_th = 1.1, h = 0.00177), 0.9915 of the symmetric member's 0.57883 (#195's 1/W: 0.57880).
At D = 4 the same s_th (γ₁ = 0.1517) gives 0.9857. #225's CMP1 (−1.9 %) is therefore about −0.85 % asymmetry and about −1 % something else (interpretation, not measured; the drifting radius of #225's member is the candidate).

## Acceptance

| criterion | result | where |
|---|---|---|
| static at second order (departure at fixed t falls by 4 per halving, three h) | pass: orders 1.99 to 2.00 on every slice, γ₁ = 0.5 (t = 2.12 … 4.95), γ₁ = 0.048 (2.12 … 6.36), D = 5 (t = 2, 3, 4); E(h) at t = 2.12: 8.3e-5, 2.1e-5, 5.2e-6 | ST_*, `static_member_output.txt` |
| λ within 1 % of T(γ₁) r_th at D = 4 | pass: +0.052, +0.041, +0.027 % (γ₁ = 0.5; 0.758357 r_th = 0.672433) and +0.004, +0.006, +0.003 % (γ₁ = 0.048; T = 0.844776) at h = 0.02, 0.01, 0.005 | A4_* |
| D = 4 two finest h agree within 0.5 % (added) | pass: +0.014 %, +0.003 % | H4_* |
| at D = 5 λ at two h agree within 0.5 % | pass: 0.631324 and 0.631305 (h = 0.00354, 0.00177), −0.003 %; h = 0.00707: 0.631269 | A5 |
| spread over \|A − A*\| (7 pairs, 1e-10 to 1e-8) ≤ 0.5 % | pass: 0.17 % at most (h = 0.02), 0.005 to 0.026 % at the finer h | SP |
| D = 4 solver against `ggs_closed` | pass: ≤ 2.7e-12 (bar 1e-9) | BC |
| planted symmetric members, full chain (known e-fold #195) | pass: +0.003, +0.007 % (D = 4), +0.001, +0.004 % (D = 5) | PM_* |
| planted gauge nth = 1.3 (τ = 1.3 t) | pass: −0.097, −0.017 % | PG |
| solver-route data at D = 4 through the chain | pass: 1e-7, 7e-7 from the closed route | PV |
| reader on a planted pair (0.7) | pass: 0.700002 | PR |
| time-unit mutations move 1/λ by > 2 % | pass: `tau_t` −23.1 % (PG4), `tau_sqrt2` +41.2, +41.5 %, `rth_double` −50.0 % | TU_* |
| mutations fire as declared | pass for all 10 (`checks`: asym_sign, charge, data_shift, cons_sign, tau_t, tau_sqrt2; `analyze`: tau_t, tau_sqrt2, rth_double, T_sym) | raw `analysis/` |

Tuning: A* falls by 4.0 per halving (D4g05 −3.0012e-4, −7.4996e-5, −1.8747e-5; D5a +2.9764e-4, +7.4405e-5, +1.8601e-5). The locus's r_th in the window matches the design to 6e-5 (0.886670 vs 0.886697).

## Commands and exit codes

Python `~/venv/bin/python`, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, from `notes/wormhole_evolution/`; at most four processes.

| command | exit |
|---|---|
| `static_member.py job <case> <k> <raw>` for 17 jobs (D4g05, D4g048 k = 0..2; D5a k = 0..2; PS4, PS5, PG4, PV4 k = 0..1), four lanes (`scripts/lane.sh`), 03:36 to 03:58 UTC | 0 each |
| `static_member.py checks` | 0 (12 of 12) |
| `static_member.py checks --mutate=<m>`, m = asym_sign, charge, data_shift, cons_sign, tau_t, tau_sqrt2 (six runs) | 1 each; failing: BC SG; EC BC CN_D5a ST_D5a; CN_D4g05 CN_D5a ST_D4g05 ST_D4g048 ST_D5a; CN_D4g05 CN_D5a; PR; PR |
| `static_member.py analyze <raw>/I254-negative-mass-sprite2` | 0 (13 of 13) |
| `static_member.py analyze <raw> --mutate=<m>`, m = tau_t, tau_sqrt2, rth_double, T_sym (four runs) | 1 each; failing: PG; A4_D4g05 A4_D4g048 PM_PS4 PM_PS5 PG; the same; A4_D4g05 PG |
| development: builders, constraint residuals, A scans, bisections at h = 0.02, 0.005 (D = 4), 0.00707 (D = 5), a coarse development record of 12 jobs, the mutation runs | 0 (one bisection, D5a at h = 0.00354, stopped by me to stay within four processes) |

Cost: 65 CPU-min, 22 min wall (the design estimated 100 CPU-min). The longest jobs, D5a and PS5 at h = 0.00177, took 18.5 and 19.3 min. One D = 5 evolution at the finest h took 22 s to t = 14 and 44 s to t = 22 (pilot).

## What failed or disagrees

1. Nothing failed in the record. In the *development* record `PM` failed for want of two h of PS4 and PS5 (deviations +0.003 %, +0.001 %); the record has two. The design says so.
2. **A development finding changed the reader before the design was saved:** the window's upper bound 3e-3 gave pairs of width 7.6e-9 a 0.1 % higher 1/λ (second order of the mode amplitude); it is 1e-3 now, min points 200 → 100. No acceptance bar moved.
3. **Silent mutations, by construction:** `tau_t` on nth = 1 data (τ = t at the member's throat, +0.02 %), so the gauge case PG4 exists; `T_sym` at γ₁ = 0.048 (T differs by 0.15 % from T(0)). A4 at γ₁ = 0.048 tests r_th and the unit, A4 at γ₁ = 0.5 tests T(γ₁).
4. **The asymmetry's sign is invisible to every λ check** (T is even in γ₁), and at D = 5 the mirror member is also static, so ST does not fire on `asym_sign` there. BC (D = 4) and SG (sign test) cover it.
5. At D = 4 γ₁ = 0.5 the offset from T r_th (+0.052, +0.041, +0.027 %) falls with h, is inside the pair spread at h = 0.02 and 0.01 and outside it at h = 0.005 (0.009 %). Not separated; 30 times under the bar.
6. The D = 5 asymmetric T has no independent value; the only check on it is the planted symmetric D = 5 member (+0.004 %) through the same chain, the two-h agreement and the lifetime-series reader (0.63070 ± 0.00030, 0.1 % below the pair value). The evolution's reader shares `throat_locus.sweep` with #225; T(γ₁) at D = 4 (#151) shares nothing with the evolution.
7. The note's claim that the asymmetry explains only part of CMP1 is an interpretation from scaling s_th² (T is even in γ₁), not a run with #225's member.
8. A one-sided ghost pulse on the "+" ray, xc = 3, w = 0.5, only.

## Files (all in `~/w254`, uncommitted, none outside the four allowed)

- `notes/wormhole_evolution/static_member.md` (design first, then answer, controls, disagreements), `static_member.py`, `static_member_output.txt`
- one line appended to `throat_locus.md` task 2 ("*Done in #254:* …")
- raw folder `~/out254/raw/I254-negative-mass-sprite2/` (README, DESIGN.md, `runs/` 17 jobs of 30 npz each, `analysis/`, `logs/`, `dev/`, `scripts/`, a copy of the code), 121 MB. The coordinator moves it to negative-mass-raw and runs `make_index.py`.
- `~/out254/DESIGN.md`, saved 03:35 UTC before the first run of record at 03:36; sha256 of the code then f6deddd9…, now 2d161e12… (the only change is the A* print in `analyze`). Final sha256: see `/tmp/sha_final.txt` copied below.

```
2d161e12804ba4f36e908dd8fcb0fa057afd179d818d841f69f1aed3aec18885  static_member.py
cbe29b6b187025be12149f6f3f4676a031c723feb61d3a8246b92e05753d96fb  static_member.md
c38e7fe7017059e2b848078594cab96caabf6d2121981ec4c30c907d4a15cf6e  static_member_output.txt
9cc93a848d5a9450c4e57b734e0a9baf85ea2dc085e15df74521447c6cd2fb35  throat_locus.md
```

## Recommended follow-ups

1. **An independent D = 5 value.** Solve the linear mode of the asymmetric static member at D = 5 (s_th = 0.15, r_th = 1.1; the perturbation equations in the lt variable, shooting or a matrix) and compare with 0.57391: the evolution's value is shared with `throat_locus.sweep`. Acceptance: within 0.5 %.
2. **T(s_th) at D = 5 over s_th = 0.05 … 0.5** (the code takes (s_th, r_th) and costs about 6 CPU-min per point at h = 0.00354): the D = 5 counterpart of #151's table, and whether T5(0.15)/T5(0) = 0.9915 scales as s_th².
3. **Explain the rest of CMP1** by planting #225's member with its drift: the r_th(t) drift as data (task 3 of `throat_locus.md`, #255) and the pair rate on it.
4. **Other pulses:** the "−" ray, a normal-field pulse and other widths, to see that 1/λ at the tuned member does not depend on the pulse (A* is the mode's seed, ∝ h²).
5. For the closing comment: the reproduction commands are `python3 static_member.py checks` and `python3 static_member.py analyze <negative-mass-raw>/I254-negative-mass-sprite2`.
