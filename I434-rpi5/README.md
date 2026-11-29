# I434-rpi5: eta_R of #372's three pairs off #180's grid, the run of record, its logs and the development runs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/434
Branch: `wip/i434-conical-etaR` of nmoinvaz/negative-mass, script `notes/warp/conical_params_pairs.py`, commit c4e2e42
(sha256 2428e2295276ca4e091b3bdb55344b487f51ed36ce0c3467d2a52c254fcfccc2). Imports `notes/warp/conical_params.py` (#180, read-only,
unmodified) and through it `conical_attraction.py`. Python 3.14 (`~/Source/negative-mass-venv314`), mpmath, numpy, scipy, sympy.

Question: for (F_inf, C) = (-1, 2), (1/3, -1), (2, 1/2), the integer eta_R of #180's Theorem D (the first integer at which its five
exact-rational conditions hold); acceptance: eta_R below 1000 for each, or the value reported. (1, 0) is on #180's grid (eta_R = 45)
and is the anchor. F_inf < 0 is handled as (-F_inf, -C) by Theorem C of #180, so (-1, 2) is computed as (1, -2).

## Written before the record run

This file was written after the development runs (`dev1/`, `dev/`) and before the record run (`logs/`). The development runs were
used to settle the mutation targets and a few criteria, stated below. The three values 45, 34, 71 were seen in a development run
before this file was written; the checks below are therefore a regression of those values by independent code and by the integrator,
not a blind prediction.

### Checks (a failed check is a result; no tolerance is changed after the record run)

| name | what it asserts | tolerance / criterion |
|---|---|---|
| A1 anchor_table | the driver (`conical_params.eta_R` through the positive-representative wrapper) reproduces all 252 values of the table of conical_params.md section 6, parsed from the text | 252 of 252 equal |
| A2 planted_pairs | the planted model (G_inf = G_0 e^(2 s0), closed-form c) through the same `certificate` at f = 1, 1/3, 2, eta_0 = 100, zeta_0 = +-0.2 (inside) and +-0.3 (outside): inside certified, outside refused, Newton on the planted integrator recovers (G_0, zeta_0) | 12 of 12; recovery 1e-8 |
| R1 pair_eta_R | eta_R of the four pairs is found, below 1000, certified there, equal to the box floor ceil(sqrt(1000 (1 + f^2))) (exact integers), and c* of (f, C) = c* of (-f, -C) | all four |
| R2 pair_scan | every integer 3 <= m < 3 eta_R through `certificate`: first certified integer = eta_R, none below, all of [eta_R, 3 eta_R) certified (bisection can miss a non-monotone set) | all four |
| R3 cert_agree | the five conditions retyped from conical_params.md section 3 (mp.iv interval logs, own exp upper bound, own R_i..R_v) against `certificate`: the six truth values at every m of R2 and at 300 random (f, C, n) | truth values equal at every triple; R, up, dn agree to relative 1e-20 at n >= 20 |
| R4 pair_closed | Proposition 7's closed form eta_* certifies at eta_*, 2 eta_*, 10 eta_*, and eta_R <= eta_* | all four |
| R5 pair_remainder | at the four corners (G_0 in {G_a, G_b}, zeta_0 = +-1/4) of the box at eta_R and 2 eta_R, the true I = c - eta^2 zeta_0 - 4 (G_inf^2 + 7) ln eta from the DOP853 integrator satisfies |I| <= R and the limit test | all 32 corners |
| R6 pair_realize | Newton on the integrator for the target (f, c*) at eta_R and at eta = 1000 (#372's start): converges in < 25 steps, the preimage is in the box, a second start gives the same preimage (1e-9), and the 12 face signs of the integrator are the ones the certificate assumes | all eight (pair, eta) |
| R7 pair_direct | N = 0 integrated directly (RK4, h = 1e-3 in ln eta, the a-form parsed from conical_global.md) from the preimage at eta_R to eta = 200, against the order-9 series of the pair the integrator realized (G_inf, C from c) and of the pair as stated; for F_inf < 0 the start is negated | the realized pair hit f to 1e-13, C to 1e-7 (1 + |C|); direct vs series of the realized pair 1e-13; vs the stated pair 1e-10 |
| R8 mirror_series | the series of (-f, -C) is the exact negative of the series of (f, C), kmax 9 | exact Fractions, all four |
| R9 deps | `conical_params.py --no-controls` as a subprocess: exit 0, 17 passed, 0 failed | 17 of 17 |

What the checks share and do not share. R3 is independent of `certificate` in its arithmetic of the bounds (logs by mp.iv, the
exp bound, the R terms retyped) and shares with it the formulas and constants of conical_params.md section 3 and Proposition 6.
R5-R7 are independent of the exact certificate (float64 integrator, RK4 on the printed a-form) and share with it the box, the
face targets and the theorems A-C of conical_params.md that the certificate rests on. They test the numbers; they do not prove them.
An error bar here is a validated rational enclosure for R1-R4 and R8 (exact), and a stated floating-point tolerance for R5-R7.
eta_R is a sufficient integer of Theorem D, not a threshold: the true set of eta_0 at which the germ exists may start lower.

### Controls (`--mutate=NAME`; each runs as a subprocess of the record run; FIRED needs exactly the declared checks to fail)

Declared targets are the checks that failed in the development run of the final script (`dev/`).

| mutation | what it does | declared target checks |
|---|---|---|
| faces-swap, Gb-low, c-nozeta | #180's own mutations: the certificate fails at every n, eta_R is None | nine checks, listed below |
| driver-nomirror | F_inf < 0 handed to `eta_R` unmirrored | pair_eta_R, pair_scan, pair_closed, pair_remainder, pair_realize, pair_direct |
| R-drop3 | #180's: R without the zeta z/2 term | anchor_table, cert_agree, pair_remainder |
| KE-half | #180's: K_E = 1/2 | cert_agree |
| int-zeta | #180's: the integrator's f with an extra zeta/10 | pair_remainder, pair_direct |
| phi-noz | #180's: the integrator starts at z_0 = 0 | planted_pairs, pair_remainder, pair_realize, pair_direct |
| phi1-6 | #180's: phi_1 = -4 (g + 6) | planted_pairs, pair_remainder, pair_direct |
| plant-const, plant-E1 | #180's planted-model mutations | planted_pairs |
| a-form-typo | #180's: a_2 with an extra F F' eta | pair_direct |
| link-15 | own: C = F (F^2 + 14 - c)/4 in the link of the preimage to the pair | pair_direct |
| link-C-sign | own: the series of (F_inf, -C) compared with the direct run | pair_direct |
| c2-box-1100 | own: the retyped box condition with 1/1100 | cert_agree |
| eta-star-half | own: Proposition 7's eta_* halved | pair_closed |
| box-shift | own: the realization box shifted by 1/(1 + 2 sigma_0) | pair_realize |
| mirror-C | own: the series of (-f, +C) against the negative of (f, C) | mirror_series |
| scan-hole | own: the certificate refused at m = 5 mod 17 above 45 | pair_scan |
| deps-mut | own: `conical_params.py --only=certificate,eta_table,suff --mutate=faces-swap` | deps |

The three mutations faces-swap, Gb-low, c-nozeta have the same declared target set, nine checks: anchor_table, planted_pairs,
pair_eta_R, pair_scan, cert_agree, pair_closed, pair_remainder, pair_realize, pair_direct (R8 and R9 are not affected; R9 is not
run under a mutation except deps-mut). In every one of them eta_R is None at (1, 0), and the dependent checks fail with the message
"eta_R of (1, 0) not found below the cap 1e10"; that is a failure by construction, not a separate finding.

### Development runs and what changed in them (stated, not hidden)

- `dev1/`: the first version of the script. Logs kept. In it `link-15` was inert (it was applied only inside #180's own checks, not
  on this script's path) and `K1-low` was inert (K_1 enters eta_* only through a term that does not bind at the four pairs). Both were
  dropped as #180 mutations; `link-15` was re-implemented on this script's own link (R7) and fires there. The `pair_direct` check was
  rewritten after the first dev run: it compares the direct run with the series of the pair the integrator actually realized, and
  reports the stated pair separately at 1e-10 (the Newton tolerance on c is 1e-9 (1 + |c*|), which moves F(200) by up to ~1e-12).
- `cert_agree`: its first tolerance (relative 1e-20 at every n) failed in a dev run at n = 3..19, where the two exp upper bounds
  (x up to 1/4: 12-term and 14-term series with geometric tails) differ by 7e-17. Both are valid upper bounds. The numeric comparison
  of R, up, dn is therefore restricted to n >= 20, where the difference is below 1e-31; the six truth values are compared at every n.
  This criterion was changed before the record run, after seeing the dev result.
- `dev/`: the final script, each mutation once (baseline 11 of 11 pass in 33 s; every declared target set equal to the failed set).
- The old table of #180 lists (1, 0) = 45; the baseline gives eta_R = 45, 45, 34, 71 for (1, 0), (-1, 2), (1/3, -1), (2, 1/2).

## Layout

```
I434-rpi5/
  README.md        this file
  dev1/            first-version development runs (dev_*.log, dev_summary.txt)
  dev/             final-script development runs, baseline and one per mutation
  logs/            the run of record: record.log, ctl_<mutation>.log/.rc, etaR.jsonl, time.txt
```

## Record (appended after the run; nothing above was changed)

Unit `nm-i434-record`, one process at `nice 10`, started 2026-11-29 from the committed script (sha256 above, worktree clean).
Exit 0. Wall 5:59.98, user 366.7 s, maximum resident set 122412 kB (`logs/time.txt`). Baseline 11 of 11 pass in 34 s;
20 of 20 controls FIRED on their declared sets (`logs/record.log` lines 27-46, one `logs/ctl_<name>.log` and `.rc` each).
Result: eta_R = 45, 45, 34, 71 for (1, 0), (-1, 2), (1/3, -1), (2, 1/2) (`logs/etaR.jsonl`), each equal to the box floor.
sha256 of `logs/record.log`: 6c7aa778ac21e1ee041cbee5dc3827715128f9c8ec159f9f1785fee50163f56a.
The record reproduced every number of the development run of the final script (`dev/`).

Commit title slip: c4e2e42 (the script) has a 96-character title, over the 72-character limit; it was pushed before the
length was checked, and pushed commits are not amended.
